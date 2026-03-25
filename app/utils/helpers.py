"""
工具函数模块
"""

import os
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import current_app


def allowed_file(filename):
    """检查文件扩展名是否允许"""
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp4', 'avi', 'mov'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def upload_file(file, folder='uploads'):
    """上传文件并返回文件路径"""
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        name, ext = os.path.splitext(filename)
        filename = f"{name}_{timestamp}{ext}"
        
        upload_path = os.path.join(current_app.root_path, 'static', folder)
        if not os.path.exists(upload_path):
            os.makedirs(upload_path)
        
        file.save(os.path.join(upload_path, filename))
        return f"/static/{folder}/{filename}"
    return None


def upload_image(file):
    """上传图片"""
    return upload_file(file, 'uploads/images')


def upload_video(file):
    """上传视频"""
    return upload_file(file, 'uploads/videos')


def delete_file(file_path):
    """删除文件"""
    try:
        full_path = os.path.join(current_app.root_path, file_path.lstrip('/'))
        if os.path.exists(full_path):
            os.remove(full_path)
            return True
    except Exception as e:
        current_app.logger.error(f"删除文件失败: {e}")
    return False


def format_price(price):
    """格式化价格显示"""
    if price is None:
        return '面议'
    return f'¥{price:.0f}/月'


def format_area(area):
    """格式化面积显示"""
    if area is None:
        return '未知'
    return f'{area:.0f}㎡'


def get_house_status_text(status):
    """获取房源状态文本"""
    status_map = {
        'vacant': '空置',
        'rented': '出租中',
        'maintenance': '维修中'
    }
    return status_map.get(status, '未知')
