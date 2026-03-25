"""
数据库初始化脚本
用于创建数据库表和初始数据
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# 加载环境变量
load_dotenv()

# 获取数据库 URL
db_url = os.environ.get('DATABASE_URL')
print(f"Using database URL: {db_url}")

# 测试数据库连接
try:
    engine = create_engine(db_url)
    print("Engine created successfully!")
    
    # 测试连接
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print(f"Connection successful! Result: {result.scalar()}")
    
    print("Database connection test passed!")
    
except Exception as e:
    print(f"Database connection error: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# 现在使用 Flask-SQLAlchemy 初始化
from app import create_app, db

app = create_app()

with app.app_context():
    try:
        # 打印实际使用的数据库 URL
        print(f"Flask SQLAlchemy database URL: {app.config['SQLALCHEMY_DATABASE_URI']}")
        
        # 创建所有表
        print("Creating tables...")
        db.create_all()
        print("数据库表创建成功！")
        
    except Exception as e:
        print(f"Error creating tables: {e}")
        import traceback
        traceback.print_exc()
