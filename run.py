import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

from app import create_app

app = create_app(os.environ.get('FLASK_CONFIG', 'default'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
