"""
房源管理路由
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, current_app
from flask_login import login_required, current_user
from app import db
from app.models.house import House, HouseImage, HouseVideo, Facility
from app.forms.house import HouseForm, HouseImageForm, HouseVideoForm, FacilityForm, SearchForm
from app.utils.helpers import upload_image, upload_video, delete_file, format_price, format_area, get_house_status_text
from app.decorators import landlord_required

house_bp = Blueprint('house', __name__)


@house_bp.route('/')
def index():
    """房源列表首页"""
    form = SearchForm()
    page = request.args.get('page', 1, type=int)
    
    query = House.query
    
    if form.keyword.data:
        query = query.filter(House.title.contains(form.keyword.data) | House.description.contains(form.keyword.data))
    if form.district.data:
        query = query.filter(House.district == form.district.data)
    if form.house_type.data:
        query = query.filter(House.house_type == form.house_type.data)
    if form.min_price.data:
        query = query.filter(House.rent_price >= form.min_price.data)
    if form.max_price.data:
        query = query.filter(House.rent_price <= form.max_price.data)
    if form.status.data:
        query = query.filter(House.status == form.status.data)
    
    houses = query.order_by(House.created_at.desc()).paginate(
        page=page, per_page=current_app.config['HOUSES_PER_PAGE'], error_out=False
    )
    
    return render_template('house/index.html', houses=houses, form=form)


@house_bp.route('/<int:id>')
def detail(id):
    """房源详情"""
    house = House.query.get_or_404(id)
    return render_template('house/detail.html', house=house)


@house_bp.route('/create', methods=['GET', 'POST'])
@login_required
@landlord_required
def create():
    """发布房源"""
    form = HouseForm()
    
    if form.validate_on_submit():
        house = House(
            landlord_id=current_user.id,
            title=form.title.data,
            description=form.description.data,
            address=form.address.data,
            district=form.district.data,
            community=form.community.data,
            floor=form.floor.data,
            house_type=form.house_type.data,
            area=form.area.data,
            direction=form.direction.data,
            rent_price=form.rent_price.data,
            deposit=form.deposit.data,
            payment_method=form.payment_method.data,
            decoration=form.decoration.data,
            decoration_level=form.decoration_level.data,
            status=form.status.data
        )
        db.session.add(house)
        db.session.commit()
        
        flash('房源发布成功！', 'success')
        return redirect(url_for('house.detail', id=house.id))
    
    return render_template('house/create.html', form=form)


@house_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@landlord_required
def edit(id):
    """编辑房源"""
    house = House.query.get_or_404(id)
    
    if house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限编辑该房源', 'danger')
        return redirect(url_for('house.detail', id=id))
    
    form = HouseForm(obj=house)
    
    if form.validate_on_submit():
        house.title = form.title.data
        house.description = form.description.data
        house.address = form.address.data
        house.district = form.district.data
        house.community = form.community.data
        house.floor = form.floor.data
        house.house_type = form.house_type.data
        house.area = form.area.data
        house.direction = form.direction.data
        house.rent_price = form.rent_price.data
        house.deposit = form.deposit.data
        house.payment_method = form.payment_method.data
        house.decoration = form.decoration.data
        house.decoration_level = form.decoration_level.data
        house.status = form.status.data
        
        db.session.commit()
        flash('房源更新成功！', 'success')
        return redirect(url_for('house.detail', id=id))
    
    return render_template('house/edit.html', form=form, house=house)


@house_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
@landlord_required
def delete(id):
    """删除房源"""
    house = House.query.get_or_404(id)
    
    if house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限删除该房源', 'danger')
        return redirect(url_for('house.detail', id=id))
    
    db.session.delete(house)
    db.session.commit()
    
    flash('房源删除成功！', 'success')
    return redirect(url_for('house.index'))


@house_bp.route('/<int:id>/images', methods=['GET', 'POST'])
@login_required
@landlord_required
def upload_image(id):
    """上传房源图片"""
    house = House.query.get_or_404(id)
    
    if house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限上传该房源的图片', 'danger')
        return redirect(url_for('house.detail', id=id))
    
    form = HouseImageForm()
    
    if form.validate_on_submit():
        image_url = upload_image(form.image.data)
        if image_url:
            if form.is_cover.data:
                HouseImage.query.filter_by(house_id=id).update({'is_cover': False})
            
            image = HouseImage(
                house_id=id,
                image_url=image_url,
                description=form.description.data,
                is_cover=form.is_cover.data
            )
            db.session.add(image)
            db.session.commit()
            
            flash('图片上传成功！', 'success')
        else:
            flash('图片上传失败，请检查文件格式', 'danger')
    
    return redirect(url_for('house.detail', id=id))


@house_bp.route('/images/<int:image_id>/delete', methods=['POST'])
@login_required
def delete_image(image_id):
    """删除房源图片"""
    image = HouseImage.query.get_or_404(image_id)
    house_id = image.house_id
    
    if image.house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限删除该图片', 'danger')
        return redirect(url_for('house.detail', id=house_id))
    
    delete_file(image.image_url)
    db.session.delete(image)
    db.session.commit()
    
    flash('图片删除成功！', 'success')
    return redirect(url_for('house.detail', id=house_id))


@house_bp.route('/<int:id>/videos', methods=['GET', 'POST'])
@login_required
@landlord_required
def upload_video(id):
    """上传房源视频"""
    house = House.query.get_or_404(id)
    
    if house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限上传该房源的视频', 'danger')
        return redirect(url_for('house.detail', id=id))
    
    form = HouseVideoForm()
    
    if form.validate_on_submit():
        video_url = upload_video(form.video.data)
        if video_url:
            video = HouseVideo(
                house_id=id,
                video_url=video_url,
                description=form.description.data
            )
            db.session.add(video)
            db.session.commit()
            
            flash('视频上传成功！', 'success')
        else:
            flash('视频上传失败，请检查文件格式', 'danger')
    
    return redirect(url_for('house.detail', id=id))


@house_bp.route('/videos/<int:video_id>/delete', methods=['POST'])
@login_required
def delete_video(video_id):
    """删除房源视频"""
    video = HouseVideo.query.get_or_404(video_id)
    house_id = video.house_id
    
    if video.house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限删除该视频', 'danger')
        return redirect(url_for('house.detail', id=house_id))
    
    delete_file(video.video_url)
    db.session.delete(video)
    db.session.commit()
    
    flash('视频删除成功！', 'success')
    return redirect(url_for('house.detail', id=house_id))


@house_bp.route('/<int:id>/facilities', methods=['POST'])
@login_required
@landlord_required
def add_facility(id):
    """添加配套设施"""
    house = House.query.get_or_404(id)
    
    if house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限添加该房源的设施', 'danger')
        return redirect(url_for('house.detail', id=id))
    
    form = FacilityForm()
    
    if form.validate_on_submit():
        facility = Facility(
            house_id=id,
            name=form.name.data,
            category=form.category.data,
            brand=form.brand.data,
            status=form.status.data
        )
        db.session.add(facility)
        db.session.commit()
        
        flash('设施添加成功！', 'success')
    
    return redirect(url_for('house.detail', id=id))


@house_bp.route('/facilities/<int:facility_id>/delete', methods=['POST'])
@login_required
def delete_facility(facility_id):
    """删除配套设施"""
    facility = Facility.query.get_or_404(facility_id)
    house_id = facility.house_id
    
    if facility.house.landlord_id != current_user.id and not current_user.is_admin():
        flash('您没有权限删除该设施', 'danger')
        return redirect(url_for('house.detail', id=house_id))
    
    db.session.delete(facility)
    db.session.commit()
    
    flash('设施删除成功！', 'success')
    return redirect(url_for('house.detail', id=house_id))


@house_bp.route('/my')
@login_required
def my_houses():
    """我的房源"""
    page = request.args.get('page', 1, type=int)
    houses = House.query.filter_by(landlord_id=current_user.id).order_by(
        House.created_at.desc()
    ).paginate(page=page, per_page=current_app.config['HOUSES_PER_PAGE'], error_out=False)
    
    return render_template('house/my_houses.html', houses=houses)
