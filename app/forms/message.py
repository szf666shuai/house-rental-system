from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired, Length


class MessageForm(FlaskForm):
    """留言表单"""
    content = TextAreaField(
        '留言内容',
        validators=[
            DataRequired(message='留言内容不能为空'),
            Length(min=1, max=2000, message='留言长度应在1-2000字符之间')
        ]
    )
    submit = SubmitField('发送')


class NewsForm(FlaskForm):
    """新闻/公告表单"""
    title = StringField(
        '标题',
        validators=[
            DataRequired(message='标题不能为空'),
            Length(min=1, max=200, message='标题长度应在1-200字符之间')
        ]
    )
    content = TextAreaField(
        '内容',
        validators=[
            DataRequired(message='内容不能为空'),
            Length(min=1, max=10000, message='内容长度应在1-10000字符之间')
        ]
    )
    category = SelectField(
        '分类',
        choices=[('rental', '租赁信息'), ('maintenance', '维修通知')],
        validators=[DataRequired(message='请选择分类')]
    )
    submit = SubmitField('发布')