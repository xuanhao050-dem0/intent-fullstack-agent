from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uuid
from app.graph.workflow import app as workflow_app
from app.config import Config

# 初始化 FastAPI
api = FastAPI(title="Intent-Driven FullStack Agent API")

# 任务存储
tasks: Dict[str, Dict[str, Any]] = {}


class TaskCreateRequest(BaseModel):
    requirement: str


class TaskResponse(BaseModel):
    task_id: str
    status: str
    current_stage: Optional[str] = None
    test_success: Optional[bool] = None
    iteration: Optional[int] = None
    error: Optional[str] = None


class ReportResponse(BaseModel):
    report: str


@api.get("/")
def root():
    """根路径"""
    return {
        "message": "Intent-Driven FullStack Agent API",
        "version": "1.0.0"
    }


@api.post("/tasks", response_model=TaskResponse)
def create_task(request: TaskCreateRequest):
    """创建生成任务"""
    task_id = f"task_{uuid.uuid4().hex[:8]}"

    tasks[task_id] = {
        "task_id": task_id,
        "status": "created",
        "requirement": request.requirement,
        "result": None
    }

    return TaskResponse(task_id=task_id, status="created")


@api.post("/tasks/{task_id}/run", response_model=TaskResponse)
def run_task(task_id: str):
    """执行任务"""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="任务不存在")

    task = tasks[task_id]

    if task["status"] == "running":
        raise HTTPException(status_code=400, detail="任务正在运行")

    # 更新状态
    task["status"] = "running"

    try:
        # 准备初始状态
        initial_state = {
            "requirement": task["requirement"],
            "task_dag": None,
            "domain_model": None,
            "openapi_spec": None,
            "generated_files": [],
            "test_success": None,
            "test_log": None,
            "reflection_prompt": None,
            "failed_stage": None,
            "git_diff": None,
            "delivery_report": None,
            "iteration": 0,
            "max_iterations": Config.MAX_ITERATIONS,
            "error": None
        }

        # 执行工作流
        result = workflow_app.invoke(initial_state)

        # 保存结果
        task["result"] = result
        task["status"] = "completed"

        return TaskResponse(
            task_id=task_id,
            status="completed",
            current_stage="report",
            test_success=result.get("test_success"),
            iteration=result.get("iteration")
        )

    except Exception as e:
        task["status"] = "failed"
        task["error"] = str(e)

        return TaskResponse(
            task_id=task_id,
            status="failed",
            error=str(e)
        )


@api.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: str):
    """查询任务状态"""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="任务不存在")

    task = tasks[task_id]
    result = task.get("result", {})

    return TaskResponse(
        task_id=task_id,
        status=task["status"],
        current_stage="report" if task["status"] == "completed" else None,
        test_success=result.get("test_success") if result else None,
        iteration=result.get("iteration") if result else None,
        error=task.get("error")
    )


@api.get("/tasks/{task_id}/report", response_model=ReportResponse)
def get_report(task_id: str):
    """获取交付报告"""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="任务不存在")

    task = tasks[task_id]

    if task["status"] != "completed":
        raise HTTPException(status_code=400, detail="任务未完成")

    result = task.get("result", {})
    report = result.get("delivery_report", "报告生成失败")

    return ReportResponse(report=report)


if __name__ == "__main__":
    import uvicorn

    print("🚀 启动 Intent-Driven FullStack Agent API...")
    print(f"📍 API 地址: http://localhost:8000")
    print(f"📖 API 文档: http://localhost:8000/docs")

    uvicorn.run(api, host="0.0.0.0", port=8000)
