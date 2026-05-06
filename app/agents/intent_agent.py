import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.config import Config
from app.tools.template_utils import load_template, render_template
from app.tools.file_writer import save_json


def intent_agent(state: dict) -> dict:
    """
    Intent Agent: 需求解析与任务拆解
    """
    print("\n🎯 Intent Agent: 开始解析需求...")

    requirement = state["requirement"]

    # 加载 Prompt 模板
    template = load_template("intent", Config.PROMPTS_DIR)
    prompt = render_template(template, {"requirement": requirement})

    # 调用 LLM
    llm = ChatOpenAI(
        model=Config.MODEL_NAME,
        temperature=0.3,
        api_key=Config.OPENAI_API_KEY
    )

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        content = response.content.strip()

        # 提取 JSON
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        task_dag = json.loads(content)

        # 保存任务 DAG
        save_json(Config.TASK_DAG_FILE, task_dag)

        print(f"✓ 任务拆解完成，共 {len(task_dag.get('tasks', []))} 个任务")

        return {
            **state,
            "task_dag": task_dag
        }

    except Exception as e:
        print(f"✗ Intent Agent 失败: {str(e)}")
        return {
            **state,
            "error": f"Intent Agent 失败: {str(e)}"
        }
