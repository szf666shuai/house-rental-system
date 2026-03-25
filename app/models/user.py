"""
用户模型
"""

from datetime import datetime, timezone
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager


class Role(db.Model):
    """角色表"""
    __tablename__ = 'roles'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True, nullable=False)
    description = db.Column(db.String(256))
    permissions = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    
    users = db.relationship('User', backref='role', lazy='dynamic')
    
    def __repr__(self):
        return f'<Role {self.name}>'
    
    @staticmethod
    def insert_roles():
        """插入默认角色"""
        roles = [
            {'name': 'admin', 'description': '系统管理员', 'permissions': '["all"]'},
            {'name': 'landlord', 'description': '房东', 'permissions': '["manage_own_houses", "view_tenants", "manage_contracts"]'},
            {'name': 'tenant', 'description': '租客', 'permissions': '["view_houses", "book_viewing", "sign_contract", "submit_maintenance"]'}
        ]
        
        for role_data in roles:
            role = Role.query.filter_by(name=role_data['name']).first()
            if not role:
                role = Role(**role_data)
                db.session.add(role)
        
        db.session.commit()


class User(UserMixin, db.Model):
    """用户表"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(20), unique=True)
    password_hash = db.Column(db.String(256), nullable=False)
    
    real_name = db.Column(db.String(64))
    avatar = db.Column(db.String(256))
    gender = db.Column(db.String(10))
    id_card = db.Column(db.String(18))
    address = db.Column(db.String(256))
    
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    
    is_active = db.Column(db.Boolean, default=True)
    is_verified = db.Column(db.Boolean, default=False)
    last_login = db.Column(db.DateTime)
    login_count = db.Column(db.Integer, default=0)
    
    two_factor_enabled = db.Column(db.Boolean, default=False)
    two_factor_secret = db.Column(db.String(64))
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    
    houses = db.relationship('House', backref='landlord', lazy='dynamic', foreign_keys='House.landlord_id')
    
    def __repr__(self):
        return f'<User {self.username}>'
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password, method='pbkdf2:sha256')
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def update_last_login(self):
        self.last_login = datetime.now(timezone.utc)
        self.login_count += 1
        db.session.commit()
    
    def can(self, permission):
        if self.role is None:
            return False
        if self.role.name == 'admin':
            return True
        permissions = self.role.permissions or '[]'
        import json
        return permission in json.loads(permissions)
    
    def is_admin(self):
        return self.role and self.role.name == 'admin'
    
    def is_landlord(self):
        return self.role and self.role.name == 'landlord'
    
    def is_tenant(self):
        return self.role and self.role.name == 'tenant'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
