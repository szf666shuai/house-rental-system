"""
房源管理表单
"""

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FloatField, SelectField, IntegerField, FileField, BooleanField
from wtforms.validators import DataRequired, Length, NumberRange, Optional


class HouseForm(FlaskForm):
    """房源表单"""
    title = StringField('房源标题', validators=[DataRequired(), Length(min=2, max=128)])
    description = TextAreaField('房源描述', validators=[Optional()])
    address = StringField('房屋地址', validators=[DataRequired(), Length(max=256)])
    district = StringField('区域', validators=[DataRequired(), Length(max=64)])
    community = StringField('小区名称', validators=[Optional(), Length(max=128)])
    floor = StringField('楼层', validators=[Optional(), Length(max=32)])
    house_type = SelectField('户型', choices=[
        ('1室0厅', '1室0厅'),
        ('1室1厅', '1室1厅'),
        ('2室1厅', '2室1厅'),
        ('2室2厅', '2室2厅'),
        ('3室1厅', '3室1厅'),
        ('3室2厅', '3室2厅'),
        ('4室及以上', '4室及以上')
    ], validators=[DataRequired()])
    area = FloatField('面积（平方米）', validators=[DataRequired(), NumberRange(min=1, max=1000)])
    direction = SelectField('朝向', choices=[
        ('东', '东'),
        ('南', '南'),
        ('西', '西'),
        ('北', '北'),
        ('东南', '东南'),
        ('西南', '西南'),
        ('东北', '东北'),
        ('西北', '西北')
    ], validators=[Optional()])
    rent_price = FloatField('租金（元/月）', validators=[DataRequired(), NumberRange(min=1)])
    deposit = FloatField('押金（元）', validators=[Optional(), NumberRange(min=0)])
    payment_method = SelectField('付款方式', choices=[
        ('押一付一', '押一付一'),
        ('押一付三', '押一付三'),
        ('押二付三', '押二付三'),
        ('半年付', '半年付'),
        ('年付', '年付')
    ], validators=[Optional()])
    decoration = SelectField('装修情况', choices=[
        ('毛坯', '毛坯'),
        ('简单装修', '简单装修'),
        ('精装修', '精装修'),
        ('豪华装修', '豪华装修')
    ], validators=[Optional()])
    decoration_level = IntegerField('装修等级（1-5）', validators=[Optional(), NumberRange(min=1, max=5)])
    status = SelectField('房源状态', choices=[
        ('vacant', '空置'),
        ('rented', '出租中'),
        ('maintenance', '维修中')
    ], validators=[DataRequired()])


class HouseImageForm(FlaskForm):
    """房源图片表单"""
    image = FileField('上传图片', validators=[DataRequired()])
    description = StringField('图片描述', validators=[Optional(), Length(max=256)])
    is_cover = BooleanField('设为封面')


class HouseVideoForm(FlaskForm):
    """房源视频表单"""
    video = FileField('上传视频', validators=[DataRequired()])
    description = StringField('视频描述', validators=[Optional(), Length(max=256)])


class FacilityForm(FlaskForm):
    """配套设施表单"""
    name = StringField('设施名称', validators=[DataRequired(), Length(max=64)])
    category = SelectField('设施类别', choices=[
        ('家电', '家电'),
        ('家具', '家具'),
        ('其他', '其他')
    ], validators=[DataRequired()])
    brand = StringField('品牌', validators=[Optional(), Length(max=64)])
    status = SelectField('设施状态', choices=[
        ('good', '良好'),
        ('damaged', '损坏'),
        ('missing', '缺失')
    ], validators=[DataRequired()])


class SearchForm(FlaskForm):
    """搜索表单"""
    keyword = StringField('关键词', validators=[Optional()])
    district = StringField('区域', validators=[Optional()])
    house_type = SelectField('户型', choices=[
        ('', '全部'),
        ('1室0厅', '1室0厅'),
        ('1室1厅', '1室1厅'),
        ('2室1厅', '2室1厅'),
        ('2室2厅', '2室2厅'),
        ('3室1厅', '3室1厅'),
        ('3室2厅', '3室2厅'),
        ('4室及以上', '4室及以上')
    ], validators=[Optional()])
    min_price = FloatField('最低租金', validators=[Optional(), NumberRange(min=0)])
    max_price = FloatField('最高租金', validators=[Optional(), NumberRange(min=0)])
    status = SelectField('房源状态', choices=[
        ('', '全部'),
        ('vacant', '空置'),
        ('rented', '出租中'),
        ('maintenance', '维修中')
    ], validators=[Optional()])
