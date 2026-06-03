from app import db


class Area(db.Model):
    """区域模型"""
    __tablename__ = 'areas'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False, unique=True, index=True)
    parent_id = db.Column(db.Integer, db.ForeignKey('areas.id'), nullable=True)
    level = db.Column(db.Integer, nullable=False, default=1)  # 1:区域, 2:商圈, 3:小区

    # 关系
    children = db.relationship('Area', backref=db.backref('parent', remote_side=[id]), lazy='dynamic')
    houses = db.relationship('House', backref='area', lazy='dynamic')

    def get_houses_count(self):
        """获取该区域下的房源总数"""
        return self.houses.count()

    def get_all_children_ids(self):
        """获取所有子区域的ID列表"""
        ids = [self.id]
        for child in self.children:
            ids.extend(child.get_all_children_ids())
        return ids

    def __repr__(self):
        return f'<Area {self.name}>'
