from flask import Blueprint, render_template, request, jsonify, abort
from app.models import House, Area, HouseType
from app.forms import SearchByAreaForm, SearchByTypeForm
from app import db

search_bp = Blueprint('search', __name__)


@search_bp.route('/')
def index():
    """首页"""
    # 获取热门区域（按房源数量排序）
    hot_areas = Area.query.filter_by(level=1).all()
    hot_areas = sorted(hot_areas, key=lambda x: x.get_houses_count(), reverse=True)[:6]

    # 获取热门户型
    hot_types = HouseType.query.all()
    hot_types = sorted(hot_types, key=lambda x: x.get_houses_count(), reverse=True)[:4]

    # 获取最新房源
    latest_houses = House.query.filter_by(status='vacant').order_by(
        House.created_at.desc()
    ).limit(6).all()

    return render_template('index.html',
                         hot_areas=hot_areas,
                         hot_types=hot_types,
                         latest_houses=latest_houses)


@search_bp.route('/search/by-area', methods=['GET', 'POST'])
def search_by_area():
    """按地区搜索"""
    form = SearchByAreaForm()
    houses = []
    area = None

    if form.validate_on_submit():
        area_id = form.area_id.data
        min_price = float(form.min_price.data) if form.min_price.data else 0
        max_price = float(form.max_price.data) if form.max_price.data else 999999

        if area_id and area_id > 0:
            area = Area.query.get(area_id)
            if area:
                # 获取该区域及其子区域的所有ID
                area_ids = area.get_all_children_ids()
                houses = House.query.filter(
                    House.area_id.in_(area_ids),
                    House.status == 'vacant',
                    House.price >= min_price,
                    House.price <= max_price
                ).order_by(House.created_at.desc()).all()
        else:
            # 搜索所有区域
            houses = House.query.filter(
                House.status == 'vacant',
                House.price >= min_price,
                House.price <= max_price
            ).order_by(House.created_at.desc()).all()

    elif request.method == 'GET':
        # 从URL参数获取搜索条件
        area_id = request.args.get('area_id', type=int)
        if area_id:
            area = Area.query.get(area_id)
            if area:
                area_ids = area.get_all_children_ids()
                houses = House.query.filter(
                    House.area_id.in_(area_ids),
                    House.status == 'vacant'
                ).order_by(House.created_at.desc()).all()
                form.area_id.data = area_id

    return render_template('search_by_area.html',
                         form=form,
                         houses=houses,
                         area=area)


@search_bp.route('/search/by-type', methods=['GET', 'POST'])
def search_by_type():
    """按户型搜索"""
    form = SearchByTypeForm()
    houses = []
    house_type = None

    if form.validate_on_submit():
        type_id = form.house_type_id.data
        min_price = float(form.min_price.data) if form.min_price.data else 0
        max_price = float(form.max_price.data) if form.max_price.data else 999999

        if type_id and type_id > 0:
            house_type = HouseType.query.get(type_id)
            if house_type:
                houses = House.query.filter(
                    House.house_type_id == type_id,
                    House.status == 'vacant',
                    House.price >= min_price,
                    House.price <= max_price
                ).order_by(House.created_at.desc()).all()
        else:
            # 搜索所有户型
            houses = House.query.filter(
                House.status == 'vacant',
                House.price >= min_price,
                House.price <= max_price
            ).order_by(House.created_at.desc()).all()

    elif request.method == 'GET':
        # 从URL参数获取搜索条件
        type_id = request.args.get('type_id', type=int)
        if type_id:
            house_type = HouseType.query.get(type_id)
            if house_type:
                houses = House.query.filter(
                    House.house_type_id == type_id,
                    House.status == 'vacant'
                ).order_by(House.created_at.desc()).all()
                form.house_type_id.data = type_id

    return render_template('search_by_type.html',
                         form=form,
                         houses=houses,
                         house_type=house_type)


@search_bp.route('/house/<int:house_id>')
def house_detail(house_id):
    """房源详情"""
    house = House.query.get_or_404(house_id)
    images = house.get_all_images()

    # 获取推荐房源（同区域、同户型的其他房源）
    recommended_houses = House.query.filter(
        House.id != house_id,
        House.area_id == house.area_id,
        House.status == 'vacant'
    ).limit(4).all()

    # 如果推荐房源不足，补充同户型的房源
    if len(recommended_houses) < 4:
        type_houses = House.query.filter(
            House.id != house_id,
            House.house_type_id == house.house_type_id,
            House.status == 'vacant',
            House.id.notin_([h.id for h in recommended_houses])
        ).limit(4 - len(recommended_houses)).all()
        recommended_houses.extend(type_houses)

    return render_template('house_detail.html',
                         house=house,
                         images=images,
                         recommended_houses=recommended_houses)


@search_bp.route('/api/areas')
def get_areas():
    """获取区域列表API"""
    level = request.args.get('level', 1, type=int)
    parent_id = request.args.get('parent_id', type=int)

    if parent_id:
        areas = Area.query.filter_by(parent_id=parent_id, level=level).all()
    else:
        areas = Area.query.filter_by(level=level).all()

    return jsonify([{
        'id': area.id,
        'name': area.name,
        'count': area.get_houses_count()
    } for area in areas])


@search_bp.route('/api/house-types')
def get_house_types():
    """获取户型列表API"""
    types = HouseType.query.all()
    return jsonify([{
        'id': ht.id,
        'name': ht.name,
        'count': ht.get_houses_count()
    } for ht in types])
