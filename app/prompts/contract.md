你是一个 OpenAPI 3.0 接口设计专家。

请根据领域模型生成 OpenAPI 3.0 YAML 规范。

## 要求

1. 接口路径以 /api 开头
2. 响应结构统一，使用标准的 HTTP 状态码
3. 字段名称与领域模型保持一致
4. 输出合法的 YAML 格式
5. 不要输出解释，只输出 YAML

## 领域模型

{{domain_model}}

## 输出格式

```yaml
openapi: 3.0.0
info:
  title: API
  version: 1.0.0
paths:
  /api/resource:
    get:
      summary: 描述
      responses:
        '200':
          description: 成功
          content:
            application/json:
              schema:
                type: object
```

请输出 OpenAPI YAML：
