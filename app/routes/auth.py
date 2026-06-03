from flask import Blueprint
from flask import request
from flask import jsonify
from flask import session
from flask import render_template

from app import db
from app.models.user import User
from app.models.rental_history import RentalHistory

auth_bp = Blueprint(
    'auth',
    __name__
)

@auth_bp.route('/login_page')
def login_page():
    return render_template(
        'login.html'
    )


@auth_bp.route('/register_page')
def register_page():
    return render_template(
        'register.html'
    )


@auth_bp.route('/user_center')
def user_center():

    uid = session.get(
        'user_id'
    )

    if not uid:
        return render_template(
            'login.html'
        )

    user = User.query.get(uid)

    return render_template(
        'user_center.html',
        user=user
    )


@auth_bp.route('/profile')
def profile():

    uid = session.get(
        'user_id'
    )

    if not uid:
        return render_template(
            'login.html'
        )

    user = User.query.get(uid)

    return render_template(
        'profile.html',
        user=user
    )


@auth_bp.route('/rental_history')
def rental_history():

    uid = session.get(
        'user_id'
    )

    if not uid:
        return render_template(
            'login.html'
        )

    records = RentalHistory.query.filter_by(
        user_id=uid
    ).all()

    return render_template(
        'rental_history.html',
        records=records
    )

@auth_bp.route(
    '/register',
    methods=['POST']
)
def register():

    data = request.json

    if User.query.filter_by(
        username=data['username']
    ).first():

        return jsonify({
            'msg': '用户已存在'
        }), 400

    user = User(
        username=data['username'],
        role=data.get(
            'role',
            'tenant'
        ),
        phone=data.get(
            'phone'
        ),
        email=data.get(
            'email'
        )
    )

    user.set_password(
        data['password']
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        'msg': '注册成功'
    })

@auth_bp.route(
    '/login',
    methods=['POST']
)
def login():

    data = request.json

    user = User.query.filter_by(
        username=data['username']
    ).first()

    if not user:
        return jsonify({
            'msg': '账号不存在'
        }), 401

    if not user.check_password(
        data['password']
    ):
        return jsonify({
            'msg': '密码错误'
        }), 401

    session['user_id'] = user.id
    session['role'] = user.role

    return jsonify({
        'msg': '登录成功',
        'redirect':
        '/auth/user_center'
    })

@auth_bp.route(
    '/update_profile',
    methods=['POST']
)
def update_profile():

    uid = session.get(
        'user_id'
    )

    if not uid:
        return jsonify({
            'msg': '未登录'
        }), 401

    user = User.query.get(uid)

    data = request.json

    user.phone = data['phone']
    user.email = data['email']

    db.session.commit()

    return jsonify({
        'msg': '修改成功'
    })

@auth_bp.route('/me')
def me():

    uid = session.get(
        'user_id'
    )

    if not uid:
        return jsonify({
            'msg': '未登录'
        }), 401

    user = User.query.get(uid)

    return jsonify({
        'username': user.username,
        'role': user.role,
        'phone': user.phone,
        'email': user.email
    })

@auth_bp.route('/logout')
def logout():

    session.clear()

    return jsonify({
        'msg': '退出成功'
    })