# 南京书人实验学校 3D 校园模型 — 交接包

## 包内结构
- `shuren-campus/` 模型工程
  - `campus_layout.json` 布局蓝图（坐标系：+X 东、+Y 北，单位米；由 src/generate_layout.py 生成，改布局改生成器）
  - `src/generate_layout.py` 卫星图描点→米制坐标
  - `src/build_refined_bob.py` 精修模型总装入口（布局→Bob .pipe 场景）
  - `src/bobkit.py` Bob 构件/材质工具；`src/templates/` 常规楼群参数化模板
  - `src/buildings/` 科技楼、南门、运动区独立精修模块（单模块不超过 250 行）
  - `src/make_textures.py` 中文校名、楼号、门牌与 LED 贴图生成器
  - `src/render_views.py` 全景/校门/科技楼/运动区/北侧/俯视相机切换
  - `src/build_massing_bob.py` 白模生成器
  - `src/fetch_basemaps.py` Esri/OSM 瓦片抓取
  - `build/campus_refined.pipe` 当前精修场景源文件
  - `build/campus_refined.glb` 当前模型（可直接导入 Blender/Three.js）
  - `build/campus_massing.glb` 白模
  - `build/*.png` 各视角渲染（refined_render 全景 / gate_view 校门 / track_view 田径场 / top_view 俯视）
  - `refs/` 参考图：user_satellite.jpg（用户卫星图）、hand_map.jpg（手绘地图）、gate_photo.jpg（校门）、
    satellite_z18.png / osm_z18.png（底图）、photos/（用户收集的 11 张实拍+航拍，含活动照片，人物请忽略）
  - `refs/field_notes.md` 用户口述确认的校园事实（最重要，先读）
- `blender-campus-3d-skill/` 建模工作流 skill（源自 github.com/mmc-cube/blender-campus-3d，MIT）
  - SKILL.md 五阶段流程 + 本地无 Blender 适配说明
  - scripts/ 原版 Blender 脚本（build_massing.py 等需 bpy）
  - scripts_local/layout_to_bob.py 无 Blender 适配器（layout json→Bob pipe→GLB）
- `bob` 建模/渲染软件 Bob 1.3.1（Linux x86_64 单文件，.pipe 场景 DSL）
  - 渲染：`./bob eval --scene --fast --size 1280x960 --render out.png --out model.glb scene.pipe`
  - 路径追踪：把 --fast 换成 --spp 32

## 2026-12-27 续作精修
- 科技楼由实心内院方块改为照片中的 A/B 双翼、玻璃入口中庭、宽台阶、上层连桥与深棕格栅大屋顶。
- 南门按“保安亭—旋转小门—黄色伸缩门—高石塔—校名石墙”重排，修复石塔与校名墙穿插；校名和英文使用内嵌 UV 贴图。
- 田径场改为连续胶囊形跑道线、矩形足球场、完整禁区/球门；网球场移至跑道外侧并校正为狭长双场地，避免压到跑道和楼体。
- 看台补充分段座椅、中央通道、体育器械室/广播室、主席台 LED 与连续弧形膜棚。
- 补齐北小楼、文体楼白色框架和天窗、教学楼 B 标识、池塘亭子、北侧停车场、道路、围栏、绿化、广场灯与长椅。
- 已检查全景、南门、科技楼、运动区、北侧和俯视六个视角；GLB 内嵌 7 张标牌贴图，可直接导入 Blender/Three.js。

### 一键复现
```bash
cd shuren-campus
python3 src/generate_layout.py
python3 src/make_textures.py
python3 src/build_refined_bob.py
../bob eval -q --scene --fast --size 1600x1200 \
  --render build/refined_render.png --out build/campus_refined.glb \
  build/campus_refined.pipe
# 其他视角：将 overview 换成 gate / tech / track / north / top
python3 src/render_views.py tech | ../bob eval -q --scene --fast \
  --size 1440x1080 --render build/tech_view.png -
```

## 已确认的校园事实（用户口述+手绘图+照片）
- 建筑：台商子女学校（西北院楼）、宿舍楼/餐厅（东北双院楼）、教学楼B（东双院楼，用户教室在3楼）、
  科技楼（中央，1楼图书馆，报告厅在此楼，巨大深棕格栅平屋顶+玻璃中庭）、文体楼（西南，玻璃顶）
- 南门中轴线：校门—长方形喷泉—台阶—科技楼中心同一直线
- 南门从外看左→右：保安亭、旋转小门、黄色伸缩门（用户每天走这个）、高石塔、南京書人實驗學校石墙
- 田径场西侧：看台上下两段+中间主席台（白色膜顶棚+LED横幅），通道通后门（栏杆+铁丝网，封死不让进出），
  通道两边体育器械室/广播室；校园一圈围栏+顶部铁丝网
- 科技楼北小湖+亭子（比手绘图小得多）；北边停车场+北门
- 网球场/篮球场在田径场东侧（航拍图是从北边拍的，左右别看反）

## 未确认/占位
- 各楼高度/层数是估的；教室在教学楼B的具体翼是占位（中楼3楼）
- 北门功能未确认；东边空地（高中部新校区）未建

## 用户要求
- 做完先自己多角度看一遍，穿模/对齐问题自己迭代改好再给他，不要发一版让他挑一处
- 细节要细，他嫌上一版粗糙
