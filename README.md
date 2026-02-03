# TrustDoubt - 信任度排查系统

## 项目简介

TrustDoubt 是一个企业级信任度排查系统，用于定义具体事项的信任度评估。通过多维度指标评判体系，对案例进行综合评分和可信度判断。

## 核心功能

### 1. 事项管理
- 定义信任度排查事项（如融合基因可信度排查）
- 配置事项的评估维度和权重

### 2. 维度管理
- 创建评估维度（如是否有IGV断点、是否有融合reads等）
- 维度分数配置（总和为100分）
- 维度有效性投票机制

### 3. 案例管理
- 创建新的评估案例
- 对各维度进行标记和评分
- 自动计算总分和可信度判断

### 4. 投票系统
- 用户对事项、维度进行投票
- 支持赞成/质疑投票
- 投票评论功能
- 维度有效性标记

### 5. 用户管理
- 用户注册和登录
- JWT认证
- 权限管理

## 技术栈

- **后端**: Django + Django REST Framework
- **前端**: Vue 3 + Composition API + TypeScript
- **数据库**: PostgreSQL
- **缓存**: Redis
- **容器化**: Docker + Docker Compose
- **认证**: JWT

## 快速开始

### 环境要求
- Docker
- Docker Compose
- Node.js 18+ (开发时)
- Python 3.11+ (开发时)

### 启动项目

1. 克隆项目
```bash
git clone <repository-url>
cd TrustDoubt
```

2. 启动所有服务
```bash
docker-compose up -d
```

3. 数据库迁移
```bash
docker-compose exec backend python manage.py migrate
```

4. 创建超级用户
```bash
docker-compose exec backend python manage.py createsuperuser
```

5. 访问应用
- 前端: http://localhost:3000
- 后端API: http://localhost:8000/api
- 管理后台: http://localhost:8000/admin

## 开发指南

### 后端开发
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

### 前端开发
```bash
cd frontend
npm install
npm run dev
```

## 项目结构

```
TrustDoubt/
├── backend/                 # Django 后端
│   ├── trustdoubt/         # 主应用
│   ├── apps/               # 业务模块
│   └── requirements.txt    # Python 依赖
├── frontend/               # Vue3 前端
│   ├── src/
│   │   ├── components/     # 组件
│   │   ├── views/         # 页面
│   │   ├── stores/        # 状态管理
│   │   └── composables/   # 组合式函数
│   └── package.json       # Node.js 依赖
├── docker-compose.yaml     # Docker 编排
└── README.md              # 项目文档
```

## API 文档

启动后端服务后，访问 http://localhost:8000/api/docs 查看完整API文档。

## 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 发起 Pull Request

## 许可证

MIT License