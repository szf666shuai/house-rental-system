from datetime import datetime

from app import db


class LoginLog(db.Model):

    __tablename__ = 'login_logs'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer
    )

    username = db.Column(
        db.String(50)
    )

    ip_address = db.Column(
        db.String(50)
    )

    login_time = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    status = db.Column(
        db.String(20)
    )