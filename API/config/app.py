import streamlit as st

st.set_page_config(
    page_title="lsj",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)

st.title("lsj")
st.write("这是一个基于Streamlit的app,用于展示lsj的个人项目。")

st.sidebar.title("MPI列表")
st.sidebar.write("函数")