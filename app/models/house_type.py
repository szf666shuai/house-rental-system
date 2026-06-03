from app import db


class HouseType(db.Model):
    """户型模型"""
    __tablename__ = 'house_types'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(32), nullable=False, unique=True, index=True)  # 如：2室1厅
    rooms = db.Column(db.Integer, nullable=False)  # 房间数
    halls = db.Column(db.Integer, nullable=False)  # 客厅数

    # 关系
    houses = db.relationship('House', backref='house_type', lazy='dynamic')

    def get_houses_count(self):
        """获取该户型的房源总数"""
        return self.houses.count()

    def __repr__(self):
        return f'<HouseType {self.name}>'
