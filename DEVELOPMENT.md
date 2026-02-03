# TrustDoubt 开发指南

## 项目架构

### 技术栈
- **后端**: Django 4.2 + Django REST Framework
- **前端**: Vue 3 + TypeScript + Element Plus
- **数据库**: PostgreSQL 15
- **缓存**: Redis 7
- **容器化**: Docker + Docker Compose

### 目录结构
```
TrustDoubt/
├── backend/                 # Django 后端
│   ├── trustdoubt/         # 项目配置
│   ├── authentication/     # 用户认证模块
│   ├── trust_items/        # 信任度事项模块
│   ├── dimensions/         # 评估维度模块
│   ├── cases/             # 评估案例模块
│   ├── voting/            # 投票系统模块
│   ├── requirements.txt   # Python 依赖
│   └── manage.py          # Django 管理脚本
├── frontend/               # Vue 3 前端
│   ├── src/
│   │   ├── components/    # 公共组件
│   │   ├── views/         # 页面组件
│   │   ├── stores/        # Pinia 状态管理
│   │   ├── utils/         # 工具函数
│   │   ├── types/         # TypeScript 类型定义
│   │   └── router/        # 路由配置
│   ├── package.json       # Node.js 依赖
│   └── vite.config.ts     # Vite 配置
└── docker-compose.yaml     # Docker 编排配置
```

## 后端开发

### 数据模型设计

#### 核心模型关系
```
User (用户)
  └── TrustItem (信任度事项)
      ├── Dimension (评估维度)
      │   └── Vote (投票)
      └── Case (评估案例)
          └── CaseEvaluation (案例评估)
```

#### 模型设计原则
1. 使用 UUID7 作为主键，确保全局唯一性
2. 包含创建时间和更新时间字段
3. 软删除：使用 is_active 字段标记删除状态
4. 审计字段：记录创建者和修改者
5. 数据完整性：使用数据库约束和模型验证

### API 设计原则

#### RESTful API 规范
- 使用 HTTP 方法表示操作：GET、POST、PUT、DELETE、PATCH
- 使用复数名词作为资源名称
- 使用嵌套资源表示关系：`/trust-items/{id}/dimensions/`
- 统一的响应格式和错误处理

#### 序列化器设计
- 分离创建/更新和详情序列化器
- 使用嵌套序列化器处理关联数据
- 实现自定义验证逻辑
- 提供只读字段用于计算属性

#### 视图设计
- 使用 ViewSet 提供标准 CRUD 操作
- 实现自定义 Action 处理特殊业务逻辑
- 使用过滤器实现查询参数
- 实现分页和搜索功能

### 认证和权限

#### JWT 认证
- 使用 SimpleJWT 实现 Token 认证
- 访问令牌有效期：60分钟
- 刷新令牌有效期：7天
- 支持 Token 刷新机制

#### 权限控制
- 基于 Django 的权限系统
- 对象级权限：用户只能操作自己创建的资源
- 功能级权限：不同角色有不同操作权限

### 数据库优化

#### 查询优化
- 使用 `select_related` 和 `prefetch_related` 减少数据库查询
- 实现数据库索引优化查询性能
- 使用 `only()` 和 `defer()` 减少数据传输
- 实现查询缓存

#### 迁移管理
- 每个功能变更创建独立的迁移文件
- 使用数据迁移处理数据结构变更
- 生产环境迁移需要回滚方案

## 前端开发

### 组件设计原则

#### Vue 3 Composition API
- 使用 `<script setup>` 语法
- 将逻辑封装在 composables 中
- 使用 TypeScript 确保类型安全
- 响应式数据使用 ref 和 reactive

#### 组件结构
```
components/
├── common/              # 通用组件
│   ├── BaseTable.vue   # 基础表格
│   ├── BaseForm.vue    # 基础表单
│   └── BaseModal.vue   # 基础模态框
├── business/           # 业务组件
│   ├── TrustItemCard.vue
│   ├── DimensionForm.vue
│   └── CaseEvaluation.vue
└── layout/            # 布局组件
    ├── MainLayout.vue
    └── Sidebar.vue
```

#### 状态管理
- 使用 Pinia 进行状态管理
- 按业务模块组织 Store
- 异步操作使用 Actions
- 计算属性使用 Getters

### 路由设计

#### 路由结构
```
/                        # 仪表盘
/auth                    # 认证相关
  /login                # 登录
  /register             # 注册
  /profile              # 个人资料
/trust-items            # 信任度事项
  /                     # 列表
  /create               # 创建
  /:id                  # 详情
/dimensions             # 评估维度
/cases                  # 评估案例
  /                     # 列表
  /create               # 创建
  /:id                  # 详情
/voting                 # 投票管理
```

#### 路由守卫
- 检查认证状态
- 权限验证
- 页面标题设置
- 进度条显示

### API 集成

#### HTTP 客户端
- 使用 Axios 作为 HTTP 客户端
- 统一的请求和响应拦截器
- 自动 Token 刷新机制
- 错误处理和用户提示

#### API 接口封装
```typescript
// 示例：信任度事项 API
export const trustItemApi = {
  getList: (params?: any) => api.get('/trust-items/', { params }),
  getDetail: (id: string) => api.get(`/trust-items/${id}/`),
  create: (data: any) => api.post('/trust-items/', data),
  update: (id: string, data: any) => api.put(`/trust-items/${id}/`, data),
  delete: (id: string) => api.delete(`/trust-items/${id}/`)
}
```

## 开发环境搭建

### 后端开发环境
```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env

# 数据库迁移
python manage.py migrate

# 启动开发服务器
python manage.py runserver
```

### 前端开发环境
```bash
# 安装依赖
npm install

# 配置环境变量
cp .env.example .env

# 启动开发服务器
npm run dev

# 类型检查
npm run type-check

# 代码检查
npm run lint
```

## 代码规范

### Python 代码规范
- 遵循 PEP 8 编码规范
- 使用 Black 进行代码格式化
- 使用 Flake8 进行代码检查
- 使用 isort 进行导入排序

### TypeScript 代码规范
- 使用 ESLint + Prettier
- 遵循 Vue 3 官方风格指南
- 使用 TypeScript 严格模式
- 组件命名使用 PascalCase

### 提交规范
使用 Conventional Commits 规范：
```
feat: 新功能
fix: 修复bug
docs: 文档更新
style: 代码格式调整
refactor: 代码重构
test: 测试相关
chore: 构建过程或辅助工具的变动
```

## 测试

### 后端测试
```bash
# 运行所有测试
python manage.py test

# 运行特定应用测试
python manage.py test trust_items

# 生成测试覆盖率报告
coverage run --source='.' manage.py test
coverage report
```

### 前端测试
```bash
# 运行单元测试
npm run test

# 运行端到端测试
npm run test:e2e
```

## 部署

### 开发环境部署
```bash
# 使用 Docker Compose
docker-compose -f docker-compose.dev.yml up -d
```

### 生产环境部署
```bash
# 构建生产镜像
docker-compose -f docker-compose.prod.yml build

# 启动生产服务
docker-compose -f docker-compose.prod.yml up -d

# 执行数据库迁移
docker-compose exec backend python manage.py migrate
```

### 监控和日志
- 使用 Prometheus + Grafana 进行监控
- 集成 Sentry 进行错误追踪
- 使用 ELK Stack 进行日志分析
- 设置告警规则

## 性能优化

### 后端优化
- 数据库查询优化
- Redis 缓存策略
- 异步任务处理
- API 响应压缩

### 前端优化
- 组件懒加载
- 路由懒加载
- 静态资源压缩
- CDN 加速

## 安全考虑

### 后端安全
- SQL 注入防护
- XSS 攻击防护
- CSRF 保护
- API 访问限流

### 前端安全
- 输入验证和过滤
- 敏感信息加密
- 安全的 Token 存储
- CSP 内容安全策略

## 故障排查

### 常见问题
1. 数据库连接失败
2. Token 认证问题
3. CORS 跨域问题
4. 容器启动失败

### 调试工具
- Django Debug Toolbar
- Vue DevTools
- 浏览器开发者工具
- Docker 日志查看

## 扩展开发

### 添加新功能模块
1. 创建 Django 应用
2. 定义数据模型
3. 实现序列化器和视图
4. 配置 URL 路由
5. 创建前端页面和组件
6. 添加路由和状态管理

### 集成第三方服务
1. 安装相应的 Python/JavaScript 包
2. 配置服务认证信息
3. 实现API集成
4. 添加错误处理和重试机制
5. 更新文档和测试