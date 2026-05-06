#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试脚本：验证项目结构和基础功能
"""

import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def test_imports():
    """测试所有模块是否可以正常导入"""
    print("\n[TEST] 测试模块导入...")

    try:
        from app.config import Config
        print("  [OK] Config 导入成功")

        from app.graph.state import WorkflowState
        print("  [OK] WorkflowState 导入成功")

        from app.agents.intent_agent import intent_agent
        from app.agents.domain_agent import domain_agent
        from app.agents.contract_agent import contract_agent
        from app.agents.backend_agent import backend_agent
        from app.agents.frontend_agent import frontend_agent
        from app.agents.config_agent import config_agent
        from app.agents.qa_agent import qa_agent
        from app.agents.reflection_agent import reflection_agent
        from app.agents.report_agent import report_agent
        print("  [OK] 所有 Agent 导入成功")

        from app.tools.command_runner import run_command
        from app.tools.file_writer import apply_file_changes
        from app.tools.git_utils import get_git_diff
        from app.tools.log_parser import extract_failure_summary
        from app.tools.openapi_validator import validate_openapi
        from app.tools.template_utils import load_template
        print("  [OK] 所有工具函数导入成功")

        from app.graph.workflow import app as workflow_app
        print("  [OK] Workflow 导入成功")

        print("\n[PASS] 所有模块导入测试通过！")
        return True

    except Exception as e:
        print(f"\n[FAIL] 模块导入失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_directory_structure():
    """测试目录结构"""
    print("\n[TEST] 测试目录结构...")

    required_dirs = [
        "app/agents",
        "app/graph",
        "app/tools",
        "app/prompts",
        "app/ui",
        "demo_workspace/backend",
        "demo_workspace/frontend",
        "outputs"
    ]

    all_exist = True
    for dir_path in required_dirs:
        full_path = project_root / dir_path
        if full_path.exists():
            print(f"  [OK] {dir_path}")
        else:
            print(f"  [FAIL] {dir_path} 不存在")
            all_exist = False

    if all_exist:
        print("\n[PASS] 目录结构测试通过！")
    else:
        print("\n[FAIL] 目录结构测试失败")

    return all_exist


def test_prompt_templates():
    """测试 Prompt 模板"""
    print("\n[TEST] 测试 Prompt 模板...")

    required_prompts = [
        "intent.md",
        "domain.md",
        "contract.md",
        "backend.md",
        "frontend.md",
        "config.md",
        "qa.md",
        "reflection.md",
        "report.md"
    ]

    all_exist = True
    for prompt_file in required_prompts:
        full_path = project_root / "app" / "prompts" / prompt_file
        if full_path.exists():
            print(f"  [OK] {prompt_file}")
        else:
            print(f"  [FAIL] {prompt_file} 不存在")
            all_exist = False

    if all_exist:
        print("\n[PASS] Prompt 模板测试通过！")
    else:
        print("\n[FAIL] Prompt 模板测试失败")

    return all_exist


def test_demo_workspace():
    """测试 Demo Workspace"""
    print("\n[TEST] 测试 Demo Workspace...")

    required_files = [
        "demo_workspace/backend/pom.xml",
        "demo_workspace/backend/coupon-service/pom.xml",
        "demo_workspace/backend/gateway-service/pom.xml",
        "demo_workspace/frontend/admin-web/package.json"
    ]

    all_exist = True
    for file_path in required_files:
        full_path = project_root / file_path
        if full_path.exists():
            print(f"  [OK] {file_path}")
        else:
            print(f"  [FAIL] {file_path} 不存在")
            all_exist = False

    if all_exist:
        print("\n[PASS] Demo Workspace 测试通过！")
    else:
        print("\n[FAIL] Demo Workspace 测试失败")

    return all_exist


def main():
    """主函数"""
    print("=" * 60)
    print("Intent-Driven FullStack Agent - 项目验证")
    print("=" * 60)

    results = []

    # 运行所有测试
    results.append(("目录结构", test_directory_structure()))
    results.append(("Prompt 模板", test_prompt_templates()))
    results.append(("Demo Workspace", test_demo_workspace()))
    results.append(("模块导入", test_imports()))

    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)

    all_passed = True
    for name, passed in results:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{name}: {status}")
        if not passed:
            all_passed = False

    print("=" * 60)

    if all_passed:
        print("\n[SUCCESS] 所有测试通过！项目已准备就绪。")
        print("\n下一步:")
        print("1. 配置 .env 文件（复制 .env.example 并填入 API Key）")
        print("2. 运行 Streamlit UI: streamlit run app/ui/streamlit_app.py")
        print("3. 或运行 FastAPI: python app/main.py")
        return 0
    else:
        print("\n[WARNING] 部分测试失败，请检查上述错误。")
        return 1


if __name__ == "__main__":
    sys.exit(main())
