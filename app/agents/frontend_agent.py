import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.config import Config
from app.tools.template_utils import load_template, render_template
from app.tools.file_writer import apply_file_changes


def frontend_agent(state: dict) -> dict:
    """
    Frontend Agent: Vue 前端生成
    """
    print("\n🎨 Frontend Agent: 开始生成前端代码...")

    openapi_spec = state.get("openapi_spec", "")
    reflection_prompt = state.get("reflection_prompt", "无")

    # 加载 Prompt 模板
    template = load_template("frontend", Config.PROMPTS_DIR)
    prompt = render_template(template, {
        "openapi_spec": openapi_spec,
        "reflection_prompt": reflection_prompt
    })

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

        result = json.loads(content)
        files = result.get("files", [])

        # 写入文件
        written_files = apply_file_changes(files, str(Config.FRONTEND_ROOT))

        print(f"✓ 前端代码生成完成，共 {len(written_files)} 个文件")

        # 更新生成文件列表
        generated_files = state.get("generated_files", [])
        generated_files.extend(written_files)

        return {
            **state,
            "generated_files": generated_files
        }

    except Exception as e:
        print(f"✗ Frontend Agent 失败: {str(e)}")
        return {
            **state,
            "error": f"Frontend Agent 失败: {str(e)}"
        }
