from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify, session
from app import db
from app.models.message import Message, News
from app.forms.message import MessageForm, NewsForm
from app.models.user import User
from app.models.house import House

message_bp = Blueprint('message', __name__, url_prefix='/message')


@message_bp.route('/inbox')
def inbox():
    """收件箱 - 查看收到的消息"""
    if 'user_id' not in session:
        flash('请先登录', 'warning')
        return redirect(url_for('static_files.index'))

    current_user = User.query.get(session['user_id'])
    if not current_user:
        flash('用户不存在', 'error')
        return redirect(url_for('static_files.index'))

    page = request.args.get('page', 1, type=int)
    per_page = 20

    messages = Message.query.filter_by(
        receiver_id=current_user.id
    ).order_by(Message.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return render_template('message/inbox.html', messages=messages, current_user=current_user)


@message_bp.route('/sent')
def sent():
    """发件箱 - 查看发送的消息"""
    if 'user_id' not in session:
        flash('请先登录', 'warning')
        return redirect(url_for('static_files.index'))

    current_user = User.query.get(session['user_id'])
    if not current_user:
        flash('用户不存在', 'error')
        return redirect(url_for('static_files.index'))

    page = request.args.get('page', 1, type=int)
    per_page = 20

    messages = Message.query.filter_by(
        sender_id=current_user.id
    ).order_by(Message.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return render_template('message/sent.html', messages=messages, current_user=current_user)


@message_bp.route('/send/<int:receiver_id>', methods=['GET', 'POST'])
def send_message(receiver_id):
    """发送消息给指定用户"""
    if 'user_id' not in session:
        flash('请先登录', 'warning')
        return redirect(url_for('static_files.index'))

    current_user = User.query.get(session['user_id'])
    if not current_user:
        flash('用户不存在', 'error')
        return redirect(url_for('static_files.index'))

    receiver = User.query.get_or_404(receiver_id)

    if receiver.id == current_user.id:
        flash('不能给自己发送消息', 'warning')
        return redirect(url_for('message.inbox'))

    form = MessageForm()
    house_id = request.args.get('house_id', type=int)

    if form.validate_on_submit():
        message = Message(
            sender_id=current_user.id,
            receiver_id=receiver_id,
            house_id=house_id,
            content=form.content.data
        )
        db.session.add(message)
        db.session.commit()

        flash('消息发送成功', 'success')
        return redirect(url_for('message.sent'))

    return render_template('message/send.html', form=form, receiver=receiver, current_user=current_user)


@message_bp.route('/read/<int:message_id>')
def mark_as_read(message_id):
    """标记消息为已读"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': '请先登录'}), 401

    current_user = User.query.get(session['user_id'])
    message = Message.query.get_or_404(message_id)

    if message.receiver_id != current_user.id:
        flash('无权操作此消息', 'error')
        return redirect(url_for('message.inbox'))

    message.is_read = True
    db.session.commit()

    return jsonify({'success': True})


@message_bp.route('/delete/<int:message_id>', methods=['POST'])
def delete_message(message_id):
    """删除消息"""
    if 'user_id' not in session:
        flash('请先登录', 'warning')
        return redirect(url_for('message.inbox'))

    current_user = User.query.get(session['user_id'])
    message = Message.query.get_or_404(message_id)

    if message.sender_id != current_user.id and message.receiver_id != current_user.id:
        flash('无权删除此消息', 'error')
        return redirect(url_for('message.inbox'))

    db.session.delete(message)
    db.session.commit()

    flash('消息已删除', 'success')
    return redirect(url_for('message.inbox'))


@message_bp.route('/auto-reply/<int:house_id>', methods=['POST'])
def auto_reply(house_id):
    """智能代理自动回复（基于常见问题）"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': '请先登录'}), 401

    current_user = User.query.get(session['user_id'])
    house = House.query.get_or_404(house_id)

    if house.landlord_id != current_user.id:
        return jsonify({'success': False, 'message': '无权操作'}), 403

    data = request.get_json()
    question = data.get('question', '').lower()

    auto_responses = {
        '价格': f'该房源租金为 {house.price} 元/月，押金为 {house.deposit} 元。',
        '面积': f'该房源建筑面积为 {house.area_size} 平方米。',
        '户型': f'该房源户型为 {house.house_type.name if house.house_type else "未知"}。',
        '装修': f'该房源装修情况为：{house.decoration}。',
        '朝向': f'该房源朝向为：{house.orientation}。',
        '楼层': f'该房源位于第 {house.floor} 层，共 {house.total_floors} 层。',
        '地址': f'该房源地址为：{house.address}。',
        '看房': '您可以预约看房时间，我会尽快确认。',
    }

    reply_content = None
    for keyword, response in auto_responses.items():
        if keyword in question:
            reply_content = response
            break

    if not reply_content:
        reply_content = '感谢您的咨询，我会尽快回复您的消息。'

    last_message = Message.query.filter_by(
        house_id=house_id,
        receiver_id=current_user.id
    ).order_by(Message.created_at.desc()).first()

    if last_message:
        auto_message = Message(
            sender_id=current_user.id,
            receiver_id=last_message.sender_id,
            house_id=house_id,
            content=reply_content,
            is_auto_reply=True
        )
        db.session.add(auto_message)
        db.session.commit()

        return jsonify({
            'success': True,
            'reply': reply_content,
            'is_auto': True
        })

    return jsonify({'success': False, 'message': '没有找到相关消息'}), 404


@message_bp.route('/news')
def news_list():
    """新闻列表页"""
    page = request.args.get('page', 1, type=int)
    per_page = 10
    category = request.args.get('category', '', type=str)

    query = News.query.filter_by(is_published=True)

    if category:
        query = query.filter_by(category=category)

    news_items = query.order_by(News.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    current_user = None
    if 'user_id' in session:
        current_user = User.query.get(session['user_id'])

    return render_template('message/news_list.html', news_list=news_items, current_user=current_user)


@message_bp.route('/news/create', methods=['GET', 'POST'])
def create_news():
    """创建新闻/公告（仅房东和管理员）"""
    if 'user_id' not in session:
        flash('请先登录', 'warning')
        return redirect(url_for('message.news_list'))

    current_user = User.query.get(session['user_id'])
    if not current_user or current_user.role not in ['landlord', 'admin']:
        flash('无权发布新闻', 'error')
        return redirect(url_for('message.news_list'))

    form = NewsForm()

    if form.validate_on_submit():
        news = News(
            title=form.title.data,
            content=form.content.data,
            publisher_id=current_user.id,
            category=form.category.data
        )
        db.session.add(news)
        db.session.commit()

        flash('新闻发布成功', 'success')
        return redirect(url_for('message.news_list'))

    return render_template('message/news_form.html', form=form, title='发布新闻', current_user=current_user)


@message_bp.route('/news/<int:news_id>/edit', methods=['GET', 'POST'])
def edit_news(news_id):
    """编辑新闻"""
    if 'user_id' not in session:
        flash('请先登录', 'warning')
        return redirect(url_for('message.news_list'))

    current_user = User.query.get(session['user_id'])
    news = News.query.get_or_404(news_id)

    if news.publisher_id != current_user.id and current_user.role != 'admin':
        flash('无权编辑此新闻', 'error')
        return redirect(url_for('message.news_list'))

    form = NewsForm(obj=news)

    if form.validate_on_submit():
        news.title = form.title.data
        news.content = form.content.data
        news.category = form.category.data
        db.session.commit()

        flash('新闻更新成功', 'success')
        return redirect(url_for('message.news_list'))

    return render_template('message/news_form.html', form=form, news=news, title='编辑新闻', current_user=current_user)


@message_bp.route('/news/<int:news_id>/delete', methods=['POST'])
def delete_news(news_id):
    """删除新闻"""
    if 'user_id' not in session:
        flash('请先登录', 'warning')
        return redirect(url_for('message.news_list'))

    current_user = User.query.get(session['user_id'])
    news = News.query.get_or_404(news_id)

    if news.publisher_id != current_user.id and current_user.role != 'admin':
        flash('无权删除此新闻', 'error')
        return redirect(url_for('message.news_list'))

    db.session.delete(news)
    db.session.commit()

    flash('新闻已删除', 'success')
    return redirect(url_for('message.news_list'))


@message_bp.route('/news/<int:news_id>')
def news_detail(news_id):
    """新闻详情"""
    news = News.query.get_or_404(news_id)

    current_user = None
    if 'user_id' in session:
        current_user = User.query.get(session['user_id'])

    return render_template('message/news_detail.html', news=news, current_user=current_user)