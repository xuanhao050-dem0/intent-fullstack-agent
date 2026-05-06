import subprocess
from pathlib import Path
from typing import Optional


def get_git_diff(repo_path: str) -> str:
    """
    返回当前工作区 git diff。

    Args:
        repo_path: Git 仓库路径

    Returns:
        Git diff 内容
    """
    try:
        result = subprocess.run(
            ["git", "diff"],
            cwd=repo_path,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )

        if result.returncode == 0:
            return result.stdout
        else:
            return f"获取 git diff 失败: {result.stderr}"

    except Exception as e:
        return f"获取 git diff 失败: {str(e)}"


def init_git_repo(repo_path: str) -> bool:
    """初始化 Git 仓库"""
    try:
        subprocess.run(
            ["git", "init"],
            cwd=repo_path,
            capture_output=True,
            check=True
        )
        return True
    except:
        return False


def git_add_all(repo_path: str) -> bool:
    """添加所有文件到暂存区"""
    try:
        subprocess.run(
            ["git", "add", "."],
            cwd=repo_path,
            capture_output=True,
            check=True
        )
        return True
    except:
        return False
