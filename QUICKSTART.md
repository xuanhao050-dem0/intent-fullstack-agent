# 快速开始指南

## 1. 环境准备

### 1.1 安装 Python 依赖

```bash
cd intent-fullstack-agent-demo
pip install -r requirements.txt
```

### 1.2 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的 OpenAI API Key：

```env
OPENAI_API_KEY=sk-your-api-key-here
MODEL_NAME=gpt-4-turbo-preview
MAX_ITERATIONS=3
WORKSPACE_ROOT=./demo_workspace
OUTPUT_DIR=./outputs
```

### 1.3 安装 Java 和 Maven（用于后端编译测试）

- Java 17+
- Maven 3.8+

### 1.4 安装 Node.js 和 npm（用于前端编译测试）

- Node.js 18+
- npm 或 pnpm

## 2. 运行方式

### 方式一：使用 Streamlit UI（推荐）

```bash
streamlit run app/ui/streamlit_app.py
```

然后在浏览器中打开 `http://localhost:8501`

### 方式二：使用 FastAPI

```bash
python app/main.py
```

然后访问：
- API 文档: `http://localhost:8000/docs`
- 创建任务: `POST http://localhost:8000/tasks`
- 执行任务: `POST http://localhost:8000/tasks/{task_id}/run`
- 查询状态: `GET http://localhost:8000/tasks/{task_id}`
- 获取报告: `GET http://localhost:8000/tasks/{task_id}/report`

## 3. 使用示例

### 3.1 输入需求

```text
请为电商系统新增优惠券功能：
1. 用户可以查询当前可领取的优惠券列表；
2. 用户可以领取某张优惠券；
3. 用户可以查询自己已经领取的优惠券；
4. 后端使用 Spring Boot，接口符合 OpenAPI 3.0；
5. 前端使用 Vue3 + TypeScript + Axios + Tailwind CSS；
6. 需要补充 Mock 测试和基础单元测试。
```

### 3.2 系统执行流程

1. **Intent Agent**: 解析需求，生成任务 DAG
2. **Domain Agent**: 设计领域模型
3. **Contract Agent**: 生成 OpenAPI 契约
4. **Backend Agent**: 生成 Spring Boot 后端代码
5. **Frontend Agent**: 生成 Vue3 前端代码
6. **Config Agent**: 生成网关配置
7. **QA Agent**: 执行测试验证
8. **Reflection Agent**: 如果测试失败，分析原因并生成修复提示
9. **Report Agent**: 生成交付报告

### 3.3 输出结果

系统会在 `outputs/` 目录生成以下文件：

- `task_dag.json`: 任务拆解结果
- `domain_model.md`: 领域模型
- `openapi.yaml`: OpenAPI 契约
- `test_result.log`: 测试日志
- `reflection_prompt.md`: 反思提示（如果有失败）
- `delivery_report.md`: 交付报告

生成的代码在 `demo_workspace/` 目录：

- `backend/coupon-service/`: Spring Boot 后端代码
- `backend/gateway-service/`: 网关配置
- `frontend/admin-web/`: Vue3 前端代码

## 4. 测试生成的代码

### 4.1 测试后端

```bash
cd demo_workspace/backend/coupon-service
mvn clean test
```

### 4.2 测试前端

```bash
cd demo_workspace/frontend/admin-web
npm install
npm run build
```

## 5. 常见问题

### Q1: OpenAI API 调用失败

**A**: 检查 `.env` 文件中的 `OPENAI_API_KEY` 是否正确配置。

### Q2: 后端编译失败

**A**: 确保安装了 Java 17+ 和 Maven 3.8+。

### Q3: 前端编译失败

**A**: 确保安装了 Node.js 18+ 和 npm。

### Q4: 生成的代码不完整

**A**: 可以增加 `MAX_ITERATIONS` 的值，让系统有更多次修复机会。

## 6. 自定义配置

### 6.1 修改模型

在 `.env` 中修改 `MODEL_NAME`：

```env
MODEL_NAME=gpt-4-turbo-preview
# 或
MODEL_NAME=gpt-3.5-turbo
```

### 6.2 修改最大迭代次数

```env
MAX_ITERATIONS=5
```

### 6.3 自定义 Prompt

编辑 `app/prompts/` 目录下的 Markdown 文件。

## 7. 开发指南

### 7.1 添加新的 Agent

1. 在 `app/agents/` 创建新的 Agent 文件
2. 在 `app/prompts/` 创建对应的 Prompt 模板
3. 在 `app/graph/workflow.py` 中注册新的 Agent

### 7.2 修改工作流

编辑 `app/graph/workflow.py`，调整节点和边的连接关系。

## 8. 项目结构

```
intent-fullstack-agent-demo/
├── app/                          # 核心应用代码
│   ├── agents/                   # 9 个专业 Agent
│   │   ├── intent_agent.py       # 需求解析
│   │   ├── domain_agent.py       # 领域建模
│   │   ├── contract_agent.py     # 契约生成
│   │   ├── backend_agent.py      # 后端生成
│   │   ├── frontend_agent.py     # 前端生成
│   │   ├── config_agent.py       # 配置生成
│   │   ├── qa_agent.py           # 测试验证
│   │   ├── reflection_agent.py   # 失败反思
│   │   └── report_agent.py       # 报告生成
│   ├── graph/                    # LangGraph 工作流
│   │   ├── state.py              # 状态定义
│   │   └── workflow.py           # 工作流编排
│   ├── tools/                    # 工具函数
│   ├── prompts/                  # Prompt 模板
│   ├── ui/                       # Streamlit UI
│   ├── config.py                 # 配置管理
│   └── main.py                   # FastAPI 入口
├── demo_workspace/               # 生成代码工作区
│   ├── backend/                  # Spring Boot 后端
│   └── frontend/                 # Vue3 前端
├── outputs/                      # 输出文件
├── requirements.txt              # Python 依赖
├── .env.example                  # 环境变量示例
└── README.md                     # 项目说明
```

## 9. 贡献指南

欢迎提交 Issue 和 Pull Request！

## 10. License

MIT License
