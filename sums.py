import streamlit as st
import pandas as pd
from datetime import datetime, time, timedelta
from PIL import Image
import io

# ===================== 全局配置与样式 =====================
# 页面基础配置（仅设置一次，避免重复）
st.set_page_config(
    layout="wide",
    page_title="综合数据平台",
    page_icon="😀"
)

# 全局CSS样式（统一页面风格，修复图片与选项卡布局冲突）
st.markdown("""
<style>
    /* 图片靠左对齐，添加间距 */
    div[data-testid="stImage"] {
        float: left !important;
        margin-right: 20px !important;
        margin-bottom: 10px !important;
    }
    /* 选项卡清除浮动，避免布局错乱 */
    div[data-testid="stTabs"] {
        clear: both !important;
        padding-top: 10px !important;
    }
    /* 音乐播放器深色主题样式 */
    .stApp { background-color: #121212; color: #ffffff; }
    .stButton > button { background-color: #333; color: #fff; border: 1px solid #555; border-radius: 4px; }
    .stSlider > div > div { background-color: #444; }
    .stExpander { background-color: #222; }
    /* 简历生成器样式（覆盖深色主题，保证白色背景） */
    .resume-page .stApp {
        background-color: #ffffff !important;
        color: #000000 !important;
    }
</style>
""", unsafe_allow_html=True)

# 顶部展示图片
st.image(
    "https://www.gxvnu.edu.cn/images/QQtupian20240701090920_fuben.png",
    width=600,
    caption=None
)

# ===================== 选项卡创建 =====================
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    ["数据档案", "南宁美食数据", "相册", "音乐播放", "视频播放", "个人简历"]
)

# ===================== 选项卡1：数据档案 =====================
with tab1:
    st.title("学生 小钟 数字档案")
    st.divider()

    # 基础信息
    st.subheader("🔑 基础信息")
    st.write(f"**学生ID**：NTD-2025-001")
    st.write(f"**注册时间**：2025-12-11  **精神状态**：<span style='color:green'>✔ 正常</span>", unsafe_allow_html=True)
    st.write(f"**当前位置**：实训108  **安全等级**：<span style='color:green'>绝密</span>", unsafe_allow_html=True)
    st.divider()

    # 技能矩阵模块
    st.subheader("📊 技能矩阵")
    skill_cols = st.columns(3)

    # 技能1：C语言
    with skill_cols[0]:
        st.title('C语言', help='点我查看')
        st.write(f"<h2>95%</h2>", unsafe_allow_html=True)
        st.write("<span style='color:green'>↑ +2%</span>", unsafe_allow_html=True)

    # 技能2：Python
    with skill_cols[1]:
        st.title('Python', help='点我查看')
        st.write(f"<h2>87%</h2>", unsafe_allow_html=True)
        st.write("<span style='color:red'>↓ -1%</span>", unsafe_allow_html=True)

    # 技能3：Java
    with skill_cols[2]:
        st.title('Java', help='点我查看')
        st.write(f"<h2>68%</h2>", unsafe_allow_html=True)
        st.write("<span style='color:red'>↓ -10%</span>", unsafe_allow_html=True)

    # 课程进度
    st.write("**Streamlit课程进度**")
    st.progress(45, text="45%")
    st.divider()

    # 任务日志
    st.header("📋 任务日志")
    task_data = {
        "日期": ["2023-10-01", "2023-10-12", "2023-10-20"],
        "任务": ["学生信息管理系统", "模型部署", "数据可视化展示"],
        "状态": ["● 进行中", "● 已完成", "✖ 未完成"],
        "难度": ["★★☆☆☆", "★★★☆☆", "★★★★☆"]
    }
    task_df = pd.DataFrame(task_data)
    st.table(task_df)

    # 最新代码成果
    st.header("💻 最新代码成果")
    code_content = """
def detect_villain(ally):
    if ally:
        detect_villain(ally[:-1])
    return "ACCESS GRANTED"
await lb_code()
    """
    st.code(code_content, language="python")

    # 系统状态
    st.markdown("---")
    st.markdown("""
- **SYSTEM MESSAGE**: 下一个任务链已加载。
- **STATUS**: 模型部署 已完成
- **CONTROLL**: 2025-03-01 12:42:48
- **系统状态**: 在线 | 链接状态: 已加密
    """)

# ===================== 选项卡2：南宁美食数据 =====================
with tab2:
    # 餐厅基础数据
    restaurants_data = {
        "餐厅": ["星艺会尝不忘", "高峰柠檬鸭", "复记老友粉", "好友缘", "西冷牛排店"],
        "类型": ["中餐", "中餐", "快餐", "自助餐", "西餐"],
        "评分": [4.2, 4.5, 4.0, 4.7, 4.3],
        "人均消费(元)": [15, 20, 25, 35, 50],
        "latitude": [22.853838, 22.965046, 22.812200, 22.809105, 22.839699],
        "longitude": [108.222177, 108.353921, 108.266629, 108.378664, 108.245804]
    }

    # 12个月价格走势数据
    price_trend_data = {
        "月份": ["01月", "02月", "03月", "04月", "05月", "06月", "07月", "08月", "09月", "10月", "11月", "12月"],
        "星艺会尝不忘": [15, 15, 13, 12, 15, 16, 13, 16, 15, 17, 16, 16],
        "高峰柠檬鸭": [26, 25, 22, 22, 23, 26, 24, 24, 23, 25, 21, 21],
        "复记老友粉": [25, 25, 26, 26, 27, 27, 28, 16, 27, 27, 26, 26],
        "好友缘": [35, 36, 27, 37, 38, 38, 20, 39, 38, 37, 36, 36],
        "西冷牛排店": [48, 51, 24, 52, 53, 53, 54, 54, 53, 52, 41, 51]
    }

    # 24小时客流数据
    hourly_flow_data = {
        "小时": [f"{h:02d}点" for h in range(24)],
        "星艺会尝不忘": [0,0,0,0,0,0,5,10,20,30,60,80,70,40,20,15,25,50,70,40,20,10,5,0],
        "高峰柠檬鸭": [0,0,0,0,0,0,3,8,15,25,50,90,80,50,30,20,35,60,85,50,25,10,5,0],
        "复记老友粉": [0,0,0,0,0,10,20,40,60,80,95,100,85,60,40,30,50,70,80,60,30,15,5,0],
        "好友缘": [0,0,0,0,0,0,2,5,10,15,30,50,70,60,40,30,40,60,90,70,40,20,10,0],
        "西冷牛排店": [0,0,0,0,0,0,1,3,5,10,20,30,40,35,30,25,40,70,80,60,30,15,5,0]
    }

    # 数据框转换
    df = pd.DataFrame(restaurants_data)
    price_df = pd.DataFrame(price_trend_data).set_index("月份")
    hourly_df = pd.DataFrame(hourly_flow_data).set_index("小时")

    # 可视化展示
    st.header("📍 餐厅位置")
    st.map(df[["latitude", "longitude"]])

    st.header("⭐ 餐厅评分")
    st.bar_chart(df.set_index("餐厅")["评分"])

    st.header("💰 不同餐厅价格")
    st.line_chart(df.set_index("餐厅")["人均消费(元)"])

    st.header("💹 5家餐厅12个月价格走势")
    st.line_chart(price_df, width=800, height=400)

    st.header("🍲 5家餐厅24小时用餐高峰时段")
    st.area_chart(hourly_df, width=800, height=400)

# ===================== 选项卡3：相册 =====================
with tab3:
    st.title("动物相册")

    # 初始化会话状态
    if 'img_ind' not in st.session_state:
        st.session_state['img_ind'] = 0

    # 图片数据列表
    images = [
        {
            'url': "https://img95.699pic.com/photo/50484/2349.jpg_wh300.jpg!/fh/300/quality/90",
            'text': "老虎"
        },
        {
            'url': "https://img.shetu66.com/2023/06/28/1687920981963810.png",
            'text': "猪"
        },
        {
            'url': "https://live.staticflickr.com/2686/4497672316_d283310530_3k.jpg",
            'text': "狮子"
        }
    ]

    # 展示当前图片
    st.image(
        images[st.session_state['img_ind']]['url'],
        caption=images[st.session_state['img_ind']]['text'],
        width="stretch"  # 自适应列宽
    )

    # 图片切换函数
    def nextImg():
        st.session_state['img_ind'] = (st.session_state['img_ind'] + 1) % len(images)

    def prevImg():
        st.session_state['img_ind'] = (st.session_state['img_ind'] - 1) % len(images)

    # 切换按钮
    col1, col2 = st.columns(2)
    with col1:
        # 修复：on_click后全角空格改为半角
        st.button("上一张", on_click=prevImg, use_container_width=True)
    with col2:
        st.button("下一张", on_click=nextImg, use_container_width=True)

# ===================== 选项卡4：音乐播放 =====================
with tab4:
    st.title("🎵 简易音乐播放器")

    # 初始化会话状态
    if 'song_ind' not in st.session_state:
        st.session_state['song_ind'] = 0

    # 歌曲列表
    songs = [
        {
            "cover": "https://p5.itc.cn/images01/20210506/8ba5af5eb61d448babfab77122b1dc05.jpeg",
            "title": "Bohemian Rhapsody",
            "singer": "Queen",
            "duration": "5:19",
            "audio_url": "https://music.163.com/song/media/outer/url?id=5257138.mp3"
        },
        {
            "cover": "https://pic1.zhimg.com/v2-fb52522bb45b20f52b5c07cc3f2d60c9_r.jpg",
            "title": "爱情的索嗨",
            "singer": "广东说唱王",
            "duration": "2:22",
            "audio_url": "https://music.163.com/song/media/outer/url?id=3323077522.mp3"
        },
        {
            "cover": "https://www.maoyouhe.com/wp-content/uploads/2023/07/4dd02e664ef7aab3554cdd312b0821f.png",
            "title": "大东北是我的家乡",
            "singer": "袁娅维TIA RAY",
            "duration": "3:46",
            "audio_url": "https://music.163.com/song/media/outer/url?id=3327141886.mp3"
        }
    ]

    # 当前歌曲信息
    current_song = songs[st.session_state['song_ind']]

    # 封面+歌曲信息布局
    col_cover, col_info = st.columns([1, 2])
    with col_cover:
        st.image(current_song["cover"], caption="专辑封面", width=150)
    with col_info:
        st.subheader(current_song["title"])
        st.write(f"歌手: {current_song['singer']}")
        st.write(f"时长: {current_song['duration']}")

    # 音频播放
    st.subheader("🎧 播放音频")
    st.audio(current_song["audio_url"], format="audio/mp3", start_time=0)

    # 歌曲切换函数
    def next_song():
        st.session_state['song_ind'] = (st.session_state['song_ind'] + 1) % len(songs)

    def prev_song():
        st.session_state['song_ind'] = (st.session_state['song_ind'] - 1) % len(songs)

    # 切换按钮
    btn_col1, btn_col2 = st.columns([2, 2])
    with btn_col1:
        # 修复：on_click后全角空格改为半角
        st.button("◀️上一首", on_click=prev_song, use_container_width=True)
    with btn_col2:
        st.button("▶️下一首", on_click=next_song, use_container_width=True)

    # 播放进度展示
    st.write(f"⏸️ 0:00 / {current_song['duration']}")
    st.progress(0)

# ===================== 选项卡5：视频播放 =====================
with tab5:
    st.title("爱情买卖")

    # 视频列表数据
    video_arr = [
        {
            'url': 'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/24/37/33530383724/33530383724-1-192.mp4?e=ig8euxZM2rNcNbRVnWdVhwdlhWdHhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&gen=playurlv3&oi=771356656&platform=html5&trid=ee445dbf887741aa8ae5d4f7173f783h&uipk=5&nbs=1&os=cosovbv&og=hw&deadline=1765765822&mid=0&upsig=29fa6b9c0983cce3a6956474858d85df&uparams=e,gen,oi,platform,trid,uipk,nbs,os,og,deadline,mid&bvc=vod&nettype=0&bw=876159&f=h_0_0&agrr=1&buvid=&build=0&dl=0&orderid=0,1',
            'title': '第1集'
        },
        {
            'url': 'https://www.w3school.com.cn/example/html5/mov_bbb.mp4',
            'title': '第2集'
        },
        {
            'url': 'https://www.w3schools.com/html/movie.mp4',
            'title': '第3集'
        }
    ]

    # 初始化会话状态
    if 'video_ind' not in st.session_state:
        st.session_state['video_ind'] = 0

    # 播放当前视频
    st.video(video_arr[st.session_state['video_ind']]['url'], autoplay=True)

    # 切换视频函数
    def play(i):
        st.session_state['video_ind'] = int(i)

    # 集数按钮
    cols = st.columns(3)
    for i in range(len(video_arr)):
        with cols[i]:
            # 修复：on_click后全角空格改为半角
            st.button(f"第{i + 1}集", use_container_width=True, on_click=play, args=[i])

    # 剧集详情
    with st.container(border=True):
        detail_col1, detail_col2 = st.columns([1, 3])
        with detail_col1:
            st.image(
                "https://pic.baike.soso.com/ugc/baikepic2/19499/20220505131830-931073706_jpeg_480_320_17609.jpg/300",
                caption="爱情买卖 封面",
                width="stretch"
            )
        with detail_col2:
            st.subheader("爱情买卖")
            st.markdown("""
            **类型**：都市 / 情感 / 喜剧  
            **年份**：2025  
            **主演**：钟三、农四、龙五  
            **简介**：  
            本剧讲述了在繁华都市中，主人公们围绕着爱情、亲情、事业展开的一系列啼笑皆非的故事。
            面对生活中的得失与选择，他们最终懂得了「爱情不是买卖，真心才最珍贵」的道理，
            演绎了一段段温暖又治愈的都市人生。
            """)

# ===================== 选项卡6：个人简历 =====================
with tab6:
    # 简历专属CSS样式（覆盖深色主题）
    st.markdown("""
        <style>
        /* 全局样式：纯白色背景 + 黑色文字 */
        .stApp {
            background-color: #ffffff !important;
            color: #000000 !important;
            padding: 0 !important;
            margin: 0 !important;
        }
        /* 所有原生组件文字统一为黑色 */
        .stMarkdown, .stText, .stHeader, .stSubheader, .stExpanderHeader,
        .stRadio label, .stCheckbox label, .stSelectbox label, .stSlider label,
        .stFileUploader label, .stTimeInput label, .stDateInput label {
            color: #000000 !important;
        }
        /* 表单输入组件样式 */
        .stTextInput > div > div > input,
        .stSelectbox > div > div > select,
        .stSlider > div > div > div,
        .stTimeInput > div > div > input,
        .stDateInput > div > div > input,
        .stTextArea > div > div > textarea {
            background-color: #f8f8f8;
            color: #000000 !important;
            border: 1px solid #dddddd;
            width: 100%;
        }
        /* 折叠面板样式 */
        .stExpander {
            background-color: #ffffff;
            border: 1px solid #dddddd;
            width: 100%;
        }
        /* 简历预览卡片样式 */
        .resume-card {
            background-color: #ffffff;
            border: 1px solid #eeeeee;
            border-radius: 6px;
            padding: 25px;
            color: #000000 !important;
            width: 100%;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        }
        /* 预览区文字样式 */
        .resume-name { font-size: 24px; font-weight: bold; margin: 0 0 10px 0; }
        .resume-info { font-size: 14px; line-height: 1.8; margin: 5px 0; }
        .resume-section-title {
            font-size: 18px; font-weight: bold; margin: 25px 0 10px 0;
            padding-bottom: 5px; border-bottom: 2px solid #2196F3;
        }
        .resume-content { font-size: 14px; color: #333333 !important; line-height: 1.6; }
        </style>
    """, unsafe_allow_html=True)

    # 页面标题
    st.markdown(
        "<h1 style='text-align: center; padding: 15px 0; margin: 0;'>📄 个人简历生成器</h1>",
        unsafe_allow_html=True
    )
    st.divider()

    # 主体布局：输入区 + 预览区
    col_input, col_preview = st.columns([1, 2], gap="large")

    # 左侧：信息输入区
    with col_input:
        st.header("🎯 个人信息填写")

        # 基础信息折叠面板
        with st.expander("基础信息", expanded=True):
            st.write("**个人照片**（支持JPG/PNG格式）")
            photo_file = st.file_uploader(
                "点击上传头像",
                type=["jpg", "png", "jpeg"],
                accept_multiple_files=False,
                label_visibility="collapsed"
            )
            name = st.text_input("姓名", value="")
            gender = st.radio("性别", ["男", "女", "其他"], horizontal=True)
            position = st.text_input("应聘职位", value="")
            phone = st.text_input("联系电话", value="")
            email = st.text_input("电子邮箱", value="")
            birth_date = st.date_input(
                "出生日期",
                value=datetime(2000, 1, 1),
                min_value=datetime(1980, 1, 1),
                max_value=datetime.now() - timedelta(days=365*18)
            )

        # 教育与工作折叠面板
        with st.expander("教育与工作", expanded=True):
            education = st.selectbox("学历", ["高中", "大专", "本科", "硕士", "博士"], index=0)
            work_exp = st.slider("工作经验（年）", 0, 20, value=0, format="%d年")
            salary_range = st.slider("期望薪资（元/月）", 5000, 50000, value=(5000, 10000), step=500)
            contact_time = st.time_input("最佳联系时间", value=time(9, 0))

        # 能力与简介折叠面板
        with st.expander("能力与简介", expanded=True):
            languages = st.multiselect(
                "语言能力",
                ["中文（母语）", "英语（CET-4）", "英语（CET-6）", "日语（N2）", "韩语（TOPIK3）"],
                default=[]
            )
            st.write("**专业技能**（可多选）")
            skills = []
            skill_ops = [("Python", False), ("HTML/CSS", False), ("软件测试", False), ("SQL", False), ("自动化测试", False)]
            for skill, checked in skill_ops:
                if st.checkbox(skill, value=checked):
                    skills.append(skill)
            intro = st.text_area(
                "个人简介",
                value="",
                height=120,
                placeholder="请简要介绍你的工作经历、专业能力、求职优势等"
            )

    # 右侧：简历预览区
    with col_preview:
        st.header("📋 简历实时预览")
        st.markdown("<div class='resume-card'>", unsafe_allow_html=True)

        # 头像与基础信息
        avatar_row = st.columns([0.2, 0.8], gap="medium")
        with avatar_row[0]:
            if photo_file:
                img = Image.open(io.BytesIO(photo_file.read()))
                img.thumbnail((150, 180))
                st.image(img, width=150)
            else:
                st.image("https://via.placeholder.com/150x180?text=请上传头像", width=150)

        with avatar_row[1]:
            st.markdown(f"<p class='resume-name'>{name if name else '请填写姓名'}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>应聘职位：{position if position else '请填写应聘职位'}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>性别：{gender} | 出生年月：{birth_date.strftime('%Y年%m月')}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>学历：{education} | 工作经验：{work_exp}年</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>联系电话：{phone if phone else '请填写联系电话'} | 电子邮箱：{email if email else '请填写电子邮箱'}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>最佳联系时间：{contact_time.strftime('%H:%M')} | 期望薪资：{salary_range[0]}-{salary_range[1]}元/月</p>", unsafe_allow_html=True)

        # 专业技能
        st.markdown("<p class='resume-section-title'>专业技能</p>", unsafe_allow_html=True)
        st.markdown(f"<p class='resume-content'>{', '.join(skills) if skills else '请在左侧勾选你的专业技能'}</p>", unsafe_allow_html=True)

        # 语言能力
        st.markdown("<p class='resume-section-title'>语言能力</p>", unsafe_allow_html=True)
        st.markdown(f"<p class='resume-content'>{', '.join(languages) if languages else '请在左侧选择你的语言能力'}</p>", unsafe_allow_html=True)

        # 个人简介
        st.markdown("<p class='resume-section-title'>个人简介</p>", unsafe_allow_html=True)
        intro_render = intro.replace('\n', '<br>') if intro else '请在左侧填写个人简介'
        st.markdown(f"<p class='resume-content'>{intro_render}</p>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)
