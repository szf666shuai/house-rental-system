# 智能房屋租赁系统

基于 Flask 框架开发的智能房屋租赁系统

## 系统简介

随着经济的快速发展和人们生活水平的不断提高，房屋租赁市场需求越来越多样化个性化。传统的租赁方式涉及大量纸质文件、频繁的实地看房和繁琐的手续办理，不仅增加了租客和房东的时间成本，还可能导致信息不对称和合同纠纷的发生。因此，高效智能化的房屋租赁系统具有非常重要的意义。

## 技术栈

- **后端框架**: Flask 3.0
- **数据库**: MySQL 8.0
- **ORM**: SQLAlchemy 2.0
- **前端**: HTML5, CSS3, JavaScript
- **模板引擎**: Jinja2
- **表单处理**: Flask-WTF
- **用户认证**: Flask-Login
- **数据库迁移**: Flask-Migrate

## 系统用户

### 1. 房东
- 发布房源信息，管理房源状态
- 与租客沟通，处理租赁事务

### 2. 租客
- 查询房源信息，预约看房
- 签订租赁合同，支付租金
- 提交维修申请等

### 3. 系统管理员
- 管理系统用户
- 维护系统数据
- 监控系统运行

## 项目结构

```
house-rental-system/
├── app/                          # 应用主目录
│   ├── __init__.py              # 应用初始化
│   ├── models/                  # 数据库模型
│   ├── routes/                  # 路由视图
│   ├── forms/                   # WTForms 表单
│   ├── utils/                   # 工具函数
│   ├── decorators/              # 装饰器
│   ├── static/                  # 静态资源
│   │   ├── css/                 # 样式文件
│   │   ├── js/                  # JavaScript 文件
│   │   ├── images/              # 图片资源
│   │   └── uploads/             # 上传文件
│   └── templates/               # HTML 模板
│       ├── base.html            # 基础模板
│       ├── errors/              # 错误页面
│       ├── auth/                # 认证相关
│       ├── landlord/            # 房东相关
│       ├── tenant/              # 租客相关
│       └── admin/               # 管理员相关
├── instance/                     # 实例特定文件
├── logs/                         # 日志文件
├── .env.example                  # 环境变量示例
├── .gitignore                    # Git 忽略文件
├── config.py                     # 配置文件
├── init_db.py                    # 数据库初始化
├── requirements.txt              # Python 依赖
├── run.py                        # 主程序入口
└── README.md                     # 项目说明
```

## 功能模块

### 1. 房源管理
- 房东发布、编辑、删除房源信息
- 支持上传房屋照片和视频
- 房源状态管理（空置、出租中、维修中）

### 2. 用户管理
- 用户注册与登录
- 多因素身份验证
- 用户信息管理
- 用户权限管理

### 3. 智能搜索
- 按地区搜索房源
- 按户型搜索房源
- 智能推荐系统

### 4. 消息管理
- 在线留言功能
- 智能代理自动回复
- 新闻公告管理

### 5. 租赁管理
- 在线预约看房
- 电子合同签约
- 租金支付与管理

### 6. 维修与投诉
- 维修申请提交
- 投诉处理管理

### 7. 报表统计
- 房源出租率统计
- 租金收入统计
- 用户活跃度分析

### 8. 系统监控
- 系统日志管理
- 运行状态监控

## 安装步骤

### 1. 环境要求
- Python 3.8+
- MySQL 8.0+
- pip 或 conda

### 2. 克隆项目
```bash
git clone <repository-url>
cd house-rental-system
```

### 3. 创建虚拟环境
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 4. 安装依赖
```bash
pip install -r requirements.txt
```

### 5. 配置环境变量
```bash
# 复制环境变量示例文件
copy .env.example .env
# 编辑.env 文件，配置数据库连接等信息
```

### 6. 创建数据库
```sql
CREATE DATABASE house_rental CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 7. 初始化数据库
```bash
python init_db.py
```

### 8. 运行项目
```bash
python run.py
```

访问 http://localhost:5000 查看系统

## 配置说明

### 主要配置项（config.py）

- `SECRET_KEY`: 密钥配置
- `SQLALCHEMY_DATABASE_URI`: 数据库连接 URI
- `UPLOAD_FOLDER`: 文件上传目录
- `MAX_CONTENT_LENGTH`: 最大上传文件大小
- `MAIL_SERVER`: 邮件服务器配置
- `SESSION_COOKIE_SECURE`: Session 安全配置

### 环境变量（.env）

```env
FLASK_CONFIG=development
SECRET_KEY=your-secret-key
DATABASE_URL=mysql+pymysql://user:password@localhost/house_rental
MAIL_SERVER=smtp.qq.com
MAIL_USERNAME=your-email@qq.com
MAIL_PASSWORD=your-password
```

## 性能需求

- **响应时间**: ≤ 2 秒
- **并发处理**: 支持 1000+ 并发用户
- **数据安全**: SSL/TLS 加密传输
- **身份验证**: 双因素认证
- **系统安全**: 定期安全评估和漏洞扫描

## 开发计划

- [x] 项目基础结构搭建
- [x] 配置文件创建
- [x] 数据库模型设计
- [ ] 用户认证模块实现
- [ ] 房源管理功能实现
- [ ] 智能搜索功能实现
- [ ] 消息管理功能实现
- [ ] 租赁管理功能实现
- [ ] 维修投诉功能实现
- [ ] 报表统计功能实现
- [ ] 系统监控功能实现
- [ ] 前端页面开发
- [ ] 系统测试与优化

## 安全性

1. **数据加密**: 使用 bcrypt 对用户密码进行加密存储
2. **CSRF 保护**: 启用 Flask-WTF 的 CSRF 保护
3. **SQL 注入防护**: 使用 SQLAlchemy ORM 防止 SQL 注入
4. **XSS 防护**: Jinja2 模板自动转义
5. **会话管理**: 安全的会话配置和管理

## 浏览器兼容性

- PC 端：Chrome, Firefox, Edge, Safari
- 移动端：iOS Safari, Chrome Mobile
- 其他：360 浏览器，Firefox 浏览器

## 可维护性

- 代码遵循 PEP 8 规范
- 模块化设计，易于扩展
- 完善的日志记录
- 详细的代码注释

## 联系方式

如有问题或建议，请联系开发团队。

## 许可证

Copyright © 2026 智能房屋租赁系统
