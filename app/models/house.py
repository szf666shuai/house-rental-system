from datetime import datetime
from app import db


class House(db.Model):
    """房源模型"""
    __tablename__ = 'houses'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    address = db.Column(db.String(256), nullable=False)
    area_id = db.Column(db.Integer, db.ForeignKey('areas.id'), nullable=False)
    house_type_id = db.Column(db.Integer, db.ForeignKey('house_types.id'), nullable=False)
    landlord_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # 房屋信息
    area_size = db.Column(db.Float, nullable=False)  # 建筑面积（平方米）
    floor = db.Column(db.Integer, nullable=True)  # 楼层
    total_floors = db.Column(db.Integer, nullable=True)  # 总楼层
    decoration = db.Column(db.String(32), nullable=True)  # 装修情况：毛坯、简装、精装
    orientation = db.Column(db.String(16), nullable=True)  # 朝向

    # 租金信息
    price = db.Column(db.Numeric(10, 2), nullable=False)  # 月租金
    deposit = db.Column(db.Numeric(10, 2), nullable=True)  # 押金

    # 房源状态
    status = db.Column(db.String(20), nullable=False, default='vacant')  # vacant:空置, rented:出租中, repairing:维修中

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系
    images = db.relationship('HouseImage', backref='house', lazy='dynamic', cascade='all, delete-orphan')

    def get_main_image(self):
        """获取主图"""
        main_image = self.images.filter_by(is_main=True).first()
        if main_image:
            return main_image.image_url
        # 如果没有主图，返回第一张图片
        first_image = self.images.first()
        if first_image:
            return first_image.image_url
        return None

    def get_all_images(self):
        """获取所有图片"""
        return self.images.all()

    def is_available(self):
        """是否可租"""
        return self.status == 'vacant'

    def __repr__(self):
        return f'<House {self.title}>'


class HouseImage(db.Model):
    """房源图片模型"""
    __tablename__ = 'house_images'

    id = db.Column(db.Integer, primary_key=True)
    house_id = db.Column(db.Integer, db.ForeignKey('houses.id'), nullable=False)
    image_url = db.Column(db.String(256), nullable=False)
    is_main = db.Column(db.Boolean, default=False)  # 是否是主图
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<HouseImage {self.id}>'
