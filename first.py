import streamlit as st

st.title('爱情买卖')
video_arr = [
    {
        'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/24/37/33530383724/33530383724-1-192.mp4?e=ig8euxZM2rNcNbRVnWdVhwdlhWdHhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&gen=playurlv3&oi=771356656&platform=html5&trid=ee445dbf887741aa8ae5d4f7173f783h&uipk=5&nbs=1&os=cosovbv&og=hw&deadline=1765765822&mid=0&upsig=29fa6b9c0983cce3a6956474858d85df&uparams=e,gen,oi,platform,trid,uipk,nbs,os,og,deadline,mid&bvc=vod&nettype=0&bw=876159&f=h_0_0&agrr=1&buvid=&build=0&dl=0&orderid=0,1',
        'title':'第1集'
    },{
        'url':'https://www.w3school.com.cn/example/html5/mov_bbb.mp4',
        'title':'第2集'
    },{
        'url':'https://www.w3schools.com/html/movie.mp4',
        'title':'第3集'
    }]
if'ind' not in st.session_state:
    st.session_state['ind'] = 0
st.video(video_arr[st.session_state['ind']]['url'],autoplay=True)

def play(i):
    st.session_state['ind'] = int(i)

cols = st.columns(3)
for i in range(len(video_arr)):
    with cols[i]:
        st.button('第' + str(i + 1) + '集', use_container_width=True, on_click=play, args=([i]))

with st.container(border=True):  # 带边框的容器，区分详情区域
    # 分两列：左列放封面图，右列放文字详情
    detail_col1, detail_col2 = st.columns([1, 3])
    
    with detail_col1:
        # 示例封面图（可替换为自己的图片链接）
        st.image(
            "https://pic.baike.soso.com/ugc/baikepic2/19499/20220505131830-931073706_jpeg_480_320_17609.jpg/300",
            caption="爱情买卖 封面",
            use_container_width=True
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
