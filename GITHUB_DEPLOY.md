# 度物科技文献搜索系统

本地运行: `python3 server.py`，访问 http://localhost:3000

## 上传GitHub步骤

### 1. 在GitHub创建新仓库
- 登录 GitHub.com
- 点击 "+" → "New repository"
- Repository name: `duowu-search`
- 选择 "Public"
- 点击 "Create repository"
- 复制仓库URL (如: https://github.com/你的用户名/duowu-search.git)

### 2. 在终端运行以下命令

```bash
cd /Users/dian\ 1/.openclaw/workspace/duowu-search

# 配置git（替换为你的邮箱和用户名）
git config --global user.email "your@email.com"
git config --global user.name "Your Name"

# 初始化
git init

# 添加远程仓库（替换为你的仓库URL）
git remote add origin https://github.com/你的用户名/duowu-search.git

# 添加文件
git add .

# 提交
git commit -m "Initial commit"

# 推送到GitHub
git push -u origin main
```

### 3. 部署到Vercel（可选）
- 访问 https://vercel.com
- 用GitHub登录
- 点击 "New Project"
- 导入你的duowu-search仓库
- Vercel会自动识别为Python/Flask项目
- 部署完成后获得一个在线网址
