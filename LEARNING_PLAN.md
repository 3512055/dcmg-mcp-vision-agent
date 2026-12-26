# 4 周学习与交付计划（AI Agent / 大模型应用开发）

## Week 1：精读 `PrefectHQ/fastmcp` 核心链路
- [ ] Clone `PrefectHQ/fastmcp` 并跑通官方 Hello World Server。
- [ ] 在 `notes/` 中画出 `@mcp.tool()` 装饰器 → JSON Schema 自动生成 → Client 调用的完整链路图。

## Week 2：完成 3 个确定性视觉 MCP Tools
- [ ] 在 `src/vision_mcp_server.py` 中安装 `fastmcp` 并暴露真实 MCP 端点。
- [ ] 为每个 Tool 设计清晰的 Pydantic 参数校验与错误返回结构，避免模型传入非法路径或字符串化对象。

## Week 3：量化对比实验（联动 `dcmg-qa-benchmark-suite`）
- [ ] 准备 20 组典型日间/夜间/极暗测试场景。
- [ ] 对比「纯自然语言提示」vs「FastMCP 结构化 Tool 调用」的准确率、单次耗时与 Token 消耗。

## Week 4：文档完善与面试深挖准备
- [ ] 将实测对比表格写入 `README.md`，沉淀《Agent Tool 调用常见失败根因与 Schema 防御设计》。
