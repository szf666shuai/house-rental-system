# 团队协作开发快速入门指南

## 📋 开发前准备

### 1. 安装必要工具

- **Python 3.8+**：[下载地址](https://www.python.org/downloads/)
- **Git**：[下载地址](https://git-scm.com/downloads)
- **代码编辑器**：推荐 VS Code / PyCharm
- **MySQL 8.0+**：[下载地址](https://dev.mysql.com/downloads/)

### 2. 配置 Git

```bash
# 配置个人信息（重要！）
git config --global user.name "你的姓名"
git config --global user.email "你的邮箱@example.com"

# 验证配置
git config --list
```

## 🚀 快速开始

### 第一步：克隆项目

```bash
# 选择合适的工作目录
cd D:\Workspaces

# 克隆项目
git clone <项目仓库地址> house-rental-system

# 进入项目目录
cd house-rental-system
```

### 第二步：创建虚拟环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows CMD
venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

### 第三步：安装依赖

```bash
# 安装 Python 包
pip install -r requirements.txt

# 验证安装
pip list
```

### 第四步：配置环境变量

```bash
# 复制环境变量示例文件
copy .env.example .env

# 编辑 .env 文件
# 修改数据库连接、密钥等配置
```

### 第五步：配置本地数据库

```sql
-- 使用 MySQL 客户端或工具连接数据库
-- 创建数据库
CREATE DATABASE house_rental CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 创建用户（可选，建议使用 root 或其他已有用户）
CREATE USER 'rental'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON house_rental.* TO 'rental'@'localhost';
FLUSH PRIVILEGES;
```

### 第六步：初始化数据库

```bash
# 运行初始化脚本
python init_db.py
```

### 第七步：运行项目

```bash
# 启动开发服务器
python run.py

# 访问 http://localhost:5000
```

## 🌿 开始开发功能

### 1. 切换到 develop 分支

```bash
# 查看所有分支
git branch -a

# 切换到 develop 分支
git checkout develop

# 拉取最新代码
git pull origin develop
```

### 2. 创建个人功能分支

```bash
# 格式：git checkout -b feature/功能名称 -姓名
git checkout -b feature/user-auth-zhangsan
```

### 3. 开发功能

```bash
# 在对应的目录下创建文件
# 例如：app/routes/auth.py

# 开发过程中频繁提交
git add .
git commit -m "feat: 实现用户注册功能"
```

### 4. 推送到远程仓库

```bash
# 首次推送需要设置上游分支
git push -u origin feature/user-auth-zhangsan

# 后续推送
git push
```

### 5. 创建 Pull Request

1. 访问项目仓库页面（GitHub/GitLab/Gitee）
2. 点击 "New Pull Request"
3. 选择你的功能分支 → develop 分支
4. 填写 PR 描述
5. 请求团队成员审查
6. 审查通过后合并

### 6. 删除已完成的功能分支

```bash
# 本地删除
git branch -d feature/user-auth-zhangsan

# 远程删除
git push origin --delete feature/user-auth-zhangsan
```

## 📁 项目目录说明

```
house-rental-system/
├── app/
│   ├── models/           # 数据库模型（创建表结构）
│   ├── routes/           # 路由视图（处理请求）
│   ├── forms/            # 表单类（表单验证）
│   ├── utils/            # 工具函数（辅助功能）
│   ├── static/           # 静态资源（CSS/JS/图片）
│   └── templates/        # HTML 模板
├── config.py             # 配置文件
├── run.py                # 启动文件
└── requirements.txt      # 依赖包列表
```

## 📝 开发规范

### 代码风格

- 遵循 PEP 8 规范
- 使用 4 个空格缩进
- 函数名使用小写 + 下划线
- 类名使用大驼峰
- 常量使用全大写

### 文件命名

- Python 文件：小写 + 下划线（如 `user_auth.py`）
- HTML 文件：小写 + 下划线（如 `user_profile.html`）
- CSS 文件：小写 + 下划线（如 `user-style.css`）
- JS 文件：小写 + 下划线（如 `user-form.js`）

### 提交信息

```bash
# 格式：类型：描述
git commit -m "feat: 添加用户登录功能"
git commit -m "fix: 修复房源搜索 bug"
git commit -m "docs: 更新 README 文档"
```

## 🔧 常用开发任务

### 创建新的路由

```python
# app/routes/your_module.py
from flask import Blueprint, render_template

your_bp = Blueprint('your', __name__)

@your_bp.route('/your-path')
def your_function():
    return render_template('your_template.html')
```

### 创建数据库模型

```python
# app/models/your_model.py
from app import db

class YourModel(db.Model):
    __tablename__ = 'your_table'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
```

### 创建表单类

```python
# app/forms/your_form.py
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired

class YourForm(FlaskForm):
    name = StringField('名称', validators=[DataRequired()])
    submit = SubmitField('提交')
```

### 创建 HTML 模板

```html
<!-- app/templates/your_template.html -->
{% extends "base.html" %}

{% block content %}
<div class="container">
    <h1>页面标题</h1>
    <!-- 页面内容 -->
</div>
{% endblock %}
```

## 🐛 调试技巧

### 使用 Flask 调试模式

```python
# run.py 中已经配置
app.run(debug=True)
```

### 使用 print 调试

```python
print(f"变量值：{variable}")
```

### 使用 Python debugger

```python
import pdb; pdb.set_trace()  # 设置断点
```

### 查看日志

```bash
# 日志文件位置
logs/app.log
```

## ✅ 提交前检查清单

- [ ] 代码是否格式化（PEP 8）
- [ ] 是否添加了必要的注释
- [ ] 功能是否测试通过
- [ ] 是否有敏感信息（密码、密钥）
- [ ] 提交信息是否清晰
- [ ] 是否更新了文档（如需要）

## 🆘 常见问题

### Q1: 虚拟环境激活失败？

**Windows PowerShell 执行策略问题：**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Q2: 依赖安装失败？

**升级 pip：**
```bash
python -m pip install --upgrade pip
```

**使用国内镜像：**
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q3: 数据库连接失败？

- 检查 MySQL 服务是否启动
- 检查 .env 中的数据库配置
- 检查数据库是否创建
- 检查用户名密码是否正确

### Q4: Git 推送失败？

**先拉取最新代码：**
```bash
git pull origin develop
```

**如果有冲突，解决冲突后：**
```bash
git add .
git commit -m "解决合并冲突"
git push
```

### Q5: 端口被占用？

**修改 run.py 中的端口：**
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

## 📞 获取帮助

1. **查看官方文档**
   - Flask: https://flask.palletsprojects.com/
   - SQLAlchemy: https://www.sqlalchemy.org/
   - Git: https://git-scm.com/book/zh/v2

2. **团队沟通**
   - 团队微信群/QQ 群
   - 项目 Issue 区

3. **技术社区**
   - Stack Overflow
   - GitHub Issues
   - 知乎、掘金

## 🎯 下一步

1. 阅读 `BRANCH_STRATEGY.md` 了解分支管理策略
2. 阅读 `README.md` 了解项目整体架构
3. 查看分配给自己的功能模块
4. 开始创建功能分支并开发！

---

**祝开发顺利！🚀**
