import yaml
from openapi_spec_validator import validate_spec
from openapi_spec_validator.readers import read_from_filename
from typing import Dict, Any


def validate_openapi(spec_path: str) -> Dict[str, Any]:
    """
    校验 OpenAPI 3.0 YAML 是否合法。

    Args:
        spec_path: OpenAPI 文件路径

    Returns:
        包含 valid 和 errors 的字典
    """
    try:
        # 读取并解析 YAML
        spec_dict, spec_url = read_from_filename(spec_path)

        # 验证规范
        validate_spec(spec_dict)

        return {
            "valid": True,
            "errors": [],
            "message": "OpenAPI 规范验证通过"
        }

    except Exception as e:
        return {
            "valid": False,
            "errors": [str(e)],
            "message": f"OpenAPI 规范验证失败: {str(e)}"
        }


def load_openapi_spec(spec_path: str) -> Dict[str, Any]:
    """加载 OpenAPI 规范"""
    with open(spec_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
