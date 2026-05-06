from typing import TypedDict, Optional, Dict, Any, List


class WorkflowState(TypedDict):
    """工作流状态对象"""

    # 输入
    requirement: str

    # 任务拆解
    task_dag: Optional[Dict[str, Any]]

    # 领域模型
    domain_model: Optional[str]

    # OpenAPI 契约
    openapi_spec: Optional[str]

    # 生成的文件列表
    generated_files: Optional[List[str]]

    # 测试结果
    test_success: Optional[bool]
    test_log: Optional[str]

    # 反思与修复
    reflection_prompt: Optional[str]
    failed_stage: Optional[str]  # backend, frontend, config

    # Git 差异
    git_diff: Optional[str]

    # 交付报告
    delivery_report: Optional[str]

    # 迭代控制
    iteration: int
    max_iterations: int

    # 错误信息
    error: Optional[str]
