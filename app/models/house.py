"""
房源模型
"""

from datetime import datetime, timezone
from app import db


class House(db.Model):
    """房源表"""
    __tablename__ = 'houses'
    
    id = db.Column(db.Integer, primary_key=True)
    landlord_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    title = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text)
    address = db.Column(db.String(256), nullable=False)
    district = db.Column(db.String(64), index=True)
    community = db.Column(db.String(128))
    floor = db.Column(db.String(32))
    
    house_type = db.Column(db.String(32), index=True)
    area = db.Column(db.Float)
    direction = db.Column(db.String(16))
    
    rent_price = db.Column(db.Float, nullable=False)
    deposit = db.Column(db.Float)
    payment_method = db.Column(db.String(32))
    
    decoration = db.Column(db.String(32))
    decoration_level = db.Column(db.Integer)
    
    status = db.Column(db.String(32), default='vacant', index=True)
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), index=True)
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    
    images = db.relationship('HouseImage', backref='house', lazy='dynamic', cascade='all, delete-orphan')
    videos = db.relationship('HouseVideo', backref='house', lazy='dynamic', cascade='all, delete-orphan')
    facilities = db.relationship('Facility', backref='house', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<House {self.title}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'address': self.address,
            'district': self.district,
            'community': self.community,
            'house_type': self.house_type,
            'area': self.area,
            'rent_price': self.rent_price,
            'deposit': self.deposit,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }


class HouseImage(db.Model):
    """房源图片表"""
    __tablename__ = 'house_images'
    
    id = db.Column(db.Integer, primary_key=True)
    house_id = db.Column(db.Integer, db.ForeignKey('houses.id'), nullable=False)
    image_url = db.Column(db.String(256), nullable=False)
    description = db.Column(db.String(256))
    is_cover = db.Column(db.Boolean, default=False)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    
    def __repr__(self):
        return f'<HouseImage {self.id}>'


class HouseVideo(db.Model):
    """房源视频表"""
    __tablename__ = 'house_videos'
    
    id = db.Column(db.Integer, primary_key=True)
    house_id = db.Column(db.Integer, db.ForeignKey('houses.id'), nullable=False)
    video_url = db.Column(db.String(256), nullable=False)
    description = db.Column(db.String(256))
    duration = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    
    def __repr__(self):
        return f'<HouseVideo {self.id}>'


class Facility(db.Model):
    """房源配套设施表"""
    __tablename__ = 'facilities'
    
    id = db.Column(db.Integer, primary_key=True)
    house_id = db.Column(db.Integer, db.ForeignKey('houses.id'), nullable=False)
    name = db.Column(db.String(64), nullable=False)
    category = db.Column(db.String(32))
    brand = db.Column(db.String(64))
    status = db.Column(db.String(32), default='good')
    
    def __repr__(self):
        return f'<Facility {self.name}>'
