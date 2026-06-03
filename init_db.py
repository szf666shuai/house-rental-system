#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""数据库初始化脚本"""

import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

from datetime import datetime
from app import create_app, db
from app.models import User, Area, HouseType, House, HouseImage

# 创建应用实例
app = create_app(os.environ.get('FLASK_CONFIG', 'default'))


def init_database(with_sample_data=False):
    """初始化数据库

    Args:
        with_sample_data: 是否插入示例数据，默认为 False
    """
    with app.app_context():
        # 删除所有表
        print('删除所有表...')
        db.drop_all()

        # 创建所有表
        print('创建所有表...')
        db.create_all()

        # 插入初始数据（可选）
        if with_sample_data:
            print('插入示例数据...')
            insert_initial_data()
        else:
            print('跳过示例数据插入')

        print('数据库初始化完成！')


def insert_initial_data():
    """插入初始数据"""

    # 创建区域数据
    print('创建区域数据...')
    areas = [
        # 一级区域（行政区）
        Area(name='朝阳区', level=1),
        Area(name='海淀区', level=1),
        Area(name='西城区', level=1),
        Area(name='东城区', level=1),
        Area(name='丰台区', level=1),
        Area(name='通州区', level=1),
    ]
    db.session.add_all(areas)
    db.session.flush()

    # 二级区域（商圈）
    business_areas = [
        # 朝阳区商圈
        Area(name='三里屯', parent_id=areas[0].id, level=2),
        Area(name='国贸', parent_id=areas[0].id, level=2),
        Area(name='望京', parent_id=areas[0].id, level=2),
        # 海淀区商圈
        Area(name='中关村', parent_id=areas[1].id, level=2),
        Area(name='五道口', parent_id=areas[1].id, level=2),
        Area(name='西二旗', parent_id=areas[1].id, level=2),
        # 西城区商圈
        Area(name='金融街', parent_id=areas[2].id, level=2),
        Area(name='西单', parent_id=areas[2].id, level=2),
    ]
    db.session.add_all(business_areas)
    db.session.flush()

    # 创建户型数据
    print('创建户型数据...')
    house_types = [
        HouseType(name='1室0厅', rooms=1, halls=0),
        HouseType(name='1室1厅', rooms=1, halls=1),
        HouseType(name='2室1厅', rooms=2, halls=1),
        HouseType(name='2室2厅', rooms=2, halls=2),
        HouseType(name='3室1厅', rooms=3, halls=1),
        HouseType(name='3室2厅', rooms=3, halls=2),
        HouseType(name='4室2厅', rooms=4, halls=2),
    ]
    db.session.add_all(house_types)
    db.session.flush()

    # 创建用户数据
    print('创建用户数据...')
    users = [
        User(username='zhangsan', email='zhangsan@example.com', phone='13800138001', role='landlord'),
        User(username='lisi', email='lisi@example.com', phone='13800138002', role='landlord'),
        User(username='wangwu', email='wangwu@example.com', phone='13800138003', role='tenant'),
        User(username='admin', email='admin@example.com', phone='13800138000', role='admin'),
    ]
    for user in users:
        user.set_password('123456')
    db.session.add_all(users)
    db.session.flush()

    # 创建房源数据
    print('创建房源数据...')
    houses = [
        House(
            title='三里屯精装一居室',
            description='位于三里屯核心地段，交通便利，周边配套设施齐全。精装修，拎包入住。',
            address='三里屯路甲1号院1号楼101',
            area_id=business_areas[0].id,
            house_type_id=house_types[1].id,
            landlord_id=users[0].id,
            area_size=45.0,
            floor=5,
            total_floors=18,
            decoration='精装',
            orientation='南',
            price=5000.00,
            deposit=5000.00,
            status='vacant'
        ),
        House(
            title='国贸CBD豪华两居室',
            description='国贸CBD核心区域，高端公寓，视野开阔，可以看到CBD夜景。',
            address='国贸大厦B座1502',
            area_id=business_areas[1].id,
            house_type_id=house_types[2].id,
            landlord_id=users[0].id,
            area_size=85.0,
            floor=15,
            total_floors=30,
            decoration='豪装',
            orientation='东南',
            price=12000.00,
            deposit=12000.00,
            status='vacant'
        ),
        House(
            title='望京SOHO现代两居室',
            description='望京SOHO，现代简约风格，交通便利，靠近地铁站。',
            address='望京SOHO T1-2001',
            area_id=business_areas[2].id,
            house_type_id=house_types[3].id,
            landlord_id=users[1].id,
            area_size=90.0,
            floor=20,
            total_floors=35,
            decoration='精装',
            orientation='南',
            price=9500.00,
            deposit=9500.00,
            status='vacant'
        ),
        House(
            title='中关村学区房三居室',
            description='中关村学区房，周边学校众多，适合有孩子的家庭。',
            address='中关村南大街甲1号院3号楼502',
            area_id=business_areas[3].id,
            house_type_id=house_types[4].id,
            landlord_id=users[1].id,
            area_size=110.0,
            floor=5,
            total_floors=6,
            decoration='简装',
            orientation='南北',
            price=8500.00,
            deposit=8500.00,
            status='vacant'
        ),
        House(
            title='五道口温馨一居室',
            description='五道口地铁站附近，交通便利，周边生活设施完善。',
            address='五道口华清嘉园12号楼301',
            area_id=business_areas[4].id,
            house_type_id=house_types[0].id,
            landlord_id=users[0].id,
            area_size=35.0,
            floor=3,
            total_floors=6,
            decoration='简装',
            orientation='东',
            price=4500.00,
            deposit=4500.00,
            status='vacant'
        ),
        House(
            title='西二旗互联网公司附近两居室',
            description='靠近西二旗互联网公司聚集区，适合程序员。',
            address='西二旗北路龙域中街1号院2号楼801',
            area_id=business_areas[5].id,
            house_type_id=house_types[2].id,
            landlord_id=users[1].id,
            area_size=75.0,
            floor=8,
            total_floors=25,
            decoration='精装',
            orientation='南',
            price=7000.00,
            deposit=7000.00,
            status='vacant'
        ),
        House(
            title='金融街高端公寓',
            description='金融街核心地段，高端商务公寓，适合金融从业者。',
            address='金融街甲15号院1号楼1201',
            area_id=business_areas[6].id,
            house_type_id=house_types[1].id,
            landlord_id=users[0].id,
            area_size=55.0,
            floor=12,
            total_floors=20,
            decoration='豪装',
            orientation='南',
            price=8000.00,
            deposit=8000.00,
            status='vacant'
        ),
        House(
            title='西单商圈两居室',
            description='西单商圈，购物方便，交通四通八达。',
            address='西单北大街甲1号院5号楼602',
            area_id=business_areas[7].id,
            house_type_id=house_types[2].id,
            landlord_id=users[1].id,
            area_size=80.0,
            floor=6,
            total_floors=8,
            decoration='精装',
            orientation='西南',
            price=9000.00,
            deposit=9000.00,
            status='vacant'
        ),
    ]
    db.session.add_all(houses)
    db.session.flush()

    # 创建房源图片（示例数据，实际使用时需要真实图片路径）
    print('创建房源图片数据...')
    images = []
    for i, house in enumerate(houses):
        # 为每个房源创建3张示例图片
        for j in range(3):
            image = HouseImage(
                house_id=house.id,
                image_url=f'/static/uploads/house_{house.id}_{j+1}.jpg',
                is_main=(j == 0)  # 第一张为主图
            )
            images.append(image)
    db.session.add_all(images)

    # 提交所有数据
    db.session.commit()
    print('初始数据插入完成！')


if __name__ == '__main__':
    import sys

    # 检查命令行参数
    # 使用 --with-data 参数插入示例数据
    with_data = '--with-data' in sys.argv

    if with_data:
        print('将创建表结构并插入示例数据...')
    else:
        print('将只创建表结构，不插入示例数据...')
        print('如需插入示例数据，请使用: python init_db.py --with-data')

    init_database(with_sample_data=with_data)
