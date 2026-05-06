# 意图驱动全栈代码自主生成与演进系统 Demo

基于 Multi-Agent 与长上下文理解的意图驱动全栈代码自主生成与演进系统。

## 功能特性

- 🎯 自然语言需求自动拆解
- 🏗️ 领域模型自动设计
- 📝 OpenAPI 契约自动生成
- ⚙️ Spring Boot 后端代码自动生成
- 🎨 Vue3 前端页面自动生成
- 🔧 微服务配置自动生成
- ✅ 自动测试与验证
- 🔄 失败自动修复
- 📊 交付报告自动生成

## 技术栈

### 编排层
- Python 3.11+
- LangGraph
- FastAPI
- Streamlit

### 目标工程
- 后端：Java 17 + Spring Boot 3
- 前端：Vue3 + TypeScript + Vite
- 契约：OpenAPI 3.0

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 API Key
```

### 3. 运行 Streamlit 演示

```bash
streamlit run app/ui/streamlit_app.py
```

### 4. 或使用 FastAPI

```bash
python app/main.py
```

## 项目结构

```
intent-fullstack-agent-demo/
├── app/                    # 核心应用代码
│   ├── agents/            # 9 个专业 Agent
│   ├── graph/             # LangGraph 工作流
│   ├── tools/             # 工具函数
│   ├── prompts/           # Prompt 模板
│   └── ui/                # Streamlit UI
├── demo_workspace/        # 生成代码工作区
│   ├── backend/           # Spring Boot 后端
│   └── frontend/          # Vue3 前端
└── outputs/               # 输出文件
```

## Demo 场景

为电商系统新增优惠券功能：
1. 用户可以查询当前可领取的优惠券列表
2. 用户可以领取某张优惠券
3. 用户可以查询自己已经领取的优惠券

## 开发路线

- [x] Day 1: 搭建基础工程
- [x] Day 2: 实现生成链路
- [x] Day 3: 实现测试与反思闭环

## License

MIT
