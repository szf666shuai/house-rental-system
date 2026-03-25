"""
测试 SQLAlchemy 数据库连接
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# 加载环境变量
load_dotenv()

# 获取数据库 URL
db_url = os.environ.get('DATABASE_URL')
print(f"Database URL: {db_url}")

# 创建引擎
try:
    engine = create_engine(db_url)
    print("Engine created successfully!")
    
    # 测试连接
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print(f"Connection successful! Result: {result.scalar()}")
    
    print("SQLAlchemy connection test passed!")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()