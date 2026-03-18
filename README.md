# 度物科技文献搜索系统

## 项目结构

```
duowu-search/
├── server.py              # Python后端服务器（推荐）
├── server.js             # Node.js后端服务器
├── vercel.json           # Vercel部署配置
├── requirements.txt       # Python依赖
├── package.json          # Node.js依赖
├── public/               # 前端页面
│   ├── index.html        # 搜索首页
│   ├── result.html      # 结果页面
│   ├── style.css        # 样式文件
│   ├── script.js        # 前端逻辑
│   └── Duowu-logo-7.png
├── data/                 # 数据文件
│   ├── md_enhanced/     # MD文件 (16个)
│   └── json/            # JSON文件 (15个)
└── README.md
```

## 安装和运行

### 方式一：Python（推荐）

```bash
# 进入项目目录
cd duowu-search

# 安装依赖
pip3 install flask

# 启动服务器
python3 server.py
```

访问：http://localhost:3000

### 方式二：Node.js

```bash
# 进入项目目录
cd duowu-search

# 安装依赖
npm install

# 启动服务器
npm start
```

## 数据说明

- **MD文件**：`data/md_enhanced/`
- **JSON文件**：`data/json/`

所有数据文件都存储在 `data` 文件夹中，方便部署和迁移。

## 部署到Vercel

1. 将项目上传到GitHub
2. 在 https://vercel.com 导入项目
3. Vercel会自动识别Python/Flask项目
4. 部署完成后获得在线网址

## 功能说明

1. **搜索页面** - 选择多个关键词（可多选）：
   - 微生物、水稻、玉米、苜蓿、小麦、蛋白质、单细胞
   - 其他（自定义输入）

2. **匹配逻辑**：
   - OR：满足任一关键词
   - AND：满足全部关键词

3. **结果页面** - 显示：
   - 文献标题（从MD文件提取）
   - 匹配的关键词
   - 文献原文链接（DOI）
   - 文献结果（JSON中的title和summary）
