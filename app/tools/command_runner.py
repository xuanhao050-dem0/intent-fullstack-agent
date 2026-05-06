import subprocess
from typing import Dict, List, Union


def run_command(
    command: Union[str, List[str]],
    cwd: str,
    timeout: int = 120
) -> Dict[str, any]:
    """
    执行命令并返回结果。

    Args:
        command: 命令字符串或命令列表
        cwd: 工作目录
        timeout: 超时时间（秒）

    Returns:
        包含 stdout, stderr, exit_code 的字典
    """
    try:
        if isinstance(command, str):
            # 如果是字符串，使用 shell=True
            result = subprocess.run(
                command,
                cwd=cwd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=timeout,
                encoding="utf-8",
                errors="replace"
            )
        else:
            # 如果是列表，直接执行
            result = subprocess.run(
                command,
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=timeout,
                encoding="utf-8",
                errors="replace"
            )

        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
            "success": result.returncode == 0
        }

    except subprocess.TimeoutExpired:
        return {
            "stdout": "",
            "stderr": f"命令执行超时（{timeout}秒）",
            "exit_code": -1,
            "success": False
        }

    except Exception as e:
        return {
            "stdout": "",
            "stderr": f"命令执行失败: {str(e)}",
            "exit_code": -1,
            "success": False
        }
