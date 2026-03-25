"""
智能房屋租赁系统 - 主程序入口
"""

from app import create_app, db
from app.models import *
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

app = create_app(os.environ.get('FLASK_CONFIG', 'default'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
