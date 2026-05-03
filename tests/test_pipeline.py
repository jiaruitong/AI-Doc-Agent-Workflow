from doc_agent_workflow.models import TaskSpec
from doc_agent_workflow.pipeline import run_workflow


def test_workflow_runs():
    task = TaskSpec(goal="测试 Agent 文档处理流程", constraints=["保留 Agent 术语"])
    result = run_workflow("这是一个 Agent 文档处理项目，关注 Token 统计和结果校验。", task)
    assert result.final_output
    assert result.checks["not_empty"] is True
    assert result.token_estimate is not None
