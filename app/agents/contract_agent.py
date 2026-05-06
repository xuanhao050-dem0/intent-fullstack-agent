from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.config import Config
from app.tools.template_utils import load_template, render_template
from app.tools.file_writer import write_file
from app.tools.openapi_validator import validate_openapi


def contract_agent(state: dict) -> dict:
    """
    Contract Agent: OpenAPI 契约生成
    """
    print("\n📝 Contract Agent: 开始生成 OpenAPI 契约...")

    domain_model = state.get("domain_model", "")

    # 加载 Prompt 模板
    template = load_template("contract", Config.PROMPTS_DIR)
    prompt = render_template(template, {
        "domain_model": domain_model
    })

    # 调用 LLM
    llm = ChatOpenAI(
        model=Config.MODEL_NAME,
        temperature=0.3,
        api_key=Config.OPENAI_API_KEY
    )

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        openapi_spec = response.content.strip()

        # 移除可能的 markdown 代码块标记
        if "```yaml" in openapi_spec:
            openapi_spec = openapi_spec.split("```yaml")[1].split("```")[0].strip()
        elif "```" in openapi_spec:
            openapi_spec = openapi_spec.split("```")[1].split("```")[0].strip()

        # 保存 OpenAPI 规范
        write_file(Config.OPENAPI_FILE, openapi_spec)

        # 验证 OpenAPI 规范
        validation_result = validate_openapi(str(Config.OPENAPI_FILE))

        if validation_result["valid"]:
            print("✓ OpenAPI 契约生成并验证通过")
        else:
            print(f"⚠ OpenAPI 契约生成但验证失败: {validation_result['message']}")

        return {
            **state,
            "openapi_spec": openapi_spec
        }

    except Exception as e:
        print(f"✗ Contract Agent 失败: {str(e)}")
        return {
            **state,
            "error": f"Contract Agent 失败: {str(e)}"
        }
