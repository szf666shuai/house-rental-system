from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(50), unique=True, nullable=False)

    real_name = db.Column(db.String(50))

    phone = db.Column(db.String(20))

    email = db.Column(db.String(100))

    password_hash = db.Column(db.String(255), nullable=False)

    avatar = db.Column(db.String(255))

    role = db.Column(
        db.Enum('tenant', 'landlord', 'admin'),
        default='tenant'
    )

    status = db.Column(db.Integer, default=1)

    # ⚠️ 改这里：必须和数据库一致
    create_time = db.Column(db.DateTime)
    update_time = db.Column(db.DateTime)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)