from datetime import datetime
from uuid import uuid4

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app import db
from app.forms.rental_management import ContractForm, PaymentForm, ViewingAppointmentForm
from app.models.rental_management import RentalContract, RentPayment, ViewingAppointment

rental_bp = Blueprint('rental', __name__)


@rental_bp.route('/')
def dashboard():
    appointments = ViewingAppointment.query.order_by(
        ViewingAppointment.created_at.desc()
    ).limit(5).all()
    contracts = RentalContract.query.order_by(RentalContract.created_at.desc()).limit(5).all()
    payments = RentPayment.query.order_by(RentPayment.due_date.asc()).limit(8).all()
    total_income = db.session.query(db.func.coalesce(db.func.sum(RentPayment.amount), 0)).filter(
        RentPayment.status == 'paid'
    ).scalar()
    unpaid_count = RentPayment.query.filter(RentPayment.status != 'paid').count()

    return render_template(
        'rental_management/dashboard.html',
        appointments=appointments,
        contracts=contracts,
        payments=payments,
        total_income=total_income,
        unpaid_count=unpaid_count
    )


@rental_bp.route('/appointments', methods=['GET', 'POST'])
def appointments():
    form = ViewingAppointmentForm()
    if form.validate_on_submit():
        appointment = ViewingAppointment(
            tenant_name=form.tenant_name.data,
            tenant_phone=form.tenant_phone.data,
            landlord_name=form.landlord_name.data,
            house_title=form.house_title.data,
            appointment_time=form.appointment_time.data,
            message=form.message.data
        )
        db.session.add(appointment)
        db.session.commit()
        flash('看房预约已提交，等待房东确认。', 'success')
        return redirect(url_for('rental.appointments'))

    items = ViewingAppointment.query.order_by(ViewingAppointment.appointment_time.desc()).all()
    return render_template('rental_management/appointments.html', form=form, appointments=items)


@rental_bp.post('/appointments/<int:appointment_id>/status')
def update_appointment_status(appointment_id):
    appointment = ViewingAppointment.query.get_or_404(appointment_id)
    status = request.form.get('status')
    if status not in {'confirmed', 'rejected', 'completed'}:
        flash('无效的预约状态。', 'danger')
        return redirect(url_for('rental.appointments'))

    appointment.status = status
    db.session.commit()
    flash('预约状态已更新。', 'success')
    return redirect(url_for('rental.appointments'))


@rental_bp.route('/contracts', methods=['GET', 'POST'])
def contracts():
    form = ContractForm()
    if form.validate_on_submit():
        if form.end_date.data <= form.start_date.data:
            flash('租期结束日期必须晚于开始日期。', 'danger')
        else:
            contract = RentalContract(
                contract_no=_generate_contract_no(),
                tenant_name=form.tenant_name.data,
                landlord_name=form.landlord_name.data,
                house_title=form.house_title.data,
                house_address=form.house_address.data,
                start_date=form.start_date.data,
                end_date=form.end_date.data,
                monthly_rent=form.monthly_rent.data,
                deposit=form.deposit.data,
                payment_day=form.payment_day.data,
                terms=form.terms.data
            )
            db.session.add(contract)
            db.session.commit()
            flash('电子租赁合同已创建。', 'success')
            return redirect(url_for('rental.contract_detail', contract_id=contract.id))

    items = RentalContract.query.order_by(RentalContract.created_at.desc()).all()
    return render_template('rental_management/contracts.html', form=form, contracts=items)


@rental_bp.route('/contracts/<int:contract_id>')
def contract_detail(contract_id):
    contract = RentalContract.query.get_or_404(contract_id)
    return render_template('rental_management/contract_detail.html', contract=contract)


@rental_bp.post('/contracts/<int:contract_id>/sign')
def sign_contract(contract_id):
    contract = RentalContract.query.get_or_404(contract_id)
    signer = request.form.get('signer')

    if signer == 'tenant':
        contract.tenant_signed = True
    elif signer == 'landlord':
        contract.landlord_signed = True
    else:
        flash('签约身份无效。', 'danger')
        return redirect(url_for('rental.contract_detail', contract_id=contract.id))

    if contract.tenant_signed and contract.landlord_signed:
        contract.status = 'active'
        contract.signed_at = datetime.utcnow()

    db.session.commit()
    flash('签约状态已更新。', 'success')
    return redirect(url_for('rental.contract_detail', contract_id=contract.id))


@rental_bp.route('/payments', methods=['GET', 'POST'])
def payments():
    form = PaymentForm()
    contracts = RentalContract.query.order_by(RentalContract.created_at.desc()).all()
    form.contract_id.choices = [(0, '不关联合同')] + [
        (contract.id, f'{contract.contract_no} - {contract.house_title}')
        for contract in contracts
    ]

    if form.validate_on_submit():
        payment = RentPayment(
            contract_id=form.contract_id.data or None,
            tenant_name=form.tenant_name.data,
            landlord_name=form.landlord_name.data,
            house_title=form.house_title.data,
            billing_month=form.billing_month.data,
            amount=form.amount.data,
            due_date=form.due_date.data,
            payment_method=form.payment_method.data
        )
        db.session.add(payment)
        db.session.commit()
        flash('租金账单已保存。', 'success')
        return redirect(url_for('rental.payments'))

    items = RentPayment.query.order_by(RentPayment.due_date.desc()).all()
    return render_template('rental_management/payments.html', form=form, payments=items)


@rental_bp.post('/payments/<int:payment_id>/pay')
def mark_payment_paid(payment_id):
    payment = RentPayment.query.get_or_404(payment_id)
    payment.status = 'paid'
    payment.paid_at = datetime.utcnow()
    db.session.commit()
    flash('租金已标记为支付完成。', 'success')
    return redirect(url_for('rental.payments'))


@rental_bp.post('/payments/<int:payment_id>/remind')
def remind_payment(payment_id):
    payment = RentPayment.query.get_or_404(payment_id)
    payment.reminder_sent = True
    if payment.due_date < datetime.utcnow().date() and payment.status != 'paid':
        payment.status = 'overdue'

    db.session.commit()
    flash(f'已为 {payment.tenant_name} 标记发送租金提醒。', 'success')
    return redirect(url_for('rental.payments'))


def _generate_contract_no():
    return f'HT{datetime.utcnow():%Y%m%d}{uuid4().hex[:8].upper()}'
