# AI Doc Agent Workflow

> 面向本科生开发者的 AI/Agent 文档处理与任务自动化项目。项目以“任务拆解、多 Agent 协作、结果校验、统一输出”为核心，用来处理论文材料整理、表格信息提取、文档改写、格式校验和结果归档等高重复性工作。

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-ready-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

## 1. 项目背景

在论文写作、实验材料整理和日常文档处理过程中，Word、Excel、图片、网页文本等资料经常需要反复查看、复制、整理和校验。单纯依靠人工处理，容易出现格式不统一、字段漏填、结果前后不一致等问题；只使用单轮大模型对话，也会在多步骤任务中出现上下文断裂、结果不稳定的问题。

本项目将流程拆成多个 Agent：

- `DispatcherAgent`：识别任务类型，决定执行链路
- `DocumentParserAgent`：读取并拆分文档、表格或文本内容
- `InformationAgent`：抽取字段、归纳结构化信息
- `RewriteAgent`：按要求进行润色、改写或生成文本
- `ValidationAgent`：检查字段完整性、格式规范和前后一致性
- `ReportAgent`：汇总结果并生成 Markdown / JSON 输出

## 2. 核心功能

- 支持 TXT、DOCX、XLSX 的基础内容读取
- 支持文档摘要、表格字段整理、文本改写、结果校验等任务
- 支持命令行运行，也支持 FastAPI 接口调用
- 支持本地 Mock LLM，方便没有 API Key 时演示
- 可通过 `.env` 接入 OpenAI 兼容接口、DeepSeek、智谱等模型服务
- 内置示例数据和 Token 消耗图生成脚本，便于展示项目成果

## 3. 项目结构

```text
ai-doc-agent-workflow/
├── src/doc_agent_workflow/
│   ├── agents/                 # 多 Agent 模块
│   ├── services/               # LLM 客户端与任务编排
│   ├── utils/                  # 文件读取、统计工具
│   ├── api.py                  # FastAPI 服务入口
│   ├── cli.py                  # 命令行入口
│   └── pipeline.py             # 工作流主流程
├── examples/                   # 示例输入与任务配置
├── docs/                       # 架构说明和展示材料
├── scripts/                    # Token 图表生成脚本
├── tests/                      # 单元测试
├── requirements.txt
├── pyproject.toml
└── README.md
```

## 4. 快速开始

### 4.1 安装依赖

```bash
python -m venv .venv
source .venv/bin/activate  # Windows 使用 .venv\\Scripts\\activate
pip install -r requirements.txt
```

### 4.2 命令行运行

```bash
python -m doc_agent_workflow.cli \
  --input examples/sample_input.txt \
  --task examples/sample_task.json \
  --output outputs/result.md
```

### 4.3 启动 API 服务

```bash
uvicorn doc_agent_workflow.api:app --reload
```

访问：

```text
http://127.0.0.1:8000/docs
```

### 4.4 生成 Token 消耗图

```bash
python scripts/make_token_chart.py
```

输出文件：

```text
docs/assets/token_consumption_chart.png
```

## 5. 示例任务

`examples/sample_task.json`：

```json
{
  "task_type": "rewrite_and_validate",
  "goal": "将输入材料改写成更自然的本科生项目说明，同时保留专业术语和核心逻辑。",
  "output_format": "markdown",
  "constraints": [
    "保留 Agent、Prompt、Token、Word、Excel、OCR 等术语",
    "语句通顺，避免过度模板化",
    "输出时给出校验结果"
  ]
}
```

## 6. 工作流说明

```mermaid
flowchart LR
    A[用户输入任务] --> B[DispatcherAgent 任务识别]
    B --> C[DocumentParserAgent 文档解析]
    C --> D[InformationAgent 信息整理]
    D --> E[RewriteAgent 内容改写]
    E --> F[ValidationAgent 结果校验]
    F --> G[ReportAgent 统一输出]
```

## 7. 项目效果说明

该项目在课程设计和毕业设计材料整理中进行过模拟测试。对于论文辅助整理、实验记录归档、表格汇总和文档改写等任务，原来需要人工反复处理的内容，可以通过 Agent 工作流拆解后自动完成初稿生成和格式校验。项目重点不在于替代人工判断，而是把重复劳动前置自动化，让开发者把更多时间放在实验分析和最终审核上。

## 8. 环境变量

复制 `.env.example` 为 `.env`：

```bash
cp .env.example .env
```

示例：

```env
LLM_PROVIDER=mock
OPENAI_API_KEY=
OPENAI_BASE_URL=https://api.openai.com/v1
MODEL_NAME=gpt-4o-mini
```

当 `LLM_PROVIDER=mock` 时，项目不会请求外部模型接口，适合本地演示和 GitHub 开源展示。

## 9. 适合提交材料中的描述

> 我基于 Python 实现了一个面向文档处理与任务自动化的 Agent 工作流系统，将资料整理、信息抽取、内容改写和结果校验拆分为多个 Agent 协同完成。系统支持命令行和 API 两种调用方式，能够把多步骤任务从一次性提示词改造成可复用的流程，提高了处理稳定性和交付效率。

## 10. License

MIT License
