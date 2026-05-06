你是一个领域建模专家。

请根据需求和任务拆解结果，设计领域模型。

## 要求

1. 给出核心实体、字段和类型
2. 给出 DTO 设计
3. 给出基础状态枚举
4. 保证后续能够生成 OpenAPI 和 Java 代码
5. 使用 Markdown 格式输出

## 需求

{{requirement}}

## 任务拆解

{{task_dag}}

## 输出格式

```markdown
# 领域模型

## 实体1

- id: Long
- field1: String
- field2: BigDecimal

## 实体2

- id: Long
- field1: String
```

请输出领域模型：
