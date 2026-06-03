# house-rental-system
基于flask框架的房屋租赁系统

## 租赁管理模块

当前已实现租赁管理基础功能：

- 在线预约看房：租客提交预约，房东可确认、拒绝或标记已看房。
- 在线签约：创建电子租赁合同，支持租客和房东分别签署，双方签署后合同生效。
- 租金支付与管理：登记租金账单，标记租金已支付，记录租金提醒状态，统计已收租金和未支付账单。

## 快速运行

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python init_db.py
python run.py
```

启动后访问：

```text
http://localhost:5000/rentals/
```

## 数据库配置

默认读取环境变量 `DATABASE_URL`，未配置时使用：

```text
mysql+pymysql://root:root@localhost:3306/house_rental?charset=utf8mb4
```
