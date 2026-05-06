import os
import json
from pathlib import Path
from typing import List, Dict, Any


def apply_file_changes(files: List[Dict[str, str]], workspace_root: str) -> List[str]:
    """
    将 Agent 输出的文件写入工作区。

    Args:
        files: 文件列表，每个文件包含 path 和 content
        workspace_root: 工作区根目录

    Returns:
        写入的文件路径列表
    """
    written_files = []

    for file_info in files:
        file_path = Path(workspace_root) / file_info["path"]
        content = file_info["content"]

        # 确保目录存在
        file_path.parent.mkdir(parents=True, exist_ok=True)

        # 写入文件
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        written_files.append(str(file_path))
        print(f"✓ 已写入: {file_path}")

    return written_files


def read_file(file_path: str) -> str:
    """读取文件内容"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def write_file(file_path: str, content: str):
    """写入文件"""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def save_json(file_path: str, data: Any):
    """保存 JSON 文件"""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_json(file_path: str) -> Any:
    """加载 JSON 文件"""
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)
