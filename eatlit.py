import streamlit as st
import time
import pandas as pd
import random
from datetime import datetime

st.set_page_config(
    layout="wide",
    initial_sidebar_state="expanded"
)

# 隐藏made with streamlit
hide_streamlit_style = """
            <style>
            .stButton > button {
                background-color: #EA6759;  /* 背景色 */
                color: white;               /* 文字色 */
                padding: 10px 24px;         /* 内边距 */
                font-size: 16px;            /* 文字大小 */
                border-radius: 8px;         /* 圆角 */
                border: none;               /* 去除边框 */
                cursor: pointer;            /* 鼠标悬停样式 */
            }
            .stButton > button:hover {
                background-color: yellow;  /* 悬停时背景色 */
            }
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

st.markdown(
        """
        <style>
            .z{
                font-size: 18px;
                line-height: 40px;
                margin-top: 20px;
                margin-bottom: 15px;
            }
        </style>

        """,unsafe_allow_html=True
    )


data = {
    "序号": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
    "食物": ["螺蛳粉", "渝是乎", "牛汤哥", "盒马", "金三根", "必胜客", "肯德基", "麦当劳", "宏状元", "塔斯汀", "海底捞", "塔斯汀", "吉野家", "楼下"],
}

df = pd.DataFrame(data)

st.markdown(
    r"""

    <h1><center>今天中午吃什么？</center></h1>

    </br></br></br>
    """
,unsafe_allow_html=True)

def get_daily_random_number():
    # 获取当前日期（年-月-日）作为种子
    today = datetime.now().strftime("%Y%m%d")
    
    # 使用日期作为随机数种子
    random.seed(today)
    
    # 生成1-15之间的随机整数
    return random.randint(0, 14)



_, col1, _, col2, _ = st.columns([3,2,1,2,3])

with col1:
    st.dataframe(df, column_config={"食物": st.column_config.Column(width="medium"),},hide_index=True)

with col2:
    st.markdown('')
    st.markdown('')

    # 初始化会话状态
    if 'show_dialog' not in st.session_state:
        st.session_state.show_dialog = False

    # 按钮控制显示状态
    if st.button('抽'):
        st.session_state.show_dialog = True
        with st.spinner('请等待...'):
            time.sleep(1)
        str = df.iloc[get_daily_random_number(),1]
        st.toast('🥕今天吃'+str)

    # 用expander模拟对话框
    if st.session_state.show_dialog:
        with st.expander("今天中午吃什么：", expanded=True):
            st.write("吃"+str)

        # if st.button("关闭"):
        #     st.session_state.show_dialog = False
        #     st.experimental_rerun()