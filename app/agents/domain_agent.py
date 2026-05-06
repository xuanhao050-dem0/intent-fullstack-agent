import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.config import Config
from app.tools.template_utils import load_template, render_template
from app.tools.file_writer import write_file


def domain_agent(state: dict) -> dict:
    """
    Domain Agent: 领域模型设计
    """
    print("\n🏗️ Domain Agent: 开始设计领域模型...")

    requirement = state["requirement"]
    task_dag = state.get("task_dag", {})

    # 加载 Prompt 模板
    template = load_template("domain", Config.PROMPTS_DIR)
    prompt = render_template(template, {
        "requirement": requirement,
        "task_dag": json.dumps(task_dag, ensure_ascii=False, indent=2)
    })

    # 调用 LLM
    llm = ChatOpenAI(
        model=Config.MODEL_NAME,
        temperature=0.3,
        api_key=Config.OPENAI_API_KEY
    )

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        domain_model = response.content.strip()

        # 移除可能的 markdown 代码块标记
        if "```markdown" in domain_model:
            domain_model = domain_model.split("```markdown")[1].split("```")[0].strip()
        elif "```" in domain_model:
            domain_model = domain_model.split("```")[1].split("```")[0].strip()

        # 保存领域模型
        write_file(Config.DOMAIN_MODEL_FILE, domain_model)

        print("✓ 领域模型设计完成")

        return {
            **state,
            "domain_model": domain_model
        }

    except Exception as e:
        print(f"✗ Domain Agent 失败: {str(e)}")
        return {
            **state,
            "error": f"Domain Agent 失败: {str(e)}"
        }
