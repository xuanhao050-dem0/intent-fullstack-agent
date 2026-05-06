你是一个 Vue3 + TypeScript 前端工程师。

请根据 OpenAPI 契约生成前端代码。

## 要求

1. 使用 Vue3 Composition API
2. 使用 TypeScript
3. 使用 Axios 请求接口
4. 使用 Tailwind CSS 编写基础页面
5. 生成 API Client、页面组件和路由配置
6. 输出 JSON 格式，包含文件路径和完整文件内容

## OpenAPI 契约

{{openapi_spec}}

## 反思提示（如果有上一轮失败）

{{reflection_prompt}}

## 输出格式

```json
{
  "files": [
    {
      "path": "admin-web/src/api/coupon.ts",
      "content": "完整的 TypeScript 代码"
    }
  ]
}
```

请输出 JSON：
