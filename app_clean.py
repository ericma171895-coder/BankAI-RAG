import streamlit as st
from base64 import b64encode
st.set_page_config(page_title="BankAI · 知识工作台",page_icon="🏦",layout="wide")
def html(s):
    st.markdown(s,unsafe_allow_html=True)

def art():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 220">
    <defs><linearGradient id="a" x2="1" y2="1"><stop stop-color="#cafff8"/><stop offset="1" stop-color="#42c2d6"/></linearGradient>
    <linearGradient id="b" x2="0" y2="1"><stop stop-color="#58bcff"/><stop offset="1" stop-color="#1560a1"/></linearGradient></defs>"""
    for i in range(16):
        svg+=f'<path d="M0 {148+i*5} Q110 {60+i*7} 228 148 T470 {50+i*6}" stroke="#73fbe7" stroke-opacity=".23" fill="none"/>'
    svg+='<g transform="translate(235 111)"><ellipse rx="186" ry="61" transform="rotate(-16)" stroke="#75f9ef" stroke-opacity=".56" fill="none"/>'
    for x,y in [(-171,23),(145,-76),(100,23),(-110,-68)]:
        svg+=f'<circle cx="{x}" cy="{y}" r="4" fill="#a1fff2" stroke="#8cfff3" stroke-opacity=".25" stroke-width="8"/>'
    for y in (56,45,34):
        svg+=f'<g transform="translate(0 {y})"><path fill="url(#b)" d="M-105 0v9L0 47l105-38v-9Z"/><path d="M-105 0L0-37 105 0 0 37Z" fill="url(#a)"/></g>'
    for x,y in [(71,31),(46,40),(21,49),(-80,30),(-55,39),(-30,48),(-5,57)]:
        svg+=f'<g transform="translate({x} {y})"><rect x="-8" y="-71" width="16" height="71" rx="4" fill="url(#a)"/><path d="M3-70V0L8-3V-70" fill="#327db6"/><rect x="-10" y="-6" width="20" height="7" rx="2" fill="#98eeef"/></g>'
    svg+='''<path d="M-104-39L-54-92 53-60 0-4Z" fill="url(#a)"/><path d="M0-4L53-60 105-39 105-27 0 10Z" fill="url(#b)"/>
    <path d="M-54-92L48-120 105-39 53-60Z" fill="url(#b)" transform="translate(0 0)" opacity="0"/>
    <path d="M-54-92L43-110 105-39 0-4Z" fill="url(#b)"/>
    <path d="M-104-39L-54-92 0-4Z" fill="url(#a)"/><path d="M-104-39L0-4V10L-104-25Z" fill="#7cdfe4"/>
    <circle cx="-53" cy="-48" r="10" fill="#147ba9" stroke="#fff" stroke-width="3"/></g></svg>'''
    return b64encode(svg.encode()).decode()
html("""<style>
.stApp{color-scheme:light;background:#f1f5fa;color:#142e49}
header[data-testid=stHeader]{background:transparent}
[data-testid=stToolbar],#MainMenu,footer{opacity:0}
.block-container{max-width:1150px;padding:2.6rem 3rem 4rem}
[data-testid=stSidebar]{background:#0b203b}
[data-testid=stSidebar] *{color:#dceafa}
[data-testid=stSidebar] button{background:transparent;border:1px solid #38516b}
[data-testid=stSidebar] [role=radiogroup] label{padding:11px 16px;border-radius:10px;width:100%;margin:0}
[data-testid=stSidebar] [role=radiogroup] label:has(input:checked){background:#184565;border-left:3px solid #42e2c3}
[data-testid=stSidebar] [role=radiogroup] label>div:first-child:has(input){display:none}
[data-testid=stSidebar] [role=radiogroup] label:hover{background:#183854}
.brand{font:bold 27px Arial;letter-spacing:-1px;margin-bottom:25px;color:white!important}
.brand i{display:inline-block;background:linear-gradient(130deg,#64f3cd,#009fa3);padding:6px 11px;border-radius:10px;color:#082441;margin-right:10px}
.brand small{font:12px Arial;letter-spacing:1px;color:#74ead8}
.panel{background:#112e4d;border:1px solid #27445f;border-radius:15px;padding:18px;margin:18px 0;font-size:14px;line-height:2.3}
.panel b{float:right;color:#78f1da}
.hero{background:url(data:image/svg+xml;base64,ART) right center/min(46%,410px) auto no-repeat,linear-gradient(110deg,#102c55,#144d80 61%,#11777e);border-radius:22px;padding:34px 36px;color:#e1f3ff;box-shadow:0 10px 22px #0a385514}
.hero strong{display:block;font-size:34px;letter-spacing:1px;color:white;margin:10px 0}
.kicker{font:bold 12px Arial;letter-spacing:2px;color:#85f5dc}
.label{font-weight:700;font-size:18px;margin:8px 0 0}
.label span{font-size:13px;font-weight:400;color:#56708b;margin-left:14px}
[data-testid=stForm], [data-testid=stExpander], [data-testid=stMetric]{background:white;border:1px solid #dce6ef;border-radius:16px;padding:18px;box-shadow:0 5px 15px #16416c08}
[data-testid=stMain] button,[data-testid=stMainBlockContainer] button{background:white;color:#123257;border:1px solid #d7e4ef;border-radius:13px;transition:.2s}
[data-testid=stColumn] button{min-height:86px;width:100%;justify-content:flex-start;padding:14px;text-align:left;box-shadow:0 4px 10px #14335406}
[data-testid=stColumn] button:before{content:"↗";font-size:22px;color:#12887f;margin-right:10px}
[data-testid=stColumn]:nth-child(2) button:before{color:#4575e0}
[data-testid=stColumn]:nth-child(3) button:before{color:#9151cb}
[data-testid=stColumn]:nth-child(4) button:before{color:#ce7f27}
[data-testid=stColumn] button:hover{border-color:#0da99a;transform:translateY(-3px);background:#f7fffd}
[data-testid=stForm] button{background:linear-gradient(110deg,#13549d,#087e81);color:white;border:none;padding:10px 28px}
textarea{background:#f6f9fc!important;color:#153451!important}
.note{color:#516b83;font-size:13px;line-height:1.7}
@media(max-width:950px){.hero{background:linear-gradient(110deg,#102c55,#11777e);padding:22px}.hero strong{font-size:26px}.block-container{padding:3rem 1rem}}
</style>""".replace("ART",art()))
try:
    st.secrets.get("BANKAI_MODE")
except FileNotFoundError:
    pass

@st.cache_resource
def connect():
    import rag_engine as engine
    if engine.collection.name != "bank_knowledge_v2":
        raise RuntimeError("V2")
    return engine

try:
    with st.spinner("正在准备演示知识库…"):
        engine = connect()
        count = engine.collection.count()
except Exception as exc:
    st.error(f"启动失败（{type(exc).__name__}）。请检查部署日志与依赖。")
    st.stop()

import os, hmac
password = os.getenv("DEMO_PASSWORD","")
unlocked = False
if os.getenv("DEEPSEEK_API_KEY") and password:
    code = st.sidebar.text_input("AI 访问码",type="password")
    unlocked = hmac.compare_digest(code.encode(),password.encode())
if not unlocked:
    st.sidebar.caption("原文检索模式 · 无 API 消耗")
history = st.session_state.setdefault("bank_history", [])
with st.sidebar:
    html('<div class="brand"><i>B</i>BankAI &nbsp;<small>V2</small></div>')
    page=st.radio("工作空间",["知识问答","知识库浏览","问答记录"])
    html(f'<div class="panel"><b>● 已连接</b>演示知识库<br>知识片段<b>{count} 条</b><br>初步召回<b>{engine.RETRIEVAL_TOP_K} 条</b><br>最终保留<b>最多 {engine.FINAL_TOP_K} 条</b><br>匹配阈值<b>{engine.RERANK_THRESHOLD}</b></div>')
    st.caption(f"{engine.MODEL_NAME if unlocked else "原文检索"} · { "BGE" if engine.FULL else "词组匹配" }")
    if st.button("清空问答记录"):
        history.clear()
        st.session_state.bank_question=""
    st.caption("当前会话保留最近 10 条记录，每次独立提问。")
def source(doc):
    return (doc.get("metadata") or {}).get("source", "来源未标明")

def render(q,r):
    st.subheader(q)
    state = r.get("status")
    labels = {"preview":"检索结果","answered":"已回答","insufficient_evidence":"资料不足","no_knowledge":"未命中知识 · 本地拒答",
              "error":"请求异常","invalid_input":"输入无效"}
    st.caption(labels.get(state,"状态未知"))
    if state=="error":
        st.error("请求失败，请检查模型、网络和 API 配置。")
    else:
        st.write(r.get("answer",""))
    docs = r.get("retrieved_sources") or []
    for quote in r.get("evidence_quotes") or []:
        idx = int(quote["id"])
        if 1 <= idx <= len(docs):
            st.caption(f"引用 {idx} · {source(docs[idx-1])}")
            st.info(quote["quote"])
    if r.get("missing_information"):
        st.write("缺失信息",r["missing_information"])
    a,b,c = st.columns(3)
    a.metric("保留片段",len(docs))
    b.metric("总耗时",f'{r["total_time"]:.2f} 秒')
    c.metric("Token",r.get("usage",0))
    with st.expander("查看检索候选与分阶段耗时", expanded=state=="preview"):
        st.caption("候选片段可能未被回答引用。匹配分数表示相关性。")
        for i,d in enumerate(docs,1):
            st.write(f'{i} · {source(d)} · 匹配分数 {d["rerank_score"]:.4f}')
            st.text(d["content"])
        for key,label in [("search_time","词组检索"),("embedding_time","向量生成"),("chroma_time","数据库"),("rerank_time","重排序"),("llm_time","模型请求")]:
            value = r["performance"].get(key)
            if value is not None:
                st.caption(f"{label}  {value:.3f} 秒")

if page == "问答记录":
    st.header("问答记录")
    if not history:
        st.info("暂无记录，前往知识问答开始提问。")
    for q,r in history:
        render(q,r)
        st.markdown("---")
    st.stop()
if page == "知识库浏览":
    st.header("知识库浏览")
    st.caption("只读浏览 · 不调用大模型")
    rows = engine.collection.get(include=["documents", "metadatas"])
    items = [(m or {}, d) for m, d in zip(rows["metadatas"], rows["documents"])]
    selected = st.selectbox("来源文件", ["全部文件"] + sorted({m.get("source","未知") for m,d in items}))
    term = st.text_input("搜索片段内容").strip().lower()
    matches = [(m,d) for m,d in items if (selected=="全部文件" or m.get("source","未知")==selected) and term in d.lower()]
    st.caption(f"找到 {len(matches)} 条")
    for i,(m,d) in enumerate(matches,1):
        with st.expander(f'{i} · {m.get("source","未知")}  /  {d.splitlines()[0][:40]}'):
            st.text(d)
            st.json(m)
    st.stop()

html('<div class="hero"><div class="kicker">BANKAI &nbsp; / &nbsp; KNOWLEDGE</div><strong>银行知识助手</strong>提问、查阅原文，核对每一条回答的依据。</div>')
html('<div class="label">试试这些问题<span>点击填入，可继续编辑</span></div>')
examples = ["银行评估风险水平需要参考哪些数据？","评估客户价值可以参考哪些资产和交易指标？",
            "银行风险评估模型的具体评分公式是什么？","如何制作一份意大利披萨？"]
cols = st.columns(4)
for col, label, q in zip(cols, ["如何评估风险？","如何衡量客户价值？","有评分公式吗？","领域外提问示例"], examples):
    if col.button(label):
        st.session_state.bank_question = q
with st.form("ask"):
    question = st.text_area("你的问题", key="bank_question", max_chars=500, placeholder="例如，银行如何保护客户信息？")
    submit = st.form_submit_button("开始问答   →")
if submit:
    if not question.strip():
        st.warning("请先输入问题。")
    else:
        with st.spinner("正在检索并核对回答依据…"):
            result = engine.ask_bank_ai(question.strip(), preview=not unlocked)
        history.insert(0,(question.strip(),result))
        del history[10:]

if history:
    render(*history[0])
