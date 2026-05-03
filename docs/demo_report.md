# Demo 运行说明

本仓库默认使用 Mock 模式，不需要 API Key。运行：

```bash
python -m doc_agent_workflow.cli --input examples/sample_input.txt --task examples/sample_task.json --output outputs/result.md
```

运行后会生成一个 Markdown 报告，包含改写结果、校验信息和粗略 Token 估算。
