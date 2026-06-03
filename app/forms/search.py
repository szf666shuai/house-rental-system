from flask_wtf import FlaskForm
from wtforms import SelectField, SubmitField, DecimalRangeField
from wtforms.validators import Optional


class SearchByAreaForm(FlaskForm):
    """按地区搜索表单"""
    area_id = SelectField('选择区域', coerce=int, validators=[Optional()])
    min_price = DecimalRangeField('最低价格', default=0, validators=[Optional()])
    max_price = DecimalRangeField('最高价格', default=10000, validators=[Optional()])
    submit = SubmitField('搜索')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 动态设置区域选项
        from app.models import Area
        self.area_id.choices = [(0, '所有区域')] + [
            (area.id, area.name) for area in Area.query.filter_by(level=1).all()
        ]


class SearchByTypeForm(FlaskForm):
    """按户型搜索表单"""
    house_type_id = SelectField('选择户型', coerce=int, validators=[Optional()])
    min_price = DecimalRangeField('最低价格', default=0, validators=[Optional()])
    max_price = DecimalRangeField('最高价格', default=10000, validators=[Optional()])
    submit = SubmitField('搜索')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 动态设置户型选项
        from app.models import HouseType
        self.house_type_id.choices = [(0, '所有户型')] + [
            (ht.id, ht.name) for ht in HouseType.query.all()
        ]
