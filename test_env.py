"""
测试环境变量加载
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 打印环境变量
print("FLASK_CONFIG:", os.environ.get('FLASK_CONFIG'))
print("DATABASE_URL:", os.environ.get('DATABASE_URL'))
print("SECRET_KEY:", os.environ.get('SECRET_KEY'))

# 测试数据库连接
import pymysql

try:
    # 从环境变量获取数据库配置
    db_url = os.environ.get('DATABASE_URL')
    if db_url:
        # 解析数据库 URL
        import urllib.parse
        parsed = urllib.parse.urlparse(db_url)
        user = parsed.username
        password = parsed.password
        host = parsed.hostname
        port = parsed.port or 3306
        database = parsed.path.lstrip('/')
        
        print(f"\n数据库配置:")
        print(f"User: {user}")
        print(f"Password: {'***' if password else 'None'}")
        print(f"Host: {host}")
        print(f"Port: {port}")
        print(f"Database: {database}")
        
        # 尝试连接
        print("\n尝试连接数据库...")
        conn = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            charset='utf8mb4'
        )
        print("数据库连接成功！")
        conn.close()
    else:
        print("未找到 DATABASE_URL 环境变量")
        
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()