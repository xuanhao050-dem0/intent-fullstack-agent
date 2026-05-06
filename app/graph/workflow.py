from langgraph.graph import StateGraph, END
from app.graph.state import WorkflowState
from app.agents.intent_agent import intent_agent
from app.agents.domain_agent import domain_agent
from app.agents.contract_agent import contract_agent
from app.agents.backend_agent import backend_agent
from app.agents.frontend_agent import frontend_agent
from app.agents.config_agent import config_agent
from app.agents.qa_agent import qa_agent
from app.agents.reflection_agent import reflection_agent
from app.agents.report_agent import report_agent


def route_after_qa(state: WorkflowState) -> str:
    """QA 后的条件路由"""
    if state.get("test_success"):
        return "report"

    if state.get("iteration", 0) >= state.get("max_iterations", 3):
        return "report"  # 超过最大迭代次数，生成报告

    return "reflection"


def route_after_reflection(state: WorkflowState) -> str:
    """Reflection 后的条件路由"""
    failed_stage = state.get("failed_stage", "backend")

    # 增加迭代次数
    state["iteration"] = state.get("iteration", 0) + 1

    # 根据失败阶段返回对应的生成节点
    if failed_stage == "frontend":
        return "frontend"
    elif failed_stage == "config":
        return "config"
    else:
        return "backend"


def create_workflow() -> StateGraph:
    """创建工作流"""

    # 创建状态图
    workflow = StateGraph(WorkflowState)

    # 添加节点
    workflow.add_node("intent", intent_agent)
    workflow.add_node("domain", domain_agent)
    workflow.add_node("contract", contract_agent)
    workflow.add_node("backend", backend_agent)
    workflow.add_node("frontend", frontend_agent)
    workflow.add_node("config", config_agent)
    workflow.add_node("qa", qa_agent)
    workflow.add_node("reflection", reflection_agent)
    workflow.add_node("report", report_agent)

    # 设置入口点
    workflow.set_entry_point("intent")

    # 添加边
    workflow.add_edge("intent", "domain")
    workflow.add_edge("domain", "contract")
    workflow.add_edge("contract", "backend")
    workflow.add_edge("backend", "frontend")
    workflow.add_edge("frontend", "config")
    workflow.add_edge("config", "qa")

    # 添加条件边
    workflow.add_conditional_edges(
        "qa",
        route_after_qa,
        {
            "report": "report",
            "reflection": "reflection"
        }
    )

    workflow.add_conditional_edges(
        "reflection",
        route_after_reflection,
        {
            "backend": "backend",
            "frontend": "frontend",
            "config": "config"
        }
    )

    # 设置结束点
    workflow.add_edge("report", END)

    return workflow.compile()


# 创建全局工作流实例
app = create_workflow()
