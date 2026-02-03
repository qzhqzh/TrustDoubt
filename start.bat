@echo off
chcp 65001 >nul

echo 🚀 启动 TrustDoubt 信任度排查系统...

REM 检查 Docker 是否安装
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker 未安装，请先安装 Docker Desktop
    pause
    exit /b 1
)

docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose 未安装，请先安装 Docker Compose
    pause
    exit /b 1
)

REM 创建必要的目录
if not exist "backend\staticfiles" mkdir backend\staticfiles
if not exist "backend\media" mkdir backend\media

REM 构建并启动服务
echo 📦 构建并启动服务...
docker-compose up -d --build

REM 等待数据库启动
echo ⏳ 等待数据库启动...
timeout /t 10 /nobreak >nul

REM 执行数据库迁移
echo 🗄️ 执行数据库迁移...
docker-compose exec backend python manage.py migrate

REM 创建超级用户
echo 👤 是否创建超级用户？(y/n)
set /p create_superuser=
if /i "%create_superuser%"=="y" (
    docker-compose exec backend python manage.py createsuperuser
)

REM 加载示例数据
echo 📊 是否加载示例数据？(y/n)
set /p load_data=
if /i "%load_data%"=="y" (
    echo 📝 正在创建示例数据...
    docker-compose exec backend python manage.py shell -c "from authentication.models import User; from trust_items.models import TrustItem; from dimensions.models import Dimension; user = User.objects.create_user(username='admin', email='admin@example.com', password='admin123', first_name='管理员', last_name='系统'); trust_item = TrustItem.objects.create(name='融合基因可信度排查', description='用于评估融合基因检测结果的可靠性和可信度', creator=user, total_score=100, threshold_score=60); dimensions = [{'name': 'IGV断点验证', 'description': '通过IGV软件验证融合断点的存在', 'score': 30}, {'name': '融合reads支持', 'description': '融合reads数量和质量达到标准', 'score': 25}, {'name': '转录本验证', 'description': '通过RNA-seq验证转录本融合', 'score': 20}, {'name': '数据库比对', 'description': '与已知融合数据库比对结果一致', 'score': 15}, {'name': '功能性验证', 'description': '通过实验验证融合蛋白功能', 'score': 10}]; [Dimension.objects.create(trust_item=trust_item, creator=user, **dim) for dim in dimensions]; print('✅ 示例数据创建完成！')"
)

echo.
echo 🎉 启动完成！
echo.
echo 📱 访问地址：
echo    前端应用: http://localhost:3000
echo    后端API:  http://localhost:8000/api
echo    管理后台: http://localhost:8000/admin
echo.
echo 📋 默认管理员账户：
echo    用户名: admin
echo    邮箱: admin@example.com
echo    密码: admin123
echo.
echo 🔧 常用命令：
echo    查看日志: docker-compose logs -f
echo    停止服务: docker-compose down
echo    重启服务: docker-compose restart
echo    进入后端: docker-compose exec backend bash
echo.
pause