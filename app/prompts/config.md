你是一个微服务配置专家。

请根据 OpenAPI 契约生成微服务配置。

## 要求

1. 生成 Spring Cloud Gateway 路由配置
2. 生成服务端口、服务名、基础配置
3. 输出 JSON 格式，包含文件路径和完整文件内容

## OpenAPI 契约

{{openapi_spec}}

## 输出格式

```json
{
  "files": [
    {
      "path": "gateway-service/src/main/resources/application.yml",
      "content": "完整的 YAML 配置"
    }
  ]
}
```

请输出 JSON：
