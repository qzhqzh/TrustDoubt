# 🚀 Git 推送指南

## 第一步：在 GitHub 创建仓库

1. 登录 GitHub.com
2. 点击右上角的 "+" 号，选择 "New repository"
3. 仓库名称填写：`TrustDoubt`
4. 选择 Public 或 Private（根据你的需要）
5. **不要**勾选 "Initialize this repository with a README"
6. 点击 "Create repository"

## 第二步：更新远程仓库地址

### 方法一：直接替换远程地址（推荐）
```bash
# 将 YOUR_USERNAME 替换为你的 GitHub 用户名
git remote set-url origin https://github.com/YOUR_USERNAME/TrustDoubt.git
```

### 方法二：删除后重新添加
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/TrustDoubt.git
```

## 第三步：推送代码到 GitHub

```bash
# 推送到 main 分支（GitHub 默认分支）
git push -u origin master

# 或者如果你想推送到 main 分支
git branch -M main
git push -u origin main
```

## 第四步：验证推送

1. 刷新你创建的 GitHub 仓库页面
2. 确认所有文件都已经成功上传
3. 检查 .gitignore 是否正确过滤了不需要的文件

## 📋 已配置的 .gitignore 规则

✅ **已忽略的文件类型：**
- Python 缓存文件 (`__pycache__/`, `*.pyc`)
- Node.js 依赖 (`node_modules/`)
- 环境变量文件 (`.env`, `.env.*`)
- 构建输出文件 (`dist/`, `staticfiles/`)
- IDE 配置文件 (`.vscode/`, `.idea/`)
- 操作系统文件 (`.DS_Store`, `Thumbs.db`)
- 数据库文件 (`*.db`, `*.sqlite`)
- 日志文件 (`*.log`, `logs/`)

✅ **保留的重要文件：**
- 源代码
- 配置文件模板 (`.env.example`)
- 文档文件
- Docker 配置文件
- 启动脚本

## 🔧 可能遇到的问题

### 问题1：推送被拒绝
```bash
# 解决方案：强制推送（谨慎使用）
git push -f origin master
```

### 问题2：认证失败
```bash
# 解决方案：配置 GitHub Personal Access Token
git remote set-url origin https://YOUR_TOKEN@github.com/YOUR_USERNAME/TrustDoubt.git
```

### 问题3：分支名不匹配
```bash
# 将本地 master 分支重命名为 main
git branch -M main
git push -u origin main
```

## 📝 推送后的下一步

1. **设置 GitHub Pages**（如果需要）
2. **配置 GitHub Actions**（自动化部署）
3. **添加 Collaborators**（团队协作）
4. **设置 Branch Protection Rules**（代码保护）
5. **配置 Issue Templates**（问题模板）

## 🎉 完成！

推送完成后，你的项目就在 GitHub 上了，可以：
- 邀请其他开发者协作
- 使用 Issue 和 Pull Request
- 设置自动化 CI/CD
- 部署到生产环境