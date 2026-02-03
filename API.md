# TrustDoubt API 文档

## 概述

TrustDoubt API 提供信任度排查系统的完整后端服务，包括用户认证、事项管理、维度配置、案例评估和投票功能。

## 基础信息

- **Base URL**: `http://localhost:8000/api`
- **认证方式**: JWT Token
- **内容类型**: `application/json`

## 认证

### 用户注册
```http
POST /auth/register/
```

**请求体**:
```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "password_confirm": "string",
  "first_name": "string",
  "last_name": "string"
}
```

**响应**:
```json
{
  "user": {
    "id": "uuid",
    "username": "string",
    "email": "string",
    "first_name": "string",
    "last_name": "string"
  },
  "access": "jwt_token",
  "refresh": "jwt_refresh_token"
}
```

### 用户登录
```http
POST /auth/login/
```

**请求体**:
```json
{
  "email": "string",
  "password": "string"
}
```

### 用户登出
```http
POST /auth/logout/
```

**请求体**:
```json
{
  "refresh_token": "jwt_refresh_token"
}
```

### 获取用户资料
```http
GET /auth/profile/
Authorization: Bearer {access_token}
```

### 更新用户资料
```http
PATCH /auth/profile/
Authorization: Bearer {access_token}
```

## 信任度事项

### 获取事项列表
```http
GET /trust-items/
Authorization: Bearer {access_token}
```

**查询参数**:
- `page`: 页码
- `page_size`: 每页数量
- `search`: 搜索关键词
- `is_active`: 是否启用
- `my_items`: 只看我的事项

**响应**:
```json
{
  "count": 100,
  "next": "string",
  "previous": "string",
  "results": [
    {
      "id": "uuid",
      "name": "string",
      "description": "string",
      "creator": {
        "id": "uuid",
        "username": "string"
      },
      "total_score": 100,
      "threshold_score": 60,
      "is_active": true,
      "dimensions_count": 5,
      "cases_count": 10,
      "created_at": "datetime",
      "updated_at": "datetime"
    }
  ]
}
```

### 创建事项
```http
POST /trust-items/
Authorization: Bearer {access_token}
```

**请求体**:
```json
{
  "name": "string",
  "description": "string",
  "total_score": 100,
  "threshold_score": 60,
  "is_active": true
}
```

### 获取事项详情
```http
GET /trust-items/{id}/
Authorization: Bearer {access_token}
```

### 更新事项
```http
PUT /trust-items/{id}/
Authorization: Bearer {access_token}
```

### 删除事项
```http
DELETE /trust-items/{id}/
Authorization: Bearer {access_token}
```

### 获取事项的维度
```http
GET /trust-items/{id}/dimensions/
Authorization: Bearer {access_token}
```

### 获取事项的案例
```http
GET /trust-items/{id}/cases/
Authorization: Bearer {access_token}
```

## 评估维度

### 获取维度列表
```http
GET /dimensions/
Authorization: Bearer {access_token}
```

**查询参数**:
- `trust_item`: 所属事项ID
- `is_active`: 是否启用
- `is_validated`: 是否已验证

**响应**:
```json
{
  "count": 100,
  "results": [
    {
      "id": "uuid",
      "trust_item": {
        "id": "uuid",
        "name": "string"
      },
      "name": "string",
      "description": "string",
      "score": 30,
      "creator": {
        "id": "uuid",
        "username": "string"
      },
      "is_active": true,
      "is_validated": false,
      "validation_rate": 75.5,
      "created_at": "datetime",
      "updated_at": "datetime"
    }
  ]
}
```

### 创建维度
```http
POST /dimensions/
Authorization: Bearer {access_token}
```

**请求体**:
```json
{
  "trust_item": "uuid",
  "name": "string",
  "description": "string",
  "score": 30,
  "is_active": true
}
```

### 更新维度
```http
PUT /dimensions/{id}/
Authorization: Bearer {access_token}
```

### 删除维度
```http
DELETE /dimensions/{id}/
Authorization: Bearer {access_token}
```

## 评估案例

### 获取案例列表
```http
GET /cases/
Authorization: Bearer {access_token}
```

**查询参数**:
- `trust_item`: 所属事项ID
- `status`: 状态 (draft, in_progress, completed)
- `is_trusted`: 是否可信

**响应**:
```json
{
  "count": 100,
  "results": [
    {
      "id": "uuid",
      "trust_item": {
        "id": "uuid",
        "name": "string"
      },
      "name": "string",
      "description": "string",
      "creator": {
        "id": "uuid",
        "username": "string"
      },
      "total_score": 75,
      "is_trusted": true,
      "status": "completed",
      "status_display": "已完成",
      "evaluations": [
        {
          "id": "uuid",
          "dimension": {
            "id": "uuid",
            "name": "string"
          },
          "is_compliant": true,
          "score": 30,
          "notes": "string"
        }
      ],
      "created_at": "datetime",
      "updated_at": "datetime"
    }
  ]
}
```

### 创建案例
```http
POST /cases/
Authorization: Bearer {access_token}
```

**请求体**:
```json
{
  "trust_item": "uuid",
  "name": "string",
  "description": "string",
  "status": "draft"
}
```

### 获取案例详情
```http
GET /cases/{id}/
Authorization: Bearer {access_token}
```

### 更新案例
```http
PUT /cases/{id}/
Authorization: Bearer {access_token}
```

### 删除案例
```http
DELETE /cases/{id}/
Authorization: Bearer {access_token}
```

### 创建案例评估
```http
POST /case-evaluations/
Authorization: Bearer {access_token}
```

**请求体**:
```json
{
  "case": "uuid",
  "dimension": "uuid",
  "is_compliant": true,
  "notes": "string"
}
```

### 批量评估
```http
POST /cases/{id}/batch-evaluate/
Authorization: Bearer {access_token}
```

**请求体**:
```json
{
  "evaluations": [
    {
      "dimension": "uuid",
      "is_compliant": true,
      "notes": "string"
    }
  ]
}
```

## 投票系统

### 获取投票列表
```http
GET /voting/votes/
Authorization: Bearer {access_token}
```

**查询参数**:
- `target_type`: 目标类型 (trust_item, dimension)
- `vote_type`: 投票类型 (approve, question)

### 创建投票
```http
POST /voting/votes/
Authorization: Bearer {access_token}
```

**请求体**:
```json
{
  "target_type": "dimension",
  "dimension": "uuid",
  "vote_type": "approve",
  "comment": "string"
}
```

### 获取投票统计
```http
GET /voting/statistics/
Authorization: Bearer {access_token}
```

**响应**:
```json
{
  "count": 100,
  "results": [
    {
      "id": "uuid",
      "target_type": "dimension",
      "target_name": "string",
      "total_votes": 20,
      "approve_votes": 15,
      "question_votes": 5,
      "approve_rate": 75.0,
      "updated_at": "datetime"
    }
  ]
}
```

## 错误处理

所有API错误都会返回标准格式的错误响应：

```json
{
  "error": {
    "code": "string",
    "message": "string",
    "details": {}
  }
}
```

### 常见错误码
- `400`: 请求参数错误
- `401`: 未授权访问
- `403`: 权限不足
- `404`: 资源不存在
- `409`: 资源冲突
- `500`: 服务器内部错误

## 分页

列表接口支持分页，使用以下参数：
- `page`: 页码（从1开始）
- `page_size`: 每页数量（默认20）

**响应格式**:
```json
{
  "count": 100,
  "next": "http://api/endpoint/?page=3",
  "previous": "http://api/endpoint/?page=1",
  "results": [...]
}
```

## 搜索和过滤

列表接口支持搜索和过滤：
- `search`: 全文搜索
- `ordering`: 排序字段（支持`-`前缀降序）
- 特定字段过滤根据各接口文档

## 限流

API 实施请求限流：
- 普通用户：100请求/分钟
- 认证用户：1000请求/分钟

超出限制时返回 `429 Too Many Requests`。