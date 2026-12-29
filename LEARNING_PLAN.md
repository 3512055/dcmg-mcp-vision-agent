# 4 周 AI Agent 工程化学习与二次开发计划（对标视频 1 + `fastapi-langgraph-agent-production-ready-template`）

> **精读与二开底座**：[`wassim249/fastapi-langgraph-agent-production-ready-template`](https://github.com/wassim249/fastapi-langgraph-agent-production-ready-template)（MIT · 2.7k+ Stars · ~0.6 MB）
> **协议工具底座**：[`PrefectHQ/fastmcp`](https://github.com/PrefectHQ/fastmcp)
> **目标**：呼应视频 1 的核心观点——**大厂 AI Agent 岗拒绝“只会写 Demo 调 API”，看重「生产级 Web 后端底座 + RAG/Agent 编排 + 工具调用可靠性」**。用纯 Python 把 LangGraph 生产模板与你的 **DCMG-Net MCP 视觉感知工具** 结合，产出完整可部署、可观测、可评测的 Agent 服务。

---

## 视频 1 能力点 → 工程模块映射表

| 视频 1 核心要求 | 为什么大厂面试官看重（因果链） | 本仓库二开落地模块 |
| :--- | :--- | :--- |
| **生产级后端底座**（鉴权/限流/持久会话/监控） | 证明你具备真实 Web 服务工程能力，而非仅会在 Notebook 里调 LLM API | 精读 `fastapi-langgraph-agent-production-ready-template` 的 JWT、限流、Postgres/Redis 状态持久化与 Prometheus/Langfuse Trace |
| **AI 编排与工具调用**（LangGraph + MCP） | 解决通用大模型在垂类/极暗视觉场景下的幻觉与漏检问题 | 将本仓库 `src/vision_mcp_server.py` 的 3 个确定性 MCP Tool 接入 LangGraph 节点，实现“LLM 规划 + 小模型感知兜底” |
| **RAG 与上下文治理** | 防止多轮会话 Token 爆炸与检索无关噪音 | 结合 `eval_compare/` 统计引入确定性 MCP Tool 与结构化上下文后的准确率与 Token 降低比例 |

---

## 分周执行清单（面向学习 + 简历产出）

### Week 1（Day 1–7）：0.6 MB 生产级 Agent 模板全量精读
- [ ] 在本地 `c:\getoffer\oss_study\fastapi-langgraph-agent-production-ready-template` 通读核心目录（`app/api`、`app/core/langgraph`、`app/services`）。
- [ ] 在 `notes/langgraph_prod_architecture.md` 画出完整请求链路：`HTTP Request → JWT 鉴权 & 限流 → FastAPI 路由 → LangGraph 状态机 → Checkpointer 持久化 → Langfuse Trace / Prometheus Metrics`。
- [ ] 记录该项目的工程 Trade-off（例如：流式 SSE 响应如何处理异常中断与超时取消）。

### Week 2（Day 8–14）：二次开发 —— 接入 DCMG-Net MCP 视觉工具
- [ ] 将 `src/vision_mcp_server.py` 的 `diagnose_modality_snr`（`< 0.02` 退化告警）、`detect_rgb_ir` 与 `explain_fusion_gate` 接入 LangGraph 工具节点。
- [ ] 增加 Pydantic 严格 Schema 校验与工具调用失败重试/降级边（Fallback Edge），消除模型参数序列化错误导致的图崩溃。

### Week 3（Day 15–21）：后端加固 + 评测联动
- [ ] 结合视频 4 后端能力，为 Agent 会话增加 Redis 限流/会话强踢实验，防止恶意刷 Token。
- [ ] 联动 `dcmg-qa-benchmark-suite` 跑 20 组典型日间/夜间/极暗场景，对比「纯自然语言提示」vs「LangGraph + FastMCP 确定性工具」的准确率、平均耗时与 Token 消耗。

### Week 4（Day 22–28）：沉淀面经级文档与开源展示
- [ ] 将架构图与量化对比表写入本仓库 `README.md`，整理《AI Agent 生产落地高频追问 Q&A（状态持久化、工具调用容错、流式中断与观测）》。
