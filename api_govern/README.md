# API 治理看板

## 项目介绍

API 治理看板是一个用于比较和管理 API 接口的工具，主要解决 API 设计平台与代码库之间的接口不一致问题。通过该看板，您可以：

- 读取代码 resources 目录下的 YAML 接口定义文件
- 导入 API 设计平台的 YAML 文件
- 比较代码目录、Dev 分支和 Master 分支的接口差异
- 查看接口总览统计和分布
- 快速索引和搜索接口

## 技术栈

### 后端
- Python 3.8+
- Flask
- Flask-SQLAlchemy
- MySQL
- PyYAML

### 前端
- Vue 3
- Vite
- Element Plus
- ECharts
- Axios

## 项目结构

```
api_govern/
├── backend/                  # 后端代码
│   ├── api_govern/
│   │   ├── config/           # 配置文件
│   │   ├── models/           # 数据库模型
│   │   ├── utils/            # 工具函数
│   │   ├── app.py            # 主应用
│   │   └── requirements.txt  # Python 依赖
├── frontend/                 # 前端代码
│   ├── src/
│   │   ├── components/       # 前端组件
│   │   ├── utils/            # 前端工具
│   │   ├── App.vue           # 主应用
│   │   └── main.js           # 入口文件
│   ├── package.json          # 前端依赖
│   └── vite.config.js        # Vite 配置
└── README.md                 # 项目说明
```

## 安装与启动

### 1. 环境准备

- 安装 Python 3.8+ 和 Node.js 14+
- 安装 MySQL 5.7+
- 创建名为 `api_govern` 的 MySQL 数据库

### 2. 后端安装

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 初始化数据库
# 执行 schema.sql 文件中的 SQL 语句
```

### 3. 前端安装

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 构建前端应用
npm run build
```

### 4. 启动服务

#### 后端服务

```bash
# 进入后端目录
cd backend

# 启动 Flask 开发服务器
python api_govern/app.py
```

后端服务默认运行在 `http://localhost:5000`。

#### 前端服务

```bash
# 进入前端目录
cd frontend

# 启动开发服务器
npm run dev
```

前端服务默认运行在 `http://localhost:5173`。

## 使用方法

### 1. 导入接口数据

1. **从目录导入**：在 "文件导入" 页面，选择数据源（代码目录、Dev 分支或 Master 分支），输入 YAML 文件所在目录路径，点击 "从目录导入" 按钮。

2. **上传文件**：在 "文件导入" 页面，选择数据源，点击 "点击上传" 按钮，选择要上传的 YAML 文件。

### 2. 查看总览

在 "总览" 页面，您可以看到接口的统计信息、分布情况和文件统计。

### 3. 比较差异

在 "差异比对" 页面，您可以选择不同的数据源组合（代码 vs Dev、代码 vs Master、Dev vs Master），查看它们之间的接口差异。

### 4. 快速索引

在 "接口索引" 页面，您可以通过搜索框输入关键词，快速查找接口。

## 配置说明

### 后端配置

修改 `backend/api_govern/config/config.py` 文件中的配置：

```python
class Config:
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:password@localhost/api_govern'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.urandom(24)
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'yaml', 'yml'}
```

### 前端配置

修改 `frontend/src/main.js` 文件中的 API 基础 URL：

```javascript
app.config.globalProperties.$axios.defaults.baseURL = 'http://localhost:5000/api'
```

## 注意事项

1. 确保 MySQL 数据库已正确创建，并且用户权限正确。
2. 确保后端服务和前端服务都已启动，并且可以相互访问。
3. YAML 文件应遵循 OpenAPI 规范，以便正确解析接口信息。
4. 首次使用时，建议先导入代码目录的 YAML 文件，再导入 API 设计平台的文件，以便进行比较。

## 功能特性

- **轻量级**：采用 Flask 和 Vue 3 构建，部署简单，运行高效。
- **直观易用**：界面简洁明了，操作流程清晰。
- **功能完整**：支持文件导入、差异比对、统计分析和快速索引等核心功能。
- **可扩展性**：代码结构清晰，易于扩展和定制。

## 许可证

MIT
