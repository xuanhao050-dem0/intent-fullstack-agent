import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.config import Config
from app.tools.template_utils import load_template, render_template
from app.tools.file_writer import write_file
from app.tools.git_utils import get_git_diff


def report_agent(state: dict) -> dict:
    """
    Report Agent: 交付报告生成
    """
    print("\n📊 Report Agent: 开始生成交付报告...")

    requirement = state.get("requirement", "")
    task_dag = state.get("task_dag", {})
    generated_files = state.get("generated_files", [])
    test_log = state.get("test_log", "")

    # 获取 Git Diff
    git_diff = get_git_diff(str(Config.WORKSPACE_ROOT))

    # 加载 Prompt 模板
    template = load_template("report", Config.PROMPTS_DIR)
    prompt = render_template(template, {
        "requirement": requirement,
        "task_dag": json.dumps(task_dag, ensure_ascii=False, indent=2),
        "generated_files": "\n".join(generated_files),
        "test_log": test_log[-1000:],  # 只取最后 1000 字符
        "git_diff": git_diff[:1000] if git_diff else "无变更"
    })

    # 调用 LLM
    llm = ChatOpenAI(
        model=Config.MODEL_NAME,
        temperature=0.3,
        api_key=Config.OPENAI_API_KEY
    )

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        delivery_report = response.content.strip()

        # 移除可能的 markdown 代码块标记
        if "```markdown" in delivery_report:
            delivery_report = delivery_report.split("```markdown")[1].split("```")[0].strip()
        elif "```" in delivery_report:
            delivery_report = delivery_report.split("```")[1].split("```")[0].strip()

        # 保存交付报告
        write_file(Config.DELIVERY_REPORT_FILE, delivery_report)

        print("✓ 交付报告生成完成")

        return {
            **state,
            "delivery_report": delivery_report,
            "git_diff": git_diff
        }

    except Exception as e:
        print(f"✗ Report Agent 失败: {str(e)}")
        return {
            **state,
            "error": f"Report Agent 失败: {str(e)}"
        }
