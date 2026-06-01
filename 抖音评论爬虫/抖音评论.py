# -*- coding: utf-8 -*-
"""
Created on Mon Mar 25 19:06:13 2024

@author: 19694
"""


import requests


#第一批数据
#cursor:0
#观察往后的标尺cursor是多少



#cursor = 0
while True:
    #1.找到网址，需要的数据的入口
    url = "https://www.douyin.com/aweme/v1/web/comment/list/?device_platform=webapp&aid=6383&channel=channel_pc_web&aweme_id=7370874957535956275&cursor=0&count=20&item_type=0&insert_ids=&whale_cut_token=&cut_version=1&rcFT=&update_version_code=170400&pc_client_type=1&version_code=170400&version_name=17.4.0&cookie_enabled=true&screen_width=1707&screen_height=960&browser_language=zh-CN&browser_platform=Win32&browser_name=Chrome&browser_version=124.0.0.0&browser_online=true&engine_name=Blink&engine_version=124.0.0.0&os_name=Windows&os_version=10&cpu_core_num=16&device_memory=8&platform=PC&downlink=10&effective_type=4g&round_trip_time=100&webid=7363586281089762842&msToken=KaRC1XGLVU713DQBGqKmjrmoprq0ZIbq8dY2VSaRrllBj0kvFnlY2U88pA8omRrhwRGLTqE6WesYej6T2Eqs_jrNVUJXlqccVY0UM-Rlkq3x7TliasETmpkvMkGYoL8%3D&a_bogus=mX8hQmu6mDINgDyf5vnLfY3q6I-3YDey0trEMD2fonvCDg39HMPo9exLptJvn2RjLG%2FlIeujy4hbTpOgrQ2GMZwf9Skw%2F2AhmDSkKl5Q5xSSs1XyeykgJUsNmktRSeo2RkBlrOXsq7pHKR8m09oHmhK4bIOwu3GMWD%3D%3D&verifyFp=verify_lvm6cwjt_KKpee59N_usEm_4spe_8wwc_npmS3PRh9vuP&fp=verify_lvm6cwjt_KKpee59N_usEm_4spe_8wwc_npmS3PRh9vuP"
    #2.伪装爬虫，应对网站的检查
    headers = {'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
               'cookie':"ttwid=1%7C23yEwolaMEP65TouW4fG-1JwkPdvLRGUsCaPzMs7gak%7C1714468548%7Ccd4a2ec196099cd93e4157ffa4c6510e0bad26d78ab33c4ee39e5255d9a29a32; xgplayer_user_id=537141862574; passport_csrf_token=0e13bf9377c375efd64d79aed39d4dbd; passport_csrf_token_default=0e13bf9377c375efd64d79aed39d4dbd; bd_ticket_guard_client_web_domain=2; s_v_web_id=verify_lvm6cwjt_KKpee59N_usEm_4spe_8wwc_npmS3PRh9vuP; n_mh=TzaxQQO0D0kxzMcg31rw9FexTxQbnqoXlGOOnbbDHBc; LOGIN_STATUS=1; store-region=cn-ah; store-region-src=uid; _bd_ticket_crypt_doamin=2; __security_server_data_status=1; my_rd=2; __live_version__=%221.1.1.9998%22; live_use_vvc=%22false%22; douyin.com; device_web_cpu_core=16; device_web_memory_size=8; architecture=amd64; dy_swidth=1707; dy_sheight=960; strategyABtestKey=%221716250911.986%22; csrf_session_id=d2f4bd0a5c4dfbf6a3f24cffc93baab2; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Atrue%2C%22volume%22%3A0.5%7D; __ac_nonce=0664be92000f392e39172; __ac_signature=_02B4Z6wo00f01-1EjxQAAIDC52JUvbiw0YftZIuAAJ0kfe; FORCE_LOGIN=%7B%22videoConsumedRemainSeconds%22%3A180%2C%22isForcePopClose%22%3A1%7D; d_ticket=6ea42007ba4b33d0372987546be8cf61e8122; passport_assist_user=CkFGL2hFdulXIlw1YYezq1aRe56I8Mo6DDz_TSRz3FbYgLEGDdpOjpEPSc4rDxvsIXHDiiNAI-Loinbp5PGkWHNwXBpKCjwsFzFtKEYaOD_S4uWs_5ijWDcQ5hDm_4JYrJvYIUj-4oncC3DEZ-vJ0XGHfzkM1l0hjEF-aG7bOdXF23gQo-3RDRiJr9ZUIAEiAQNbVJaN; sso_auth_status=9ec697ba8bd5c490811b11be796f6044; sso_auth_status_ss=9ec697ba8bd5c490811b11be796f6044; sso_uid_tt=ca6d48b435572004e97e794b038b6044; sso_uid_tt_ss=ca6d48b435572004e97e794b038b6044; toutiao_sso_user=a1d62b627b1b3fd9ac21011ed0adb2c4; toutiao_sso_user_ss=a1d62b627b1b3fd9ac21011ed0adb2c4; sid_ucp_sso_v1=1.0.0-KDdjNDg3MzU1YWQ1N2FhYTk0YjcwY2I5ZjFiNzE0MjQxYTdkN2Q0NDYKHwi32oD7zMzgBBC50q-yBhjvMSAMMMXss6IGOAJA8QcaAmxmIiBhMWQ2MmI2MjdiMWIzZmQ5YWMyMTAxMWVkMGFkYjJjNA; ssid_ucp_sso_v1=1.0.0-KDdjNDg3MzU1YWQ1N2FhYTk0YjcwY2I5ZjFiNzE0MjQxYTdkN2Q0NDYKHwi32oD7zMzgBBC50q-yBhjvMSAMMMXss6IGOAJA8QcaAmxmIiBhMWQ2MmI2MjdiMWIzZmQ5YWMyMTAxMWVkMGFkYjJjNA; passport_auth_status=041c1678cf6101751dc0ee8c37b17386%2Ce5c657769a7983010d8545a08c644f70; passport_auth_status_ss=041c1678cf6101751dc0ee8c37b17386%2Ce5c657769a7983010d8545a08c644f70; uid_tt=86de652fae3eee728e562b7d0b2fc6d8; uid_tt_ss=86de652fae3eee728e562b7d0b2fc6d8; sid_tt=ea14a424ed960edac69e98697e5c6bb2; sessionid=ea14a424ed960edac69e98697e5c6bb2; sessionid_ss=ea14a424ed960edac69e98697e5c6bb2; stream_player_status_params=%22%7B%5C%22is_auto_play%5C%22%3A0%2C%5C%22is_full_screen%5C%22%3A0%2C%5C%22is_full_webscreen%5C%22%3A0%2C%5C%22is_mute%5C%22%3A1%2C%5C%22is_speed%5C%22%3A1%2C%5C%22is_visible%5C%22%3A1%7D%22; _bd_ticket_crypt_cookie=70f62d68cf2c68fa403e7753cfc2c2a5; sid_guard=ea14a424ed960edac69e98697e5c6bb2%7C1716250943%7C5183997%7CSat%2C+20-Jul-2024+00%3A22%3A20+GMT; sid_ucp_v1=1.0.0-KDc1Njk3OWYwMWRmZGI5ZjBhYjE1ZjVmMzFkMTZjODQzZjA4ZDc0NWIKGwi32oD7zMzgBBC_0q-yBhjvMSAMOAJA8QdIBBoCbGYiIGVhMTRhNDI0ZWQ5NjBlZGFjNjllOTg2OTdlNWM2YmIy; ssid_ucp_v1=1.0.0-KDc1Njk3OWYwMWRmZGI5ZjBhYjE1ZjVmMzFkMTZjODQzZjA4ZDc0NWIKGwi32oD7zMzgBBC_0q-yBhjvMSAMOAJA8QdIBBoCbGYiIGVhMTRhNDI0ZWQ5NjBlZGFjNjllOTg2OTdlNWM2YmIy; xg_device_score=7.509219493230647; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAAVNso0MTH7oIctkEfEGuMYFewT4pTmLociM51klKtpI7pfl4i_rl6c-LCFu_tKaYS%2F1716307200000%2F1716250945201%2F1716250941820%2F0%22; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1707%2C%5C%22screen_height%5C%22%3A960%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A16%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A100%7D%22; IsDouyinActive=true; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCSVJxR0VOSHdScG05aG9ZTndBOHY0QlhMNnh4RndBUUhiVklLeFZ2amV0SlpsZzNQRUpuRU9BVHJzMldIQlZWU0R2YVE1U0ZGN21JVHdPMmpmMkd4Qlk9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoxfQ%3D%3D; passport_fe_beating_status=true; publish_badge_show_info=%220%2C0%2C0%2C1716250977623%22; home_can_add_dy_2_desktop=%221%22; odin_tt=2a38289a1b24eda5cbe77364490080e3390e3294d926953ac25974c99559c075dfa23ef10dbad6cac3044a813e1b2595; msToken=gOg65J67eekb0W3HmrYESAg4F-2-TbAQsuivA3mw6Kd4SpdeddgY-8NsdhfW39RMnLtEXH6kbhSUxOBi02F7rJoD6mubTJnqjVCpQ7qCCBnkiAK4fPGnCPmfTzax6g==",
               'referer':'https://www.douyin.com/discover?modal_id=7370874957535956275'}
    
    #3.请求网址得到数据
    res = requests.get(url,headers =headers)
    #print(res)，响应码200，重复爬取
    
    #4.提取数据（筛选数据） 从大量的数据中找到我们真正需要的数据
    JSON = res.json()
    #在JSON中的comments中，里面有若干条评论
    words = JSON['comments']
    for word in words[:101]:
        comments = word['text']
        ip = word['ip_label']
        
        id = word['user']['nickname']
        print(id,':',ip,':',comments)
        #print(f'[{昵称}]'说'[{评论的话}]')
    标尺 = JSON['cursor']
    print(标尺)
        
    
#cursor 标尺 cursor  pcursor xcursor 
#因为抖音评论是加载出来的，而不存在换页，因此在预览中找到cursor标尺，来爬取全部评论


#将评论列表打印出来
print(words.head())

# 词云图生成
#from imageio import imread
import imageio.v2 as imageio
import wordcloud
from wordcloud import ImageColorGenerator

# 导入 imageio 库中的 imread 函数，并用这个函数读取本地图片，作为词云形状图片
p = imageio.imread('D:/Jupyter/VsCode/banana.png')  # 如何你想要改变词云图的形状，可以添加

# 词云图设置
wc = wordcloud.WordCloud(
    width=1000,  # 图片的宽
    height=600,  # 图片的高
    background_color='white',  # 图片背景颜色
    font_path='D:/Jupyter/VsCode/msyh.TTF',  # 词云字体
    mask=p,  # 所使用的词云图片
    scale=15,
    # contour_width=5,
    # contour_color='red'  # 轮廓颜色
).generate(words)
# 给词云输入文字
# 词云图保存图片地址
wc.to_file('D:/Jupyter/VsCode/output5.png')
