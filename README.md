# BankAI | 银行知识问答
Streamlit 演示应用。包含知识检索、证据检查、原文引用、会话历史与耗时统计。knowledge.tsv 收录根据六份示例资料整理的 12 条片段，合并了换行，未复制本地数据库。仅用于技术展示。

## 部署
将解压后的所有文件放在 GitHub 仓库根目录。Streamlit Community Cloud 选择 main 分支和 app_clean.py，建议 Python 3.12。直接部署即可浏览和检索。也可本地运行 pip install -r requirements.txt 后运行 streamlit run app_clean.py。

## AI 问答
在应用设置的 Secrets 中添加以下顶层字段，替换示例值并保存。不要将凭据写入仓库。
```toml
DEEPSEEK_API_KEY = "替换为自己的密钥"
DEMO_PASSWORD = "替换为独立的随机长访问码"
DEEPSEEK_MODEL = "deepseek-v4-flash"
```
在侧栏输入访问码后，匹配到资料的问题与候选片段会发给 DeepSeek，可能产生费用。请勿输入敏感信息。模型名可按账号权限更换。每进程每滚动小时最多发起 30 次生成请求，重启清零，不是账户费用硬上限。访问码仅控制生成，所有资料公开。未命中时直接拒答。未解锁时仅列出原文，不能视为已校验的回答。

## 检索模式
默认用中文双字词组和英文词集合做余弦匹配，阈值 0.14，最多展示三条。此模式不使用神经网络，分数和历史实验指标不通用。
可选完整模式建议在内存充足的环境使用。保持 requirements.txt 不变，在本地运行 pip install -r full.txt 并设置环境变量 BANKAI_MODE=full 后启动。云端如需尝试，将 full.txt 从第二行起的依赖追加至 requirements.txt，在 Secrets 配置 BANKAI_MODE = "full" 后重启。完整模式从 Hugging Face 下载 MiniLM 与 BGE，在内存中重建 ChromaDB，初召回 9 条、重排阈值 0.4、最多保留 3 条。首次启动需联网且可能超出托管资源，未作云端实测。恢复默认依赖并删除该变量即可回退。
