import streamlit as st

page = st.sidebar.selectbox("选择页面", ["热门餐厅", "档案数据", "动物相册","音乐播放器","视频合集","简历生成器"])

if page == "热门餐厅":
    import streamlit as st
    import pandas as pd

    # 餐厅基础数据定义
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

    # 将字典转换为Pandas DataFrame并处理索引
    df = pd.DataFrame(restaurants_data)
    price_df = pd.DataFrame(price_trend_data).set_index("月份")
    hourly_df = pd.DataFrame(hourly_flow_data).set_index("小时")

    # 可视化：餐厅位置地图
    st.header("📍 餐厅位置")
    st.map(df[["latitude", "longitude"]])

    # 可视化：餐厅评分柱状图
    st.header("⭐ 餐厅评分")
    st.bar_chart(df.set_index("餐厅")["评分"])

    # 可视化：人均消费折线图
    st.header("💰 不同餐厅价格")
    st.line_chart(df.set_index("餐厅")["人均消费(元)"])

    # 可视化：12个月价格走势折线图
    st.header("💹 5家餐厅12个月价格走势")
    st.line_chart(price_df, width=800, height=400)

    # 可视化：24小时用餐高峰时段面积图（补全的核心代码）
    st.header("🍲 5家餐厅24小时用餐高峰时段")
    st.area_chart(hourly_df, width=800, height=400)  # 使用面积图更适合展示客流趋势

elif page == "档案数据":
    import streamlit as st
    import pandas as pd

    st.title("学生 小农 数字档案")
    st.divider()

    st.subheader("🔑 基础信息")
    st.write(f"**学生ID**：NTD-2025-001")
    # 修复：添加分隔符（空格/换行），修正字符串拼接的语法错误
    st.write(f"**注册时间**：2025-12-11  |  **精神状态**：<span style='color:green'>✔ 正常</span>", unsafe_allow_html=True)
    st.write(f"**当前位置**：实训108  |  **安全等级**：<span style='color:green'>绝密</span>", unsafe_allow_html=True)
    st.divider()

    # --------------------------
    # 技能矩阵模块
    # --------------------------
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

    # 任务日志（Table）
    st.header("📋 任务日志")
    task_data = {
        "日期": ["2023-10-01", "2023-10-12", "2023-10-20"],
        "任务": ["学生信息管理系统", "模型部署", "数据可视化展示"],
        "状态": ["● 进行中", "● 已完成", "✖ 未完成"],
        "难度": ["★★☆☆☆", "★★★☆☆", "★★★★☆"]
    }
    task_df = pd.DataFrame(task_data)
    st.table(task_df)

    # 最新代码成果（Code）
    st.header("💻 最新代码成果")
    code_content = """
    def detect_villain(ally):
        if ally:
            detect_villain(ally[:-1])
        return "ACCESS GRANTED"

    # 注：await关键字需在异步函数中使用，此处仅为展示
    # await lb_code()
    """
    st.code(code_content, language="python")

    # 系统状态（Markdown）
    st.markdown("---")
    st.markdown("""
    - **SYSTEM MESSAGE**: 下一个任务链已加载。
    - **STATUS**: 模型部署 已完成
    - **CONTROLL**: 2025-03-01 12:42:48
    - **系统状态**: 在线 | 链接状态: 已加密
    """)
elif page == "音乐播放器":
    import streamlit as st

    # 配置页面信息（放在代码最顶部，符合Streamlit最佳实践）
    st.set_page_config(page_title="可播放的音乐播放器", page_icon="🎵")
    st.title("🎵 简易音乐播放器")

    # 初始化会话状态，记录当前播放的歌曲索引
    if 'song_ind' not in st.session_state:
        st.session_state['song_ind'] = 0

    # 歌曲列表（包含封面、标题、歌手、时长、音频链接）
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

    # 获取当前歌曲信息
    current_song = songs[st.session_state['song_ind']]

    # 布局：封面+歌曲信息（列比例更协调）
    col_cover, col_info = st.columns([1, 3])
    with col_cover:
        st.image(current_song["cover"], caption="专辑封面", width=150)
    with col_info:
        st.subheader(current_song["title"])
        st.write(f"**歌手**: {current_song['singer']}")
        st.write(f"**时长**: {current_song['duration']}")

    # 核心：播放当前歌曲的音频
    st.subheader("🎧 播放音频")
    # 处理音频链接可能的加载问题，添加异常提示（提升健壮性）
    try:
        st.audio(current_song["audio_url"], format="audio/mp3", start_time=0)
    except Exception as e:
        st.warning(f"音频加载失败：{str(e)}，请检查音频链接是否有效")

    # 切换歌曲函数（逻辑不变，优化注释）
    def next_song():
        # 取模运算实现循环切换（最后一首后回到第一首）
        st.session_state['song_ind'] = (st.session_state['song_ind'] + 1) % len(songs)

    def prev_song():
        # 取模运算实现循环切换（第一首前回到最后一首）
        st.session_state['song_ind'] = (st.session_state['song_ind'] - 1) % len(songs)

    # 创建两列放置切换按钮
    c1, c2 = st.columns([1, 1])  # 改为等宽列，按钮布局更对称
    with c1:
        # 修正：删除on_click后的多余空格，符合Python代码规范
        st.button("◀️ 上一首", on_click=prev_song, use_container_width=True)
    with c2:
        # 修正：删除on_click后的多余空格，优化按钮文字的空格
        st.button("▶️ 下一首", on_click=next_song, use_container_width=True)

    # 播放进度展示（注：静态进度条，如需动态需结合音频播放事件，此处保留原效果并添加注释）
    st.write(f"⏸️ 0:00 / {current_song['duration']}")
    st.progress(0, text="播放进度：0%")  # 添加进度条文字说明，更直观
elif page == "视频合集":
    import streamlit as st

    # 配置页面信息（符合Streamlit最佳实践，放在顶部）
    st.set_page_config(page_title="不一样的视频", layout="centered")
    st.title("🎬 视频合集")

    # 定义视频数据列表
    video_arr = [
        {
            "url": "https://www.w3school.com.cn/example/html5/mov_bbb.mp4",
            "title": "第1集",
            "episode": 1,
            "intro": "这是第1集的视频,主人公是小兔子。"
        },
        {
            "url": "https://www.w3schools.com/html/movie.mp4",
            "title": "第2集",
            "episode": 2,
            "intro": "这是第2集的视频，主角是狮子在咆哮。"
        },
        {
            "url": "https://media.w3.org/2010/05/sintel/trailer.mp4",
            "title": "第3集",
            "episode": 3,
            "intro": "这是第3集的视频，主要是不良人第七季。"
        }
    ]

    # 初始化会话状态，记录当前播放的视频索引（修复：添加空格，修正语法错误）
    if 'ind' not in st.session_state:
        st.session_state['ind'] = 0

    # 播放当前选中的视频（修复：逗号后添加空格，优化格式）
    st.video(video_arr[st.session_state['ind']]['url'], autoplay=True)

    # 定义切换视频的函数：接收索引参数，更新会话状态
    def play(i):
        st.session_state['ind'] = int(i)

    # 创建3列放置集数按钮
    cols = st.columns(3)
    for i in range(len(video_arr)):
        with cols[i]:
            # 修复：删除on_click后的多余空格，优化按钮文字的拼接方式
            st.button(
                f"第{i + 1}集", 
                use_container_width=True, 
                on_click=play, 
                args=[i]  # 修复：args参数是列表，无需额外嵌套[]
            )

    # 视频简介区域（优化：添加分隔线，让布局更清晰）
    st.divider()
    st.markdown('<div class="video-intro">', unsafe_allow_html=True)
    st.subheader(f"{video_arr[st.session_state['ind']]['title']} 简介")
    st.write(video_arr[st.session_state['ind']]['intro'])
    st.markdown('</div>', unsafe_allow_html=True)
        
elif page == "简历生成器":
    import streamlit as st
    from datetime import datetime, time, timedelta
    from PIL import Image
    import io

    # 配置页面信息（放在代码最顶部，符合Streamlit最佳实践）
    st.set_page_config(
        page_title="个人简历生成器",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    # 自定义CSS样式（统一页面风格）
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
        /* 分栏容器：全屏宽度，保留少量内边距 */
        .stColumns {
            width: 100%;
            margin: 0;
            padding: 0 20px;
        }
        /* 表单输入组件：浅灰背景提升体验，黑色文字 */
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
        /* 折叠面板：白色背景 + 浅灰边框 */
        .stExpander {
            background-color: #ffffff;
            border: 1px solid #dddddd;
            width: 100%;
        }
        /* 简历预览卡片：白色背景 + 轻微阴影，提升层次感 */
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
        .resume-name {
            font-size: 24px;
            font-weight: bold;
            color: #000000 !important;
            margin: 0 0 10px 0;
        }
        .resume-info {
            font-size: 14px;
            color: #000000 !important;
            line-height: 1.8;
            margin: 5px 0;
        }
        .resume-section-title {
            font-size: 18px;
            font-weight: bold;
            color: #000000 !important;
            margin: 25px 0 10px 0;
            padding-bottom: 5px;
            border-bottom: 2px solid #2196F3;
        }
        .resume-content {
            font-size: 14px;
            color: #333333 !important;
            line-height: 1.6;
        }
        </style>
    """, unsafe_allow_html=True)

    # 页面标题
    st.markdown("<h1 style='text-align: center; padding: 15px 0; background-color: #ffffff; margin: 0; color: #000000;'>📄 个人简历生成器</h1>", unsafe_allow_html=True)
    st.divider()

    # 分栏：左侧输入区，右侧预览区
    col_input, col_preview = st.columns([1, 2], gap="large")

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
                max_value=datetime.now() - timedelta(days=365*18)  # 限制为年满18岁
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
            intro = st.text_area("个人简介", value="", height=120, placeholder="请简要介绍你的工作经历、专业能力、求职优势等")

    with col_preview:
        st.header("📋 简历实时预览")
        st.markdown("<div class='resume-card'>", unsafe_allow_html=True)
        
        # 头像与基本信息行
        avatar_row = st.columns([0.2, 0.8], gap="medium")
        with avatar_row[0]:
            if photo_file:
                # 处理上传的图片，限制尺寸
                img = Image.open(io.BytesIO(photo_file.read()))
                img.thumbnail((150, 180))
                st.image(img, width=150)
            else:
                # 占位图提示上传头像
                st.image("https://via.placeholder.com/150x180?text=请上传头像", width=150)
        
        with avatar_row[1]:
            # 姓名（默认提示文字）
            st.markdown(f"<p class='resume-name'>{name if name else '请填写姓名'}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>应聘职位：{position if position else '请填写应聘职位'}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>性别：{gender} | 出生年月：{birth_date.strftime('%Y年%m月')}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>学历：{education} | 工作经验：{work_exp}年</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>联系电话：{phone if phone else '请填写联系电话'} | 电子邮箱：{email if email else '请填写电子邮箱'}</p>", unsafe_allow_html=True)
            st.markdown(f"<p class='resume-info'>最佳联系时间：{contact_time.strftime('%H:%M')} | 期望薪资：{salary_range[0]}-{salary_range[1]}元/月</p>", unsafe_allow_html=True)

        # 专业技能板块
        st.markdown("<p class='resume-section-title'>专业技能</p>", unsafe_allow_html=True)
        st.markdown(f"<p class='resume-content'>{', '.join(skills) if skills else '请在左侧勾选你的专业技能'}</p>", unsafe_allow_html=True)

        # 语言能力板块
        st.markdown("<p class='resume-section-title'>语言能力</p>", unsafe_allow_html=True)
        st.markdown(f"<p class='resume-content'>{', '.join(languages) if languages else '请在左侧选择你的语言能力'}</p>", unsafe_allow_html=True)

        # 个人简介板块
        st.markdown("<p class='resume-section-title'>个人简介</p>", unsafe_allow_html=True)
        st.markdown(f"<p class='resume-content'>{intro.replace('\\n', '<br>') if intro else '请在左侧填写个人简介'}</p>", unsafe_allow_html=True)

        # 修复：补充缺失的HTML闭合标签，让样式生效完整
        st.markdown("</div>", unsafe_allow_html=True)
else:
    import streamlit as st

    # 配置页面信息（建议放在代码最顶部）
    st.set_page_config(page_title="相册", page_icon="😀")
    st.title("🐾 动物相册")

    # 初始化会话状态，用于记录当前图片索引
    if 'ind' not in st.session_state:
        st.session_state['ind'] = 0

    # 定义图片数据：包含图片链接和说明文字
    images = [
        {
            'url': "https://img95.699pic.com/photo/60025/2131.jpg_wh300.jpg!/fh/300/quality/90",
            'text': "狗"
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

    # 展示当前图片，设置宽度让图片更协调
    st.image(
        images[st.session_state['ind']]['url'],
        caption=images[st.session_state['ind']]['text'],
        width=500  # 优化：设置图片宽度，避免图片过大/过小
    )

    # 定义图片切换函数
    def nextImg():
        # 取模运算实现循环切换（最后一张后回到第一张）
        st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)

    def prevImg():
        # 取模运算实现循环切换（第一张前回到最后一张）
        st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)

    # 创建两列用于放置按钮（删除了重复的列定义）
    c1, c2 = st.columns((2, 2))

    # 上一张按钮
    with c1:
        st.button("上一张", on_click=prevImg, use_container_width=True)  # 修正：删除on_click后的多余空格

    # 下一张按钮
    with c2:
        st.button("下一张", on_click=nextImg, use_container_width=True)  # 修正：删除多余的空行和空格

   
