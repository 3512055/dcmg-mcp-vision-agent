# dcmg-mcp-vision-agent

> **职业定位**：AI Agent / 大模型应用开发工程师（Python + `FastMCP`）
> **核心理念**：通用多模态大模型（VLM）在夜间极暗或高空微小目标（`< 15×15` 像素）场景下易漏检/幻觉；通过 **`FastMCP`** 将专用小模型 **DCMG-Net** 封装为确定性视觉 MCP Server，实现「**LLM 负责编排与归因解释 + 小模型负责高精度感知**」。

---

## 暴露的 3 个标准 MCP Tools

| Tool 名称 | 输入 | 职责与核心机制 |
| :--- | :--- | :--- |
| `diagnose_modality_snr` | `mean_rgb_luminance`（或图像路径） | 判定光学通道信噪比；`< 0.02` 时触发论文中的 `I_day_switch = 0` 退化告警 |
| `detect_rgb_ir` | `rgb_path`, `ir_path` | 调用双分支门控检测模型返回结构化边界框、类别与置信度 |
| `explain_fusion_gate` | `rgb_path`, `ir_path` | 解释 `DECA/DEPA` 通道与像素注意力权重偏向（供 Agent 向用户归因） |

---

## 目录结构

```text
dcmg-mcp-vision-agent/
├── README.md
├── LEARNING_PLAN.md
├── .env.example
├── .gitignore
├── src/
│   └── vision_mcp_server.py   # 可运行的本地 Mock 逻辑骨架（接入 FastMCP 装饰器即可运行）
├── eval_compare/
│   └── README.md              # 对比实验：纯自然语言驱动 vs MCP 结构化调用（准确率/耗时/Token）
└── notes/
    └── README.md              # FastMCP 源码精读与 Tool Schema 设计避坑笔记
```

---

## 对应岗位 JD 映射
- MCP（Model Context Protocol）协议开发与 Tool Schema 设计
- 多模态 Agent 工具路由与确定性感知兜底
- Python 工程化封装与量化评测对比
