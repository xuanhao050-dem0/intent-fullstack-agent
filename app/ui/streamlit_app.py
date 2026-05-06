import streamlit as st
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from app.graph.workflow import app as workflow_app
from app.config import Config
from app.tools.file_writer import read_file

# 页面配置
st.set_page_config(
    page_title="Intent-Driven FullStack Agent",
    page_icon="🤖",
    layout="wide"
)

# 标题
st.title("🤖 意图驱动全栈代码自主生成系统")
st.markdown("---")

# 侧边栏配置
with st.sidebar:
    st.header("⚙️ 配置")

    max_iterations = st.number_input(
        "最大迭代次数",
        min_value=1,
        max_value=5,
        value=Config.MAX_ITERATIONS
    )

    st.markdown("---")
    st.markdown("### 📊 系统状态")
    st.info(f"模型: {Config.MODEL_NAME}")
    st.info(f"工作区: {Config.WORKSPACE_ROOT}")

# 主界面
col1, col2 = st.columns([1, 1])

with col1:
    st.header("📝 需求输入")

    # 默认需求示例
    default_requirement = """请为电商系统新增优惠券功能：
1. 用户可以查询当前可领取的优惠券列表；
2. 用户可以领取某张优惠券；
3. 用户可以查询自己已经领取的优惠券；
4. 后端使用 Spring Boot，接口符合 OpenAPI 3.0；
5. 前端使用 Vue3 + TypeScript + Axios + Tailwind CSS；
6. 需要补充 Mock 测试和基础单元测试。"""

    requirement = st.text_area(
        "请输入需求描述",
        value=default_requirement,
        height=300
    )

    run_button = st.button("🚀 开始生成", type="primary", use_container_width=True)

with col2:
    st.header("📊 执行状态")
    status_placeholder = st.empty()

# 执行工作流
if run_button:
    if not requirement.strip():
        st.error("请输入需求描述")
    else:
        # 准备初始状态
        initial_state = {
            "requirement": requirement,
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
            "max_iterations": max_iterations,
            "error": None
        }

        # 显示进度
        with status_placeholder.container():
            st.info("🎯 Intent Agent: 解析需求中...")

        try:
            # 执行工作流
            with st.spinner("正在执行工作流..."):
                result = workflow_app.invoke(initial_state)

            # 保存结果到 session state
            st.session_state["result"] = result

            # 显示完成状态
            with status_placeholder.container():
                if result.get("test_success"):
                    st.success("✅ 生成完成！所有测试通过")
                else:
                    st.warning(f"⚠️ 生成完成，但测试未通过（迭代 {result.get('iteration', 0)} 次）")

                st.json({
                    "迭代次数": result.get("iteration", 0),
                    "测试通过": result.get("test_success", False),
                    "生成文件数": len(result.get("generated_files", []))
                })

        except Exception as e:
            st.error(f"❌ 执行失败: {str(e)}")

# 显示结果
st.markdown("---")

if "result" in st.session_state:
    result = st.session_state["result"]

    # 创建标签页
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📋 任务拆解",
        "🏗️ 领域模型",
        "📝 OpenAPI 契约",
        "📁 生成文件",
        "🧪 测试日志",
        "📊 交付报告"
    ])

    with tab1:
        st.subheader("任务 DAG")
        if result.get("task_dag"):
            st.json(result["task_dag"])
        else:
            st.info("暂无数据")

    with tab2:
        st.subheader("领域模型")
        if result.get("domain_model"):
            st.markdown(result["domain_model"])
        else:
            st.info("暂无数据")

    with tab3:
        st.subheader("OpenAPI 契约")
        if result.get("openapi_spec"):
            st.code(result["openapi_spec"], language="yaml")
        else:
            st.info("暂无数据")

    with tab4:
        st.subheader("生成文件清单")
        generated_files = result.get("generated_files", [])

        if generated_files:
            st.write(f"共生成 {len(generated_files)} 个文件：")

            for file_path in generated_files:
                with st.expander(f"📄 {file_path}"):
                    try:
                        content = read_file(file_path)

                        # 根据文件扩展名选择语言
                        if file_path.endswith(".java"):
                            st.code(content, language="java")
                        elif file_path.endswith(".ts") or file_path.endswith(".vue"):
                            st.code(content, language="typescript")
                        elif file_path.endswith(".yml") or file_path.endswith(".yaml"):
                            st.code(content, language="yaml")
                        else:
                            st.code(content)
                    except Exception as e:
                        st.error(f"无法读取文件: {str(e)}")
        else:
            st.info("暂无生成文件")

    with tab5:
        st.subheader("测试日志")
        if result.get("test_log"):
            st.code(result["test_log"], language="text")
        else:
            st.info("暂无测试日志")

    with tab6:
        st.subheader("交付报告")
        if result.get("delivery_report"):
            st.markdown(result["delivery_report"])
        else:
            st.info("暂无交付报告")

# 页脚
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
        <p>Intent-Driven FullStack Agent v1.0.0</p>
        <p>基于 Multi-Agent 与长上下文理解的意图驱动全栈代码自主生成与演进系统</p>
    </div>
    """,
    unsafe_allow_html=True
)
