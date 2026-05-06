from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from app.config import Config
from app.tools.template_utils import load_template, render_template
from app.tools.file_writer import write_file
from app.tools.log_parser import format_error_for_reflection


def reflection_agent(state: dict) -> dict:
    """
    Reflection Agent: 失败反思与自动修复
    """
    print("\n🔄 Reflection Agent: 开始分析失败原因...")

    test_log = state.get("test_log", "")
    failed_stage = state.get("failed_stage", "unknown")

    # 格式化错误信息
    from app.tools.log_parser import extract_failure_summary
    failure_summary = extract_failure_summary(test_log)
    error_analysis = format_error_for_reflection(failure_summary)

    # 加载 Prompt 模板
    template = load_template("reflection", Config.PROMPTS_DIR)
    prompt = render_template(template, {
        "failed_stage": failed_stage,
        "test_log": test_log[-2000:],  # 只取最后 2000 字符
        "error_analysis": error_analysis
    })

    # 调用 LLM
    llm = ChatOpenAI(
        model=Config.MODEL_NAME,
        temperature=0.3,
        api_key=Config.OPENAI_API_KEY
    )

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        reflection_prompt = response.content.strip()

        # 保存反思提示
        write_file(Config.REFLECTION_PROMPT_FILE, reflection_prompt)

        print("✓ 反思提示生成完成")

        return {
            **state,
            "reflection_prompt": reflection_prompt
        }

    except Exception as e:
        print(f"✗ Reflection Agent 失败: {str(e)}")
        return {
            **state,
            "error": f"Reflection Agent 失败: {str(e)}"
        }
