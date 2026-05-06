#!/bin/bash
# 项目安装脚本

echo "============================================================"
echo "Intent-Driven FullStack Agent - 安装脚本"
echo "============================================================"

# 检查 Python 版本
echo ""
echo "[1/5] 检查 Python 版本..."
python_version=$(python --version 2>&1 | awk '{print $2}')
echo "当前 Python 版本: $python_version"

# 安装 Python 依赖
echo ""
echo "[2/5] 安装 Python 依赖..."
pip install -r requirements.txt

# 创建 .env 文件
echo ""
echo "[3/5] 创建环境配置文件..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "已创建 .env 文件，请编辑并填入你的 API Key"
else
    echo ".env 文件已存在，跳过"
fi

# 确保输出目录存在
echo ""
echo "[4/5] 创建输出目录..."
mkdir -p outputs
echo "输出目录已创建"

# 运行测试
echo ""
echo "[5/5] 运行项目验证..."
python test_setup.py

echo ""
echo "============================================================"
echo "安装完成！"
echo "============================================================"
echo ""
echo "下一步："
echo "1. 编辑 .env 文件，填入你的 OPENAI_API_KEY"
echo "2. 运行 Streamlit UI: streamlit run app/ui/streamlit_app.py"
echo "3. 或运行 FastAPI: python app/main.py"
echo ""
