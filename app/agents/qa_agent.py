from app.config import Config
from app.tools.command_runner import run_command
from app.tools.openapi_validator import validate_openapi
from app.tools.file_writer import write_file
from app.tools.log_parser import extract_failure_summary


def qa_agent(state: dict) -> dict:
    """
    QA Agent: 测试与编译验证
    """
    print("\n✅ QA Agent: 开始测试验证...")

    test_logs = []
    all_success = True

    # 1. OpenAPI 验证
    print("  → 验证 OpenAPI 规范...")
    openapi_result = validate_openapi(str(Config.OPENAPI_FILE))
    test_logs.append(f"=== OpenAPI 验证 ===\n{openapi_result['message']}\n")

    if not openapi_result["valid"]:
        all_success = False
        print(f"  ✗ OpenAPI 验证失败")

    # 2. 后端编译测试（如果存在 pom.xml）
    backend_pom = Config.COUPON_SERVICE_ROOT / "pom.xml"
    if backend_pom.exists():
        print("  → 编译后端代码...")
        result = run_command(
            "mvn clean compile",
            str(Config.COUPON_SERVICE_ROOT),
            timeout=180
        )
        test_logs.append(f"=== 后端编译 ===\n{result['stdout']}\n{result['stderr']}\n")

        if not result["success"]:
            all_success = False
            print(f"  ✗ 后端编译失败")
        else:
            print(f"  ✓ 后端编译成功")

            # 运行测试
            print("  → 运行后端测试...")
            test_result = run_command(
                "mvn test",
                str(Config.COUPON_SERVICE_ROOT),
                timeout=180
            )
            test_logs.append(f"=== 后端测试 ===\n{test_result['stdout']}\n{test_result['stderr']}\n")

            if not test_result["success"]:
                all_success = False
                print(f"  ✗ 后端测试失败")
            else:
                print(f"  ✓ 后端测试通过")
    else:
        print("  ⊘ 跳过后端测试（未找到 pom.xml）")

    # 3. 前端编译测试（如果存在 package.json）
    frontend_package = Config.ADMIN_WEB_ROOT / "package.json"
    if frontend_package.exists():
        print("  → 编译前端代码...")
        result = run_command(
            "npm run build",
            str(Config.ADMIN_WEB_ROOT),
            timeout=180
        )
        test_logs.append(f"=== 前端编译 ===\n{result['stdout']}\n{result['stderr']}\n")

        if not result["success"]:
            all_success = False
            print(f"  ✗ 前端编译失败")
        else:
            print(f"  ✓ 前端编译成功")
    else:
        print("  ⊘ 跳过前端测试（未找到 package.json）")

    # 保存测试日志
    full_log = "\n".join(test_logs)
    write_file(Config.TEST_RESULT_FILE, full_log)

    # 分析失败原因
    failed_stage = None
    if not all_success:
        failure_summary = extract_failure_summary(full_log)
        if "compilation" in full_log.lower() or "cannot find symbol" in full_log.lower():
            failed_stage = "backend"
        elif "frontend" in full_log.lower() or "npm" in full_log.lower():
            failed_stage = "frontend"

    print(f"\n{'✓' if all_success else '✗'} 测试{'通过' if all_success else '失败'}")

    return {
        **state,
        "test_success": all_success,
        "test_log": full_log,
        "failed_stage": failed_stage
    }
