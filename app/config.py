import os
from pathlib import Path
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class Config:
    """全局配置"""

    # API 配置
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4-turbo-preview")

    # 路径配置
    PROJECT_ROOT = Path(__file__).parent.parent
    WORKSPACE_ROOT = PROJECT_ROOT / os.getenv("WORKSPACE_ROOT", "demo_workspace")
    OUTPUT_DIR = PROJECT_ROOT / os.getenv("OUTPUT_DIR", "outputs")
    PROMPTS_DIR = PROJECT_ROOT / "app" / "prompts"

    # 工作流配置
    MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", "3"))

    # 后端配置
    BACKEND_ROOT = WORKSPACE_ROOT / "backend"
    COUPON_SERVICE_ROOT = BACKEND_ROOT / "coupon-service"
    GATEWAY_SERVICE_ROOT = BACKEND_ROOT / "gateway-service"

    # 前端配置
    FRONTEND_ROOT = WORKSPACE_ROOT / "frontend"
    ADMIN_WEB_ROOT = FRONTEND_ROOT / "admin-web"

    # 输出文件路径
    TASK_DAG_FILE = OUTPUT_DIR / "task_dag.json"
    DOMAIN_MODEL_FILE = OUTPUT_DIR / "domain_model.md"
    OPENAPI_FILE = OUTPUT_DIR / "openapi.yaml"
    GENERATION_TRACE_FILE = OUTPUT_DIR / "generation_trace.md"
    TEST_RESULT_FILE = OUTPUT_DIR / "test_result.log"
    REFLECTION_PROMPT_FILE = OUTPUT_DIR / "reflection_prompt.md"
    GIT_DIFF_FILE = OUTPUT_DIR / "git_diff.patch"
    DELIVERY_REPORT_FILE = OUTPUT_DIR / "delivery_report.md"

    @classmethod
    def ensure_dirs(cls):
        """确保所有必要的目录存在"""
        cls.WORKSPACE_ROOT.mkdir(parents=True, exist_ok=True)
        cls.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        cls.BACKEND_ROOT.mkdir(parents=True, exist_ok=True)
        cls.FRONTEND_ROOT.mkdir(parents=True, exist_ok=True)


# 初始化配置
Config.ensure_dirs()
