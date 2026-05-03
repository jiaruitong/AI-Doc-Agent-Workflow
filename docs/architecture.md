# 架构说明

本项目采用轻量级多 Agent 工作流。每个 Agent 只负责一个较明确的任务，避免把所有要求都堆到一个大提示词里。

## 流程

1. 用户提交文档或文本
2. DispatcherAgent 识别任务类型
3. DocumentParserAgent 解析输入内容
4. InformationAgent 抽取关键词和结构化信息
5. RewriteAgent 进行改写或生成
6. ValidationAgent 做格式和一致性检查
7. ReportAgent 输出最终结果

## 为什么这么设计

对于本科生项目来说，这种结构比较容易解释，也便于演示。每个模块都能单独调试，后续如果要替换成真实大模型 API，只需要改 `services/llm_client.py`。
