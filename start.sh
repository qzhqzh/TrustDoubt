#!/bin/bash

# TrustDoubt 项目启动脚本

echo "🚀 启动 TrustDoubt 信任度排查系统..."

# 检查 Docker 是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ Docker 未安装，请先安装 Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose 未安装，请先安装 Docker Compose"
    exit 1
fi

# 创建必要的目录
mkdir -p backend/staticfiles
mkdir -p backend/media

# 构建并启动服务
echo "📦 构建并启动服务..."
docker-compose up -d --build

# 等待数据库启动
echo "⏳ 等待数据库启动..."
sleep 10

# 执行数据库迁移
echo "🗄️ 执行数据库迁移..."
docker-compose exec backend python manage.py migrate

# 创建超级用户（可选）
echo "👤 创建超级用户（可选）..."
read -p "是否创建超级用户？(y/n): " create_superuser
if [[ $create_superuser == "y" || $create_superuser == "Y" ]]; then
    docker-compose exec backend python manage.py createsuperuser
fi

# 加载示例数据（可选）
echo "📊 是否加载示例数据？(y/n): "
read -p "选择: " load_data
if [[ $load_data == "y" || $load_data == "Y" ]]; then
    echo "📝 正在创建示例数据..."
    docker-compose exec backend python manage.py shell -c "
from authentication.models import User
from trust_items.models import TrustItem
from dimensions.models import Dimension

# 创建示例用户
user = User.objects.create_user(
    username='admin',
    email='admin@example.com',
    password='admin123',
    first_name='管理员',
    last_name='系统'
)

# 创建示例信任度事项
trust_item = TrustItem.objects.create(
    name='融合基因可信度排查',
    description='用于评估融合基因检测结果的可靠性和可信度',
    creator=user,
    total_score=100,
    threshold_score=60
)

# 创建示例维度
dimensions = [
    {'name': 'IGV断点验证', 'description': '通过IGV软件验证融合断点的存在', 'score': 30},
    {'name': '融合reads支持', 'description': '融合reads数量和质量达到标准', 'score': 25},
    {'name': '转录本验证', 'description': '通过RNA-seq验证转录本融合', 'score': 20},
    {'name': '数据库比对', 'description': '与已知融合数据库比对结果一致', 'score': 15},
    {'name': '功能性验证', 'description': '通过实验验证融合蛋白功能', 'score': 10}
]

for dim_data in dimensions:
    Dimension.objects.create(
        trust_item=trust_item,
        creator=user,
        **dim_data
    )

print('✅ 示例数据创建完成！')
"
fi

echo "🎉 启动完成！"
echo ""
echo "📱 访问地址："
echo "   前端应用: http://localhost:3000"
echo "   后端API:  http://localhost:8000/api"
echo "   管理后台: http://localhost:8000/admin"
echo ""
echo "📋 默认管理员账户："
echo "   用户名: admin"
echo "   邮箱: admin@example.com"
echo "   密码: admin123"
echo ""
echo "🔧 常用命令："
echo "   查看日志: docker-compose logs -f"
echo "   停止服务: docker-compose down"
echo "   重启服务: docker-compose restart"
echo "   进入后端: docker-compose exec backend bash"