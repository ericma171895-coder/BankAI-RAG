import os, re, csv, math, logging
from pathlib import Path
from time import perf_counter, time
from threading import RLock
from openai import OpenAI
import answer_validator

MODEL_NAME = os.getenv("DEEPSEEK_MODEL","deepseek-v4-flash")
FULL = os.getenv("BANKAI_MODE") == "full"
RETRIEVAL_TOP_K, FINAL_TOP_K = 9, 3
RERANK_THRESHOLD = 0.4 if FULL else 0.14
_lock = RLock()
calls = []
with Path(__file__).with_name("knowledge.tsv").open(encoding="utf8") as f:
    rows = [dict(id=str(i),content=h+"\n"+d,metadata=dict(source=s,section=h,page=1 if s.endswith(".pdf") else -1))
            for i,(s,h,d) in enumerate(csv.reader(f, delimiter="\t"),1)]

class Catalog:
    name = "bank_knowledge_v2"
    def count(self):
        return len(rows)
    def get(self,include):
        return dict(documents=[r["content"] for r in rows],metadatas=[r["metadata"] for r in rows])
collection = Catalog()

def tokens(s):
    s = re.sub(r"银行|如何|哪些|什么|可以|应该|需要|进行|怎么|是否|请问","",s.lower())
    return set(re.findall("[a-z]+",s)+re.findall(r"(?=([一-龥]{2}))",s))

def lightweight(question, top_k, perf):
    start = perf_counter()
    query = tokens(question)
    matches = []
    for row in rows:
        words = tokens(row["content"])
        score = len(query & words)/math.sqrt(max(1,len(query)*len(words)))
        if score >= RERANK_THRESHOLD:
            matches.append(dict(row,rerank_score=score))
    matches.sort(key=lambda r:-r["rerank_score"])
    perf["search_time"] = perf_counter()-start
    return matches[:min(top_k,FINAL_TOP_K)]

if FULL:
    import chromadb
    import numpy as np
    from sentence_transformers import SentenceTransformer, CrossEncoder
    RERANK_BATCH_SIZE = 2
    embedding_model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",device="cpu")
    reranker = CrossEncoder("BAAI/bge-reranker-base",device="cpu",max_length=512)
    client_db = chromadb.EphemeralClient()
    collection = client_db.get_or_create_collection(Catalog.name,metadata={"hnsw:space":"cosine"},embedding_function=None)
    docs = [r["content"] for r in rows]
    collection.upsert(ids=[r["id"] for r in rows],documents=docs,metadatas=[r["metadata"] for r in rows],
                      embeddings=embedding_model.encode(docs).tolist())

def _retrieve(question, top_k, perf):
    start = perf_counter()
    if not isinstance(question, str) or not question.strip():
        raise ValueError("请输入有效问题。")
    if type(top_k) is not int or top_k < 1:
        raise ValueError("top_k 必须为正整数。")
    question = question.strip()
    count = collection.count()
    if count == 0:
        raise RuntimeError("知识库为空。")
    t = perf_counter()
    with _lock:
        vector = np.asarray(embedding_model.encode(question, convert_to_numpy=True))
    if vector.shape != (384,) or not np.isfinite(vector).all() or np.linalg.norm(vector) < 1e-8:
        raise RuntimeError("问题向量异常。")
    perf["embedding_time"] = perf_counter() - t
    t = perf_counter()
    n = min(top_k, count)
    raw = collection.query(query_embeddings=[vector.tolist()], n_results=n,
                           include=["documents", "metadatas", "distances"])
    perf["chroma_time"] = perf_counter() - t
    ids, docs, metas, distances = (raw[k][0] for k in ("ids","documents","metadatas","distances"))
    if any(len(v) != n for v in (ids, docs, metas, distances)) or len(set(ids)) != n:
        raise RuntimeError("向量索引与记录数不一致，请检查知识库。")
    candidates, seen = [], set()
    for uid, doc, meta, dist in zip(ids, docs, metas, distances):
        if not isinstance(doc, str) or not doc.strip() or not np.isfinite(dist):
            raise RuntimeError("候选文档或距离异常。")
        key = " ".join(doc.split())
        if key in seen:
            continue
        seen.add(key)
        candidates.append(dict(id=uid, content=doc, metadata=meta or {}, distance=float(dist),
                               embedding_distance=float(dist), embedding_similarity=1-float(dist)))
    perf["initial_candidate_count"] = n
    perf["unique_candidate_count"] = len(candidates)
    t = perf_counter()
    with _lock:
        scores = reranker.predict([[question, c["content"]] for c in candidates],
                                  batch_size=RERANK_BATCH_SIZE, show_progress_bar=False)
    scores = np.asarray(scores).reshape(-1)
    if len(scores) != len(candidates) or not np.isfinite(scores).all():
        raise RuntimeError("重排序分数异常。")
    perf["rerank_time"] = perf_counter() - t
    t = perf_counter()
    for c, score in zip(candidates, scores):
        c["rerank_score"] = float(score)
    ranked = sorted(candidates, key=lambda c: -c["rerank_score"])
    kept = [c for c in ranked if c["rerank_score"] >= RERANK_THRESHOLD]
    final = kept[:FINAL_TOP_K]
    perf.update(filtered_count=len(kept), final_count=len(final), filter_time=perf_counter()-t,
                retrieval_total_time=perf_counter()-start)
    return final

def ask_bank_ai(question, *, client=None, preview=False):
    start = perf_counter()
    perf, knowledge = {}, []
    try:
        knowledge = (_retrieve if FULL else lightweight)(question, RETRIEVAL_TOP_K, perf)
        key = os.getenv("DEEPSEEK_API_KEY","").strip()
        if knowledge and (preview or (not key and client is None)):
            result = answer_validator.build_result("preview","以下为匹配到的知识原文，未调用 AI。",MODEL_NAME,start)
        else:
            if knowledge and client is None:
                with _lock:
                    now = perf_counter()
                    calls[:] = [t for t in calls if now-t<3600]
                    if len(calls)>=30:
                        raise RuntimeError("hourly limit")
                    calls.append(now)
                client = OpenAI(api_key=key,base_url="https://api.deepseek.com",timeout=35,max_retries=0)
            result = answer_validator.validate_and_answer(question,knowledge,client,MODEL_NAME)
    except Exception as exc:
        logging.error("BankAI %s",type(exc).__name__)
        result = answer_validator.build_result("error","请求失败",MODEL_NAME,start)
    perf["llm_time"] = result.get("llm_time",0)
    result.update(retrieved_sources=knowledge,performance=perf,total_time=perf_counter()-start)
    return result
