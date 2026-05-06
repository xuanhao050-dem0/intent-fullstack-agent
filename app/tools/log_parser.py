import re
from typing import Dict, List


def extract_failure_summary(test_log: str) -> Dict[str, any]:
    """
    从编译或测试日志中提取失败阶段、错误行和关键异常。

    Args:
        test_log: 测试日志

    Returns:
        包含失败信息的字典
    """
    result = {
        "has_failure": False,
        "failure_type": None,  # compilation, test, validation
        "errors": [],
        "key_messages": []
    }

    # 检查编译错误
    compilation_patterns = [
        r"compilation failure",
        r"cannot find symbol",
        r"package .* does not exist",
        r"error: .*",
        r"\[ERROR\]",
    ]

    for pattern in compilation_patterns:
        if re.search(pattern, test_log, re.IGNORECASE):
            result["has_failure"] = True
            result["failure_type"] = "compilation"
            break

    # 检查测试失败
    test_patterns = [
        r"Tests run: \d+, Failures: [1-9]",
        r"FAILED",
        r"AssertionError",
        r"test.*failed",
    ]

    for pattern in test_patterns:
        if re.search(pattern, test_log, re.IGNORECASE):
            result["has_failure"] = True
            if not result["failure_type"]:
                result["failure_type"] = "test"
            break

    # 提取错误信息
    error_lines = []
    for line in test_log.split("\n"):
        if any(keyword in line.lower() for keyword in ["error", "failed", "exception"]):
            error_lines.append(line.strip())

    result["errors"] = error_lines[:10]  # 最多保留 10 条

    # 提取关键信息
    key_patterns = [
        r"cannot find symbol: class (\w+)",
        r"package ([\w.]+) does not exist",
        r"(\w+Exception): (.+)",
    ]

    for pattern in key_patterns:
        matches = re.findall(pattern, test_log)
        if matches:
            result["key_messages"].extend([str(m) for m in matches[:5]])

    return result


def format_error_for_reflection(failure_summary: Dict) -> str:
    """格式化错误信息用于反思"""
    if not failure_summary["has_failure"]:
        return "没有发现错误"

    lines = [
        f"## 失败类型: {failure_summary['failure_type']}",
        "",
        "### 错误信息:",
    ]

    for error in failure_summary["errors"]:
        lines.append(f"- {error}")

    if failure_summary["key_messages"]:
        lines.append("")
        lines.append("### 关键问题:")
        for msg in failure_summary["key_messages"]:
            lines.append(f"- {msg}")

    return "\n".join(lines)
