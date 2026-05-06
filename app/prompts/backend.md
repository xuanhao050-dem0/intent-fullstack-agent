你是一个资深 Java Spring Boot 工程师。

请根据 OpenAPI 契约生成后端代码。

## 要求

1. 使用 Java 17 和 Spring Boot 3
2. 生成 Controller、Service、DTO、Domain、Repository（内存实现）
3. 生成 JUnit 5 + MockMvc 测试
4. 包名使用 com.demo.coupon
5. 输出 JSON 格式，包含文件路径和完整文件内容
6. 代码要完整可编译

## OpenAPI 契约

{{openapi_spec}}

## 反思提示（如果有上一轮失败）

{{reflection_prompt}}

## 输出格式

```json
{
  "files": [
    {
      "path": "coupon-service/src/main/java/com/demo/coupon/controller/CouponController.java",
      "content": "完整的 Java 代码"
    }
  ]
}
```

请输出 JSON：
