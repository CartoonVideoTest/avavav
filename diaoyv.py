import streamlit as st



with open("data.txt","r") as fp:
    num = int(fp.readlines()[-1])
    if num == 0:
        num = 1


st.markdown("\n")
st.markdown("<center>"+f"你是第 {num} 个。大傻春！想干啥！" + "</center>", unsafe_allow_html=True)
st.markdown("\n")


st.markdown("\n")
st.markdown("<center><span style='color: red;'>富强 民主 文明 和谐</span></center>",
    unsafe_allow_html=True
)
st.markdown("<center><span style='color: blue;'>自由 平等 公正 法治</span></center>",
    unsafe_allow_html=True
)
st.markdown("<center><span style='color: green;'>爱国 敬业 诚信 友善</span></center>",
    unsafe_allow_html=True
)


with open("data.txt","w") as ff:
    ff.write(f"{num+1}")


