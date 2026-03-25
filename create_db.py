import pymysql

# 连接到 MySQL 服务器
try:
    # 连接到 MySQL 服务器（不指定数据库）
    conn = pymysql.connect(
        host='localhost',
        port=3306,
        user='root',
        password='8888',
        charset='utf8mb4'
    )
    
    # 创建游标
    cursor = conn.cursor()
    
    # 检查数据库是否存在
    cursor.execute("SHOW DATABASES LIKE 'house_rental'")
    result = cursor.fetchone()
    
    if not result:
        # 创建数据库
        cursor.execute("CREATE DATABASE house_rental CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print("数据库 house_rental 创建成功！")
    else:
        print("数据库 house_rental 已存在。")
    
    # 关闭连接
    cursor.close()
    conn.close()
    
    print("操作完成！")
    
except Exception as e:
    print(f"错误: {e}")
    import traceback
    traceback.print_exc()