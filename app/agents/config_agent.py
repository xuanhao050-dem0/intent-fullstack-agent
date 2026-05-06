import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.config import Config
from app.tools.template_utils import load_template, render_template
from app.tools.file_writer import apply_file_changes


def config_agent(state: dict) -> dict:
    """
    Config Agent: 微服务配置生成
    """
    print("\n🔧 Config Agent: 开始生成配置文件...")

    openapi_spec = state.get("openapi_spec", "")

    # 加载 Prompt 模板
    template = load_template("config", Config.PROMPTS_DIR)
    prompt = render_template(template, {
        "openapi_spec": openapi_spec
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
        written_files = apply_file_changes(files, str(Config.BACKEND_ROOT))

        print(f"✓ 配置文件生成完成，共 {len(written_files)} 个文件")

        # 更新生成文件列表
        generated_files = state.get("generated_files", [])
        generated_files.extend(written_files)

        return {
            **state,
            "generated_files": generated_files
        }

    except Exception as e:
        print(f"✗ Config Agent 失败: {str(e)}")
        return {
            **state,
            "error": f"Config Agent 失败: {str(e)}"
        }
