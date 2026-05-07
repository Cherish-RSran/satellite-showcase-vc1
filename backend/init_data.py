import os

os.makedirs("data", exist_ok=True)

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import Satellite, SatelliteImage, News, Article, Admin
from app.schemas.satellite import SatelliteCreate
from app.schemas.news import NewsCreate
from app.schemas.article import ArticleCreate
from app.crud.admin import admin_crud
from app.schemas.admin import AdminCreate
from datetime import date, datetime

Base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    if db.query(Satellite).count() > 0:
        print("数据库已有数据，跳过初始化")
    else:
        print("开始初始化数据...")

        admin = admin_crud.get_admin(db, "admin")
        if not admin:
            admin_create = AdminCreate(username="admin", password="admin123")
            admin_crud.create_admin(db, admin_create)
            print("默认管理员创建成功")

        satellites_data = [
            # ========== 中国卫星（近10年发射）==========
            {
                "name": "高分二号",
                "name_en": "GF-2",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2014, 8, 19),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 631,
                "resolution": 0.8,
                "revisit_period": 4,
                "swath_width": 45,
                "description": "高分二号是我国自主研制的首颗空间分辨率优于1米的民用光学遥感卫星，搭载有两台高分辨率1米全色、4米多光谱相机，具有亚米级空间分辨率、高定位精度和快速姿态机动能力等特点。",
                "cover_image": "https://aka.doubaocdn.com/s/BGzm1wN3yZ"
            },
            {
                "name": "高分三号",
                "name_en": "GF-3",
                "country": "中国",
                "type": "雷达",
                "launch_date": date(2016, 8, 10),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 755,
                "resolution": 1,
                "revisit_period": 12,
                "swath_width": 650,
                "description": "高分三号是我国首颗分辨率达到1米的C频段多极化合成孔径雷达(SAR)卫星，具备12种成像模式，显著提升了我国对地遥感观测能力。",
                "cover_image": "https://aka.doubaocdn.com/s/rxjv1wN3yZ"
            },
            {
                "name": "高分四号",
                "name_en": "GF-4",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2015, 12, 29),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "地球静止轨道",
                "orbit_height": 35786,
                "resolution": 50,
                "revisit_period": 0.02,
                "swath_width": 17000,
                "description": "高分四号是我国首颗地球同步轨道高分辨率对地观测卫星，搭载了一台可见光50米/中波红外400米分辨率的凝视相机，可实现分钟级区域重访能力。",
                "cover_image": "https://aka.doubaocdn.com/s/Uhgr1wN3yZ"
            },
            {
                "name": "高分五号",
                "name_en": "GF-5",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2018, 5, 9),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 705,
                "resolution": 30,
                "revisit_period": 2,
                "swath_width": 60,
                "description": "高分五号是世界上第一颗同时对陆地和大气进行综合观测的卫星，搭载6个载荷，可见短波红外高光谱相机可获取330个光谱颜色通道，专精于大气污染、温室气体、水体环境监测。",
                "cover_image": "https://aka.doubaocdn.com/s/EbfK1wN3yZ"
            },
            {
                "name": "高分六号",
                "name_en": "GF-6",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2018, 6, 2),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 499,
                "resolution": 2,
                "revisit_period": 2,
                "swath_width": 90,
                "description": "高分六号是一颗低轨光学遥感卫星，也是我国首颗精准农业观测的高分卫星，具有高分辨率和宽覆盖相结合特点，强化农业估产、林业资源动态监测。",
                "cover_image": "https://aka.doubaocdn.com/s/lZth1wN3yZ"
            },
            {
                "name": "高分七号",
                "name_en": "GF-7",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2019, 11, 3),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 506,
                "resolution": 0.65,
                "revisit_period": 4,
                "swath_width": 20,
                "description": "高分七号是我国首颗民用亚米级光学传输型立体测绘卫星，突破了亚米级立体测绘相机技术，能够获取高空间分辨率光学立体观测数据和高精度激光测高数据。",
                "cover_image": "https://aka.doubaocdn.com/s/Bafh1wN3yY"
            },
            {
                "name": "高分十号",
                "name_en": "GF-10",
                "country": "中国",
                "type": "雷达",
                "launch_date": date(2019, 10, 5),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 730,
                "resolution": 1,
                "revisit_period": 5,
                "swath_width": 120,
                "description": "高分十号卫星主要用于国土普查、城市规划、土地确权、路网设计、农作物估产和防灾减灾等领域，可为“一带一路”建设等提供信息保障。",
                "cover_image": "https://aka.doubaocdn.com/s/tNkJ1wN3yZ"
            },
            {
                "name": "高分十二号",
                "name_en": "GF-12",
                "country": "中国",
                "type": "雷达",
                "launch_date": date(2019, 11, 28),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 645,
                "resolution": 1,
                "revisit_period": 3,
                "swath_width": 100,
                "description": "高分十二号卫星是一颗合成孔径雷达卫星，主要用于国土普查、城市规划、土地确权、路网设计、农作物估产和防灾减灾等领域。",
                "cover_image": "https://aka.doubaocdn.com/s/Udka1wN3yZ"
            },
            {
                "name": "高分十三号",
                "name_en": "GF-13",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2020, 10, 12),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "地球静止轨道",
                "orbit_height": 35786,
                "resolution": 2,
                "revisit_period": 0.01,
                "swath_width": 45,
                "description": "高分十三号卫星是一颗高轨光学遥感卫星，主要用于国土普查、农作物估产、环境治理、气象预警预报和综合防灾减灾等领域。",
                "cover_image": "https://aka.doubaocdn.com/s/Rv1u1wN3yZ"
            },
            {
                "name": "高分十四号",
                "name_en": "GF-14",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2020, 12, 6),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 500,
                "resolution": 0.5,
                "revisit_period": 3,
                "swath_width": 20,
                "description": "高分十四号卫星是一颗光学立体测绘卫星，主要用于国土测绘、城市规划、土地确权、路网设计、农作物估产和防灾减灾等领域。",
                "cover_image": "https://aka.doubaocdn.com/s/qYnv1wN3yY"
            },
            {
                "name": "资源一号02D",
                "name_en": "ZY-1 02D",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2019, 9, 12),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 778,
                "resolution": 2.5,
                "revisit_period": 2,
                "swath_width": 115,
                "description": "资源一号02D卫星是空基规划中部署建设的高光谱业务卫星，属于自然资源部主持建造的中分辨率对地观测星座。",
                "cover_image": "https://aka.doubaocdn.com/s/Z6Dy1wN3yY"
            },
            {
                "name": "资源三号03星",
                "name_en": "ZY-3 03",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2020, 7, 25),
                "operator": "中国资源卫星应用中心",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 505,
                "resolution": 2.1,
                "revisit_period": 3,
                "swath_width": 50,
                "description": "资源三号03星具备多角度立体观测和激光高程控制点测量能力，与资源三号01星、02星共同组成我国立体测绘卫星星座。",
                "cover_image": "https://aka.doubaocdn.com/s/Z6Dy1wN3yY"
            },
            {
                "name": "风云三号D星",
                "name_en": "FY-3D",
                "country": "中国",
                "type": "气象",
                "launch_date": date(2017, 11, 15),
                "operator": "中国气象局",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 836,
                "resolution": 250,
                "revisit_period": 0.25,
                "swath_width": 2900,
                "description": "风云三号D星是第二代极轨气象卫星，实现了全球大气和地球环境的三维探测，提高了极轨气象卫星的探测能力。",
                "cover_image": "https://aka.doubaocdn.com/s/Wo3n1wN3yY"
            },
            {
                "name": "风云四号B星",
                "name_en": "FY-4B",
                "country": "中国",
                "type": "气象",
                "launch_date": date(2021, 6, 3),
                "operator": "中国气象局",
                "orbit_type": "地球静止轨道",
                "orbit_height": 35786,
                "resolution": 1,
                "revisit_period": 0.01,
                "swath_width": 17000,
                "description": "风云四号B星实现了每15分钟一次的全盘观测，每天可提供高频次和高分辨率的观测数据，可对台风、沙尘暴、暴雨等极端天气进行有效监测和预警。",
                "cover_image": "https://aka.doubaocdn.com/s/TxnU1wN3yY"
            },
            {
                "name": "吉林一号",
                "name_en": "Jilin-1",
                "country": "中国",
                "type": "光学",
                "launch_date": date(2015, 10, 7),
                "operator": "长光卫星技术有限公司",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 650,
                "resolution": 0.72,
                "revisit_period": 1.5,
                "swath_width": 11.6,
                "description": "吉林一号卫星星座是由长光卫星技术有限公司研制的商业遥感卫星星座，采用先进的光学成像技术和高精度姿态控制技术，具备快速重访能力。",
                "cover_image": "https://aka.doubaocdn.com/s/WueZ1wN3yY"
            },

            # ========== 美国卫星（近10年发射）==========
            {
                "name": "Landsat 8",
                "name_en": "Landsat 8",
                "country": "美国",
                "type": "光学",
                "launch_date": date(2013, 2, 11),
                "operator": "美国地质调查局",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 705,
                "resolution": 30,
                "revisit_period": 16,
                "swath_width": 185,
                "description": "Landsat 8是美国陆地卫星系列的第八颗卫星，提供了超过50年的地球观测数据。Landsat的数据全部免费向公众开放。",
                "cover_image": "https://aka.doubaocdn.com/s/j7fv1wN3yY"
            },
            {
                "name": "Landsat 9",
                "name_en": "Landsat 9",
                "country": "美国",
                "type": "光学",
                "launch_date": date(2021, 9, 27),
                "operator": "美国地质调查局",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 705,
                "resolution": 30,
                "revisit_period": 16,
                "swath_width": 185,
                "description": "Landsat 9是美国最新的陆地卫星，继承了Landsat系列50多年的数据记录，为全球土地利用变化、气候变化等研究提供连续的地球观测数据。",
                "cover_image": "https://aka.doubaocdn.com/s/GgGQ1wN3yY"
            },
            {
                "name": "WorldView-3",
                "name_en": "WorldView-3",
                "country": "美国",
                "type": "光学",
                "launch_date": date(2014, 8, 13),
                "operator": "Maxar",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 617,
                "resolution": 0.31,
                "revisit_period": 1,
                "swath_width": 13.1,
                "description": "WorldView-3是第一颗用于对地观测和先进地理空间方案的多种载荷、超光谱、高分辨率商业卫星，提供0.31米的全色分辨率。",
                "cover_image": "https://aka.doubaocdn.com/s/IVz51wN3ya"
            },

            # ========== 欧洲卫星（近10年发射）==========
            {
                "name": "Sentinel-1A",
                "name_en": "Sentinel-1A",
                "country": "欧洲",
                "type": "雷达",
                "launch_date": date(2014, 4, 3),
                "operator": "欧洲航天局",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 693,
                "resolution": 5,
                "revisit_period": 6,
                "swath_width": 400,
                "description": "Sentinel-1A是欧洲哥白尼计划的C波段SAR卫星，具有全天候、全天时的观测能力，不受云层、光照影响。",
                "cover_image": "https://aka.doubaocdn.com/s/NVzl1wN3yY"
            },
            {
                "name": "Sentinel-2A",
                "name_en": "Sentinel-2A",
                "country": "欧洲",
                "type": "光学",
                "launch_date": date(2015, 6, 23),
                "operator": "欧洲航天局",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 786,
                "resolution": 10,
                "revisit_period": 10,
                "swath_width": 290,
                "description": "Sentinel-2A是欧洲哥白尼计划的光学卫星，专门用于监测陆地和植被变化，提供高分辨率多光谱图像。",
                "cover_image": "https://aka.doubaocdn.com/s/SIwe1wN3yY"
            },
            {
                "name": "Sentinel-2B",
                "name_en": "Sentinel-2B",
                "country": "欧洲",
                "type": "光学",
                "launch_date": date(2017, 3, 7),
                "operator": "欧洲航天局",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 786,
                "resolution": 10,
                "revisit_period": 5,
                "swath_width": 290,
                "description": "Sentinel-2B与Sentinel-2A组网运行，将全球覆盖重访周期缩短至5天，大大提高了对地球表面变化的监测能力。",
                "cover_image": "https://aka.doubaocdn.com/s/SIwe1wN3yY"
            },

            # ========== 日本卫星（近10年发射）==========
            {
                "name": "ALOS-2",
                "name_en": "ALOS-2",
                "country": "日本",
                "type": "雷达",
                "launch_date": date(2014, 5, 24),
                "operator": "日本宇宙航空研究开发机构",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 628,
                "resolution": 3,
                "revisit_period": 14,
                "swath_width": 70,
                "description": "ALOS-2是日本先进陆地观测卫星，搭载L波段合成孔径雷达PALSAR-2，具有全天候、全天时观测能力。",
                "cover_image": "https://aka.doubaocdn.com/s/1irw1wN3yY"
            },
            {
                "name": "ALOS-3",
                "name_en": "ALOS-3",
                "country": "日本",
                "type": "光学",
                "launch_date": date(2023, 2, 27),
                "operator": "日本宇宙航空研究开发机构",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 669,
                "resolution": 0.8,
                "revisit_period": 1,
                "swath_width": 35,
                "description": "ALOS-3是日本新一代光学遥感卫星，提供0.8米全色分辨率和3.2米多光谱分辨率，具有高分辨率和宽幅观测能力。",
                "cover_image": "https://aka.doubaocdn.com/s/1irw1wN3yY"
            },

            # ========== 韩国卫星（近10年发射）==========
            {
                "name": "Kompsat-3A",
                "name_en": "Kompsat-3A",
                "country": "韩国",
                "type": "光学",
                "launch_date": date(2015, 3, 26),
                "operator": "韩国航空宇宙研究院",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 528,
                "resolution": 0.55,
                "revisit_period": 1,
                "swath_width": 16.8,
                "description": "Kompsat-3A是韩国高分辨率光学遥感卫星，提供0.55米全色分辨率和2.2米多光谱分辨率。",
                "cover_image": "https://aka.doubaocdn.com/s/Va11wN3yY"
            },

            # ========== 加拿大卫星（近10年发射）==========
            {
                "name": "RADARSAT Constellation",
                "name_en": "RCM",
                "country": "加拿大",
                "type": "雷达",
                "launch_date": date(2019, 6, 12),
                "operator": "加拿大航天局",
                "orbit_type": "太阳同步轨道",
                "orbit_height": 592.7,
                "resolution": 1,
                "revisit_period": 0.33,
                "swath_width": 500,
                "description": "RADARSAT Constellation Mission由三颗C波段SAR卫星组成，三星组网实现全球任意区域每天重访。",
                "cover_image": "https://aka.doubaocdn.com/s/6ktM1wN3ya"
            }
        ]

        for sat_data in satellites_data:
            satellite = Satellite(**sat_data)
            db.add(satellite)
        db.commit()
        print(f"成功插入{len(satellites_data)}颗卫星数据")

        news_data = [
            {
                "title": "我国成功发射高分十四号卫星",
                "content": "2024年1月15日，我国在西昌卫星发射中心成功发射高分十四号卫星，该卫星将用于国土普查、城市规划等领域。高分十四号卫星的发射标志着我国高分辨率对地观测系统进一步完善，将为国民经济建设提供更加有力的支撑。此次发射任务由长征三号乙运载火箭执行，卫星顺利进入预定轨道。",
                "publish_date": date(2024, 1, 15),
                "source": "新华网",
                "cover_image": "https://aka.doubaocdn.com/s/qYnv1wN3yY",
                "is_top": True
            },
            {
                "title": "全球遥感卫星数据共享平台上线",
                "content": "为促进全球遥感数据共享，国际卫星组织推出新的数据共享平台，将为科研和商业用户提供更多卫星数据。该平台整合了来自多个国家的卫星数据资源，支持多种数据格式下载，为气候变化研究、环境保护、灾害预警等领域提供了强有力的数据支持。",
                "publish_date": date(2024, 1, 10),
                "source": "科技日报",
                "cover_image": "https://aka.doubaocdn.com/s/tPJs1wN3ya",
                "is_top": False
            },
            {
                "title": "资源三号04星成功发射",
                "content": "2024年12月16日，资源三号04星在太原卫星发射中心成功发射。该卫星是我国自然资源卫星家族的新成员，将进一步提升我国自然资源调查监测能力，为国家重大战略实施提供数据保障。",
                "publish_date": date(2024, 12, 16),
                "source": "中国航天科技集团",
                "cover_image": "https://aka.doubaocdn.com/s/Z6Dy1wN3yY",
                "is_top": True
            }
        ]

        for news_item in news_data:
            news = News(**news_item)
            db.add(news)
        db.commit()
        print(f"成功插入{len(news_data)}条新闻数据")

        articles_data = [
            {
                "title": "遥感卫星的工作原理",
                "content": "遥感卫星通过搭载各种传感器，从太空对地球表面进行观测。传感器接收来自地球表面反射或发射的电磁波信息，并将其转换为数字信号传回地面。地面系统接收这些数据后，经过处理和解译，最终生成我们可用的图像产品。遥感技术具有覆盖范围大、时效性强、可重复观测等优点，广泛应用于资源调查、环境监测、灾害预警等领域。",
                "category": "技术原理",
                "cover_image": "https://aka.doubaocdn.com/s/Wo3n1wN3yY",
                "publish_date": date(2024, 1, 5)
            },
            {
                "title": "卫星遥感在环境保护中的应用",
                "content": "卫星遥感技术在环境保护中发挥着重要作用。通过多光谱和高光谱成像，可以监测森林砍伐、湿地变化、水体污染、大气成分等环境指标。例如，利用Sentinel系列卫星数据可以监测全球森林覆盖变化，为碳汇估算提供数据支撑；利用高分五号卫星可以监测大气污染气体分布，为空气质量预警提供依据。",
                "category": "应用案例",
                "cover_image": "https://aka.doubaocdn.com/s/Va11wN3yY",
                "publish_date": date(2024, 1, 2)
            },
            {
                "title": "合成孔径雷达(SAR)技术详解",
                "content": "合成孔径雷达(SAR)是一种主动式微波遥感技术。它通过发射微波脉冲并接收回波来成像，不受光照和天气条件限制，能够全天时、全天候工作。SAR技术在灾害监测、海洋观测、军事侦察等领域具有独特优势。SAR图像具有穿透云层、植被的能力，可以获取地表的三维信息，对于洪水监测、地震灾害评估等具有重要意义。",
                "category": "技术原理",
                "cover_image": "https://aka.doubaocdn.com/s/NVzl1wN3yY",
                "publish_date": date(2024, 1, 8)
            },
            {
                "title": "遥感卫星数据在各行业的应用",
                "content": "遥感卫星数据已广泛应用于国土测绘、农业估产、林业调查、水利规划、环境保护、城市规划、灾害应急等各个领域。在农业领域，可以通过遥感影像分析作物长势，估算产量；在城市规划中，可以利用高分辨率影像进行违法建筑监测；在灾害应急中，可以快速获取受灾区域影像，为救援决策提供支持。",
                "category": "应用案例",
                "cover_image": "https://aka.doubaocdn.com/s/Gern1wN3ya",
                "publish_date": date(2024, 1, 10)
            }
        ]

        for article_item in articles_data:
            article = Article(**article_item)
            db.add(article)
        db.commit()
        print(f"成功插入{len(articles_data)}篇科普文章数据")

        print("数据初始化完成！")

except Exception as e:
    print(f"数据初始化失败: {e}")
    db.rollback()
finally:
    db.close()
