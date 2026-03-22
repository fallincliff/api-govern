# API 治理看板

一个用于比较和治理API接口的看板工具，支持从代码目录、API设计平台Dev分支和Master分支获取接口数据，进行差异比对和统计分析。

## 技术栈

- 后端：Python + Flask + MySQL
- 前端：Vue 3 + Vite + Element Plus + ECharts

## 功能特性

1. **数据导入**：从代码目录读取YAML文件，导入API设计平台的YAML文件
2. **总览统计**：展示接口总数、各来源接口数量、文件统计等
3. **差异比对**：比较不同来源之间的接口差异
4. **接口索引**：快速搜索和索引接口

## 快速开始

### 后端设置

1. 安装依赖
   ```bash
   cd api_govern/backend
   pip install -r requirements.txt
   ```

2. 配置数据库
   - 修改 `api_govern/config/config.py` 中的数据库连接信息

3. 初始化数据库
   ```bash
   python api_govern/app.py
   ```

4. 生成测试数据
   ```bash
   python api_govern/utils/generate_test_data.py
   ```

5. 启动后端服务
   ```bash
   python api_govern/app.py
   ```

### 前端设置

1. 安装依赖
   ```bash
   cd api_govern/frontend
   npm install
   ```

2. 启动前端服务
   ```bash
   npm run dev
   ```

## 项目结构

```
api_govern/
├── backend/
│   ├── api_govern/
│   │   ├── config/           # 配置文件
│   │   ├── models/           # 数据库模型
│   │   ├── utils/            # 工具函数
│   │   ├── app.py            # 主应用
│   │   └── uploads/          # 上传文件目录
│   └── requirements.txt      # 依赖文件
└── frontend/
    ├── public/               # 静态资源
    ├── src/
    │   ├── components/       # 组件
    │   ├── App.vue           # 主应用
    │   └── main.js           # 入口文件
    ├── index.html            # HTML模板
    ├── package.json          # 依赖配置
    └── vite.config.js        # Vite配置
```

## API 接口

- `GET /api/endpoints` - 获取所有接口
- `GET /api/sources` - 获取所有数据源
- `POST /api/upload` - 上传YAML文件
- `GET /api/compare` - 比较两个数据源的接口差异
- `GET /api/search` - 搜索接口

## 注意事项

- 确保MySQL数据库已创建并可访问
- 确保后端服务运行在 http://localhost:5000
- 确保前端服务运行在 http://localhost:5173 或其他可用端口
