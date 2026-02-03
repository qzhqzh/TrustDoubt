# TrustDoubt 部署指南

## 快速启动

### Windows 系统
```bash
# 双击运行启动脚本
start.bat
```

### Linux/macOS 系统
```bash
# 赋予执行权限并运行
chmod +x start.sh
./start.sh
```

## 手动启动

### 1. 环境要求
- Docker Desktop 4.0+
- Docker Compose 2.0+

### 2. 启动服务
```bash
# 构建并启动所有服务
docker-compose up -d --build

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f
```

### 3. 数据库初始化
```bash
# 等待服务启动后执行迁移
docker-compose exec backend python manage.py migrate

# 创建超级用户
docker-compose exec backend python manage.py createsuperuser
```

### 4. 访问应用
- 前端应用: http://localhost:3000
- 后端API: http://localhost:8000/api
- 管理后台: http://localhost:8000/admin

## 开发环境配置

### 后端开发
```bash
cd backend

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env

# 启动开发服务器
python manage.py runserver
```

### 前端开发
```bash
cd frontend

# 安装依赖
npm install

# 配置环境变量
cp .env.example .env

# 启动开发服务器
npm run dev
```

## 生产环境部署

### 环境变量配置
#### 后端 (.env)
```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DB_NAME=trustdoubt
DB_USER=postgres
DB_PASSWORD=your-secure-password
DB_HOST=db
DB_PORT=5432
REDIS_URL=redis://redis:6379/0
CORS_ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

#### 前端 (.env)
```env
VITE_API_URL=https://yourdomain.com/api
```

### HTTPS 配置
使用 Nginx 作为反向代理，配置 SSL 证书。

## 常用命令

### Docker Compose 命令
```bash
# 启动服务
docker-compose up -d

# 停止服务
docker-compose down

# 重启服务
docker-compose restart

# 查看日志
docker-compose logs -f [service_name]

# 进入容器
docker-compose exec backend bash
docker-compose exec db psql -U postgres -d trustdoubt
```

### Django 管理命令
```bash
# 创建迁移文件
python manage.py makemigrations

# 执行迁移
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 收集静态文件
python manage.py collectstatic

# 加载示例数据
python manage.py loaddata fixtures/sample_data.json
```

## 数据备份

### 数据库备份
```bash
# 备份数据库
docker-compose exec db pg_dump -U postgres trustdoubt > backup.sql

# 恢复数据库
docker-compose exec -T db psql -U postgres trustdoubt < backup.sql
```

### 媒体文件备份
```bash
# 备份媒体文件
docker run --rm -v trustdoubt_media_volume:/data -v $(pwd):/backup alpine tar czf /backup/media_backup.tar.gz -C /data .
```

## 监控和日志

### 应用日志
```bash
# 查看所有服务日志
docker-compose logs -f

# 查看特定服务日志
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### 性能监控
建议集成以下监控工具：
- Prometheus + Grafana：指标监控
- ELK Stack：日志分析
- Sentry：错误追踪

## 故障排查

### 常见问题

1. **服务无法启动**
   - 检查 Docker 是否正常运行
   - 确认端口没有被占用
   - 查看容器日志排查错误

2. **数据库连接失败**
   - 确认数据库服务已启动
   - 检查数据库连接配置
   - 验证网络连通性

3. **前端无法访问后端**
   - 检查 CORS 配置
   - 确认 API 地址配置正确
   - 验证网络代理设置

### 日志位置
- 应用日志：`docker-compose logs`
- Nginx 日志：`/var/log/nginx/`
- 系统日志：`/var/log/syslog`

## 更新部署

### 应用更新
```bash
# 拉取最新代码
git pull origin main

# 重新构建并部署
docker-compose up -d --build

# 执行数据库迁移
docker-compose exec backend python manage.py migrate

# 重启服务
docker-compose restart
```

### 零停机部署
使用蓝绿部署或滚动更新策略，确保服务不中断。