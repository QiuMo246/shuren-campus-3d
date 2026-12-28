# 南京书人实验学校 3D 校园模型 — 交接包

## 包内结构
- `shuren-campus/` 模型工程
  - `campus_layout.json` 布局蓝图（坐标系：+X 东、+Y 北，单位米；由 src/generate_layout.py 生成，改布局改生成器）
  - `src/generate_layout.py` 卫星图描点→米制坐标
  - `src/build_refined_bob.py` 精修模型总装入口（布局→Bob .pipe 场景）
  - `src/bobkit.py` Bob 构件/材质工具；`src/templates/` 常规楼群参数化模板
  - `src/buildings/` 科技楼、南门、运动区、园林独立精修模块（单模块不超过 250 行）
  - `src/make_textures.py` 中文校名、楼号、门牌与 LED 贴图生成器
  - `src/render_views.py` 全景/校门/科技楼/园林/运动区/北侧/俯视相机切换
  - `src/build_massing_bob.py` 白模生成器
  - `src/fetch_basemaps.py` Esri/OSM 瓦片抓取
  - `build/campus_refined.pipe` 当前精修场景源文件
  - `build/campus_refined.glb` 当前模型（可直接导入 Blender/Three.js）
  - `build/campus_massing.glb` 白模
  - `build/*.png` 各视角渲染（refined_render 全景 / gate_detail_view 南门 / tech_front_view 科技楼 / tech_bridge_view 连桥 / garden_view 园林 / track_view 田径场 / top_view 俯视；另含 teaching、teaching_identity、taiwan_school、taiwan_sign、dining、sports_hall 近景）；`final_review_sheet.jpg` 为 12 视角验收表
  - `refs/` 参考图：user_satellite.jpg（用户卫星图）、hand_map.jpg（手绘地图）、gate_photo.jpg（校门）、
    satellite_z18.png / osm_z18.png（底图）、photos/（用户收集的 11 张实拍+航拍，含活动照片，人物请忽略）、
    online/（网上检索实景及 SOURCES.md 来源清单）、deep_search/（深度检索资料、用户核验记录与预览表）、
    field_photos/（用户本人拍摄的 8 张现场照片缩存件、采用范围与用途说明）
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

## 2026-12-27 网上实景二次精修
- 新增 `refs/online/` 网上实景与来源清单；仅采用能确认是本校园的建筑/场地照片，未采用无关学校或生成图。
- 科技楼增加独立宽玻璃开间、红色竖向格栅和角部竖窗；大屋顶改为实体薄板与下部密格栅，入口花池改成低花坛。
- 删除红色双层尖顶亭，按实拍重建单层灰瓦翘角屋顶、红柱平台、红栏杆、石桥、矩形池塘与低多边形景观石。
- 教学/宿舍内院增加草坪、十字步道和树木；篮球场旁增加紫橙色健身器械；南门前补停车位标线。
- 七视角复核时清除了健身垫上自动散布的树木，并再次检查球场、楼群和园林构件关系。

## 2026-12-27 用户核验后的三次精修
- 深度资料已由用户逐张核验：01、02 永久排除；04 缺少大门，仅参考设计楼群体量；03、05–09 与“9 栋楼”组成获确认；新高中效果图仅作排除样本。
- 教学楼按内院实拍改为大横向玻璃窗、细分窗梃、白色遮阳板、成组橙红格栅和底层柱廊；既有连接体增加玻璃连廊带，不改动楼栋坐标与占地。
- 学生餐厅增加深红中文标牌、玻璃雨棚、金属梁柱、入口玻璃门和整体铺装；宿舍端部补充红底玻璃竖向楼梯窗带与 2 号楼标识。
- 文体中心由平面玻璃入口改为深柱廊、三层退台/栏板、内窗和侧向竖格栅，补充“文体中心”标牌、浅灰屋顶、天窗与光伏分片。
- 新增教学楼外立面、教学内院、餐厅和文体中心检查机位；最终重建时同时复核南门、科技楼、园林、运动区、北侧和俯视。
- 最终 GLB 为 7,954,520 字节，含 1,420 个网格、1,423 个节点、63 个材质和 10 张内嵌贴图；已检查所有贴图资源存在且内嵌。

## 2026-12-28 用户现场照片四轮精修
- 归档用户本人拍摄的 8 张高分辨率照片；只采用建筑、场地和固定街道设施，不固化临时横幅、施工塔吊、车辆、行人或活动布置。
- 科技楼按近景重建为五层 A/B 双翼，补宽玻璃开间、细分窗梃、角部窄窗与红格栅；开放连桥使用格栅桥面、横梁和金属栏杆，大屋顶改为真正透光的双层格栅。
- 南门高石塔以穿孔石材贴图替代错误竖玻璃条，校名墙旁补黑色电子屏；街道侧增加黄黑拒马、金属隔离柱和中央白色护栏。
- 教学楼分设 A/B/C 与横向“教学楼”字标，台商子女学校补竖向校名、屋顶暗色格栅和红色水平百叶；修正楼层线脚遮挡标牌的问题。
- 足球门补斜背网、底网和侧网，跑道附近树干增加白色涂刷层。楼栋平面仍以用户确认的卫星图锁定坐标为准。
- 完成全景、俯视、北侧、南门、科技楼、连桥、教学楼、标识、台商子女学校、运动区与餐厅等 12 视角检查。最终 GLB 为 8,594,452 字节，含 1,832 个网格、1,835 个节点、68 个材质和 15 张内嵌贴图；`web/campus.glb` 已同步为同一文件。
- 现场照片未充分确认的其余楼栋准确层高仍保留为估算。

### 一键复现
```bash
cd shuren-campus
python3 src/generate_layout.py
python3 src/make_textures.py
python3 src/build_refined_bob.py
../bob convert build/campus_refined.pipe build/campus_refined.glb
cp build/campus_refined.glb ../web/campus.glb
# 其他视角：overview / gate / gate_detail / tech / tech_front / tech_bridge / garden / track / north / top
# 近景复核：teaching / teaching_identity / taiwan_school / taiwan_sign / dining / sports_hall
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
- 科技楼五层两翼已由现场照片确认；其余各楼高度/层数仍含估算，教室在教学楼B的具体翼是占位（中楼3楼）
- 北门功能未确认；东边空地（高中部新校区）未建

## 用户要求
- 做完先自己多角度看一遍，穿模/对齐问题自己迭代改好再给他，不要发一版让他挑一处
- 细节要细，他嫌上一版粗糙
