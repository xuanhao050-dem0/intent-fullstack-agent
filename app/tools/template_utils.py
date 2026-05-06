from pathlib import Path
from typing import Dict, Any


def load_template(template_name: str, prompts_dir: Path) -> str:
    """
    加载 Prompt 模板。

    Args:
        template_name: 模板名称（不含扩展名）
        prompts_dir: Prompts 目录路径

    Returns:
        模板内容
    """
    template_path = prompts_dir / f"{template_name}.md"

    if not template_path.exists():
        return f"# {template_name} Prompt\n\n模板文件不存在"

    with open(template_path, "r", encoding="utf-8") as f:
        return f.read()


def render_template(template: str, variables: Dict[str, Any]) -> str:
    """
    渲染模板，替换变量。

    Args:
        template: 模板内容
        variables: 变量字典

    Returns:
        渲染后的内容
    """
    result = template

    for key, value in variables.items():
        placeholder = f"{{{{{key}}}}}"
        result = result.replace(placeholder, str(value))

    return result
