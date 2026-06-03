from datetime import datetime

from app import db


class ViewingAppointment(db.Model):
    """预约看房记录"""

    __tablename__ = 'viewing_appointments'

    id = db.Column(db.Integer, primary_key=True)
    tenant_name = db.Column(db.String(64), nullable=False)
    tenant_phone = db.Column(db.String(20), nullable=False)
    landlord_name = db.Column(db.String(64), nullable=False)
    house_title = db.Column(db.String(128), nullable=False)
    appointment_time = db.Column(db.DateTime, nullable=False)
    message = db.Column(db.Text)
    status = db.Column(db.String(20), nullable=False, default='pending')
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    @property
    def status_label(self):
        labels = {
            'pending': '待确认',
            'confirmed': '已确认',
            'rejected': '已拒绝',
            'completed': '已看房',
        }
        return labels.get(self.status, self.status)


class RentalContract(db.Model):
    """电子租赁合同"""

    __tablename__ = 'rental_contracts'

    id = db.Column(db.Integer, primary_key=True)
    contract_no = db.Column(db.String(32), nullable=False, unique=True)
    tenant_name = db.Column(db.String(64), nullable=False)
    landlord_name = db.Column(db.String(64), nullable=False)
    house_title = db.Column(db.String(128), nullable=False)
    house_address = db.Column(db.String(255), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    monthly_rent = db.Column(db.Numeric(10, 2), nullable=False)
    deposit = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    payment_day = db.Column(db.Integer, nullable=False, default=1)
    terms = db.Column(db.Text, nullable=False)
    tenant_signed = db.Column(db.Boolean, nullable=False, default=False)
    landlord_signed = db.Column(db.Boolean, nullable=False, default=False)
    status = db.Column(db.String(20), nullable=False, default='draft')
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    signed_at = db.Column(db.DateTime)

    @property
    def status_label(self):
        labels = {
            'draft': '待签约',
            'active': '已生效',
            'terminated': '已终止',
        }
        return labels.get(self.status, self.status)


class RentPayment(db.Model):
    """租金账单与支付记录"""

    __tablename__ = 'rent_payments'

    id = db.Column(db.Integer, primary_key=True)
    contract_id = db.Column(db.Integer, db.ForeignKey('rental_contracts.id'))
    tenant_name = db.Column(db.String(64), nullable=False)
    landlord_name = db.Column(db.String(64), nullable=False)
    house_title = db.Column(db.String(128), nullable=False)
    billing_month = db.Column(db.String(7), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    paid_at = db.Column(db.DateTime)
    payment_method = db.Column(db.String(32))
    reminder_sent = db.Column(db.Boolean, nullable=False, default=False)
    status = db.Column(db.String(20), nullable=False, default='unpaid')
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    contract = db.relationship('RentalContract', backref='payments')

    @property
    def status_label(self):
        labels = {
            'unpaid': '未支付',
            'paid': '已支付',
            'overdue': '已逾期',
        }
        return labels.get(self.status, self.status)
