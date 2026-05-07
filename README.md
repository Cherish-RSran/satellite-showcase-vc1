# 遥感卫星展示平台

一个专业的遥感卫星展示平台，采用暗黑色系设计风格，展示国内外各类卫星信息，包含交互式地图、卫星详情、参数对比等功能，并提供后台管理系统。

## 🌟 功能特点

- **卫星列表展示**：支持按国家、类型、分辨率、发射时间范围筛选和排序
- **卫星详情页**：展示卫星详细信息、轨道参数、影像画廊
- **卫星对比**：支持多颗卫星参数对比分析
- **新闻动态**：首页展示最新遥感行业新闻
- **科普文章**：分享遥感技术知识
- **后台管理**：完整的CRUD功能，包含卫星、新闻、文章和用户管理
- **星空主题UI**：深邃暗色设计，科技感十足

## 🛠️ 技术栈

### 前端
| 技术 | 版本 | 说明 |
|------|------|------|
| Vue | 3.x | 前端框架，使用 Composition API |
| TypeScript | 5.x | 类型安全的JavaScript |
| Vue Router | 4.x | 路由管理 |
| Axios | 1.x | HTTP客户端 |
| Vite | 5.x | 构建工具 |

### 后端
| 技术 | 版本 | 说明 |
|------|------|------|
| FastAPI | 0.100+ | Python Web框架 |
| SQLite | 3.x | 轻量级数据库 |
| SQLAlchemy | 2.x | ORM框架 |
| Pydantic | 2.x | 数据验证 |
| python-multipart | 0.0.6 | 文件上传支持 |

## 📁 项目结构

```
三维可视化卫星轨迹/
├── backend/                    # 后端服务
│   ├── app/                    # 应用核心代码
│   │   ├── api/                # API路由
│   │   │   ├── satellites.py   # 卫星相关接口
│   │   │   ├── news.py         # 新闻接口
│   │   │   ├── articles.py     # 科普文章接口
│   │   │   ├── admin.py        # 后台管理接口
│   │   │   └── upload.py       # 文件上传接口
│   │   ├── crud/               # CRUD操作
│   │   ├── models/             # 数据库模型
│   │   ├── schemas/            # 数据验证模型
│   │   ├── config.py           # 配置文件
│   │   ├── database.py         # 数据库连接
│   │   └── main.py             # 应用入口
│   ├── data/                   # 数据库文件目录
│   │   └── satellite.db        # SQLite数据库文件
│   ├── init_db.py              # 数据库初始化脚本
│   ├── init_data.py            # 初始数据填充脚本
│   ├── requirements.txt        # Python依赖
│   └── start.py                # 启动脚本
├── frontend/                   # 前端应用
│   ├── src/                    # 源代码
│   │   ├── views/              # 页面组件
│   │   │   ├── admin/          # 后台管理页面
│   │   │   ├── Home.vue        # 首页
│   │   │   ├── SatelliteList.vue   # 卫星列表
│   │   │   ├── SatelliteDetail.vue # 卫星详情
│   │   │   ├── SatelliteCompare.vue # 卫星对比
│   │   │   ├── News.vue        # 新闻页面
│   │   │   └── Science.vue     # 科普文章页面
│   │   ├── router/             # 路由配置
│   │   ├── utils/              # 工具函数
│   │   ├── App.vue             # 根组件
│   │   └── main.ts             # 入口文件
│   ├── index.html              # HTML模板
│   ├── package.json            # Node依赖
│   ├── vite.config.ts          # Vite配置
│   └── tsconfig.json           # TypeScript配置
├── start.sh                    # Linux/Mac启动脚本
└── README.md                   # 项目说明文档
```

## 🚀 快速开始

### 前置条件

确保你已安装以下软件：

- **Python**: 3.10+
- **Node.js**: 16+
- **npm**: 8+

### 后端启动

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 启动服务
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将运行在 `http://localhost:8000`

### 前端启动

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将运行在 `http://localhost:5173`

### 访问地址

| 页面 | 地址 | 说明 |
|------|------|------|
| 首页 | http://localhost:5173 | 平台主页 |
| 卫星列表 | http://localhost:5173/satellites | 卫星筛选列表 |
| 后台管理 | http://localhost:5173/admin/login | 管理员登录 |
| API文档 | http://localhost:8000/docs | Swagger UI |

## 🔐 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |

## 📡 API接口

### 公共接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/satellites | 获取卫星列表 |
| GET | /api/satellites/{id} | 获取卫星详情 |
| GET | /api/news | 获取新闻列表 |
| GET | /api/news/{id} | 获取新闻详情 |
| GET | /api/articles | 获取文章列表 |
| GET | /api/articles/{id} | 获取文章详情 |

### 管理接口（需认证）

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/admin/login | 管理员登录 |
| GET | /api/admin/satellites | 获取卫星列表 |
| POST | /api/admin/satellites | 创建卫星 |
| PUT | /api/admin/satellites/{id} | 更新卫星 |
| DELETE | /api/admin/satellites/{id} | 删除卫星 |
| GET | /api/admin/news | 获取新闻列表 |
| POST | /api/admin/news | 创建新闻 |
| PUT | /api/admin/news/{id} | 更新新闻 |
| DELETE | /api/admin/news/{id} | 删除新闻 |
| GET | /api/admin/articles | 获取文章列表 |
| POST | /api/admin/articles | 创建文章 |
| PUT | /api/admin/articles/{id} | 更新文章 |
| DELETE | /api/admin/articles/{id} | 删除文章 |
| GET | /api/admin/users | 获取用户列表 |
| POST | /api/admin/users | 创建用户 |
| PUT | /api/admin/users/{id} | 更新用户 |
| DELETE | /api/admin/users/{id} | 删除用户 |

## 🗂️ 数据库结构

### 卫星表 (satellites)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| name | VARCHAR | 卫星名称 |
| name_en | VARCHAR | 英文名称 |
| country | VARCHAR | 所属国家 |
| type | VARCHAR | 卫星类型 |
| launch_date | DATE | 发射日期 |
| operator | VARCHAR | 运营机构 |
| orbit_type | VARCHAR | 轨道类型 |
| orbit_height | INTEGER | 轨道高度(km) |
| resolution | FLOAT | 分辨率(m) |
| revisit_period | INTEGER | 重访周期(天) |
| swath_width | INTEGER | 幅宽(km) |
| description | TEXT | 详细描述 |
| cover_image | VARCHAR | 封面图片URL |

### 卫星影像表 (satellite_images)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| satellite_id | INTEGER | 所属卫星ID |
| image_url | VARCHAR | 影像URL |
| caption | VARCHAR | 图片说明 |

### 新闻表 (news)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| title | VARCHAR | 新闻标题 |
| content | TEXT | 新闻内容 |
| cover_image | VARCHAR | 封面图片URL |
| created_at | DATETIME | 创建时间 |

### 科普文章表 (articles)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| title | VARCHAR | 文章标题 |
| content | TEXT | 文章内容 |
| cover_image | VARCHAR | 封面图片URL |
| created_at | DATETIME | 创建时间 |

### 管理员表 (admins)
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| username | VARCHAR | 用户名 |
| password_hash | VARCHAR | 密码哈希 |
| email | VARCHAR | 邮箱地址 |
| created_at | DATETIME | 创建时间 |

## 📝 使用说明

### 卫星筛选

在卫星列表页面，可以按以下条件筛选：
- **国家**：中国、美国、欧洲、日本等
- **类型**：光学、雷达、气象、海洋等
- **分辨率范围**：设置最小和最大分辨率
- **发射时间范围**：设置起始和结束日期

### 后台管理

1. 访问 `/admin/login` 登录后台
2. 登录成功后进入仪表盘
3. 可管理卫星、新闻、科普文章和用户

### 批量操作

卫星管理支持批量操作：
- 多选卫星后可批量编辑（国家、类型、轨道类型等）
- 支持批量删除卫星

## 🔧 开发说明

### 添加新功能

1. **前端**：在 `src/views/` 下创建新组件，在 `src/router/index.ts` 中注册路由
2. **后端**：在 `app/api/` 下创建新路由，在 `app/crud/` 中实现CRUD操作

### 数据初始化

```bash
# 重新初始化数据库（会清空所有数据）
cd backend
python init_db.py
python init_data.py
```

## ⚠️ 注意事项

1. **数据库**：使用SQLite，数据文件位于 `backend/data/satellite.db`
2. **静态资源**：上传的图片存储在 `backend/static/uploads/`
3. **跨域配置**：已配置允许前端跨域访问
4. **生产环境**：建议使用PostgreSQL替换SQLite

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📧 联系方式

- 邮箱：rs.cherishran@gmail.com
- 博客：https://rsran.blog.csdn.net/
- GitHub：https://github.com/Cherish-RSran
