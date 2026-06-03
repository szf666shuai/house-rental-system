from flask import Blueprint, send_from_directory, current_app, render_template
import os

static_bp = Blueprint('static_files', __name__)


@static_bp.route('/')
def index():
    """首页"""
    return render_template('index.html')


@static_bp.route('/uploads/<filename>')
def uploaded_file(filename):
    """提供上传文件的访问"""
    upload_folder = current_app.config['UPLOAD_FOLDER']
    return send_from_directory(upload_folder, filename)
