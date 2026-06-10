# Weather Agent

基于 LangChain 的天气查询 Agent。

## 功能

- 查询实时天气
- 查询未来天气预报
- 支持多轮上下文
- 支持滑动窗口记忆(未使用RAG)
- 可给出穿衣、运动、出行建议

## 安装

```powershell
uv sync
uv add httpx langgraph langchain-chroma chromadb langchain-text-splitters
```

## 使用

```powershell
uv run python main.py
```