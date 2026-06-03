from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    DateTimeLocalField,
    DecimalField,
    IntegerField,
    SelectField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import DataRequired, Length, NumberRange, Optional


class ViewingAppointmentForm(FlaskForm):
    tenant_name = StringField('租客姓名', validators=[DataRequired(), Length(max=64)])
    tenant_phone = StringField('联系电话', validators=[DataRequired(), Length(max=20)])
    landlord_name = StringField('房东姓名', validators=[DataRequired(), Length(max=64)])
    house_title = StringField('房源名称', validators=[DataRequired(), Length(max=128)])
    appointment_time = DateTimeLocalField(
        '预约时间',
        format='%Y-%m-%dT%H:%M',
        validators=[DataRequired()]
    )
    message = TextAreaField('看房备注', validators=[Optional(), Length(max=500)])
    submit = SubmitField('提交预约')


class ContractForm(FlaskForm):
    tenant_name = StringField('租客姓名', validators=[DataRequired(), Length(max=64)])
    landlord_name = StringField('房东姓名', validators=[DataRequired(), Length(max=64)])
    house_title = StringField('房源名称', validators=[DataRequired(), Length(max=128)])
    house_address = StringField('房源地址', validators=[DataRequired(), Length(max=255)])
    start_date = DateField('租期开始', validators=[DataRequired()])
    end_date = DateField('租期结束', validators=[DataRequired()])
    monthly_rent = DecimalField(
        '月租金',
        places=2,
        validators=[DataRequired(), NumberRange(min=0)]
    )
    deposit = DecimalField(
        '押金',
        places=2,
        validators=[DataRequired(), NumberRange(min=0)]
    )
    payment_day = IntegerField(
        '每月付款日',
        validators=[DataRequired(), NumberRange(min=1, max=31)]
    )
    terms = TextAreaField('合同条款', validators=[DataRequired(), Length(max=5000)])
    submit = SubmitField('保存合同')


class PaymentForm(FlaskForm):
    contract_id = SelectField('关联合同', coerce=int, validators=[Optional()])
    tenant_name = StringField('租客姓名', validators=[DataRequired(), Length(max=64)])
    landlord_name = StringField('房东姓名', validators=[DataRequired(), Length(max=64)])
    house_title = StringField('房源名称', validators=[DataRequired(), Length(max=128)])
    billing_month = StringField('账单月份', validators=[DataRequired(), Length(min=7, max=7)])
    amount = DecimalField(
        '应收金额',
        places=2,
        validators=[DataRequired(), NumberRange(min=0)]
    )
    due_date = DateField('应付日期', validators=[DataRequired()])
    payment_method = SelectField(
        '支付方式',
        choices=[
            ('online', '在线支付'),
            ('bank_transfer', '银行转账'),
            ('cash', '现金'),
        ],
        validators=[Optional()]
    )
    submit = SubmitField('保存账单')
