import requests

# 第一批数据
# cursor:0
# 观察往后的标尺cursor是多少


cursor = 0
while True:
    # 1.找到网址，需要的数据的入口
    url = 'https://www.douyin.com/aweme/v1/web/comment/list/?device_platform=webapp&aid=6383&channel=channel_pc_web&aweme_id=7349372841713765642&cursor=0&count=20&item_type=0&insert_ids=&whale_cut_token=&cut_version=1&rcFT=&pc_client_type=1&version_code=170400&version_name=17.4.0&cookie_enabled=true&screen_width=1536&screen_height=864&browser_language=zh-CN&browser_platform=Win32&browser_name=Chrome&browser_version=122.0.0.0&browser_online=true&engine_name=Blink&engine_version=122.0.0.0&os_name=Windows&os_version=10&cpu_core_num=12&device_memory=8&platform=PC&downlink=10&effective_type=4g&round_trip_time=50&webid=7350257481761015333&msToken=42m4WCwR5As60YXZWvMbkj2iJmA-IW0HfdRzLprVUIEjWahp44N91_lb46c4ClOvspWmMA61ygUesjXiN8VYyqvzjRntEQ5Y30yu8OM4GddOeMb-UGiax5v5hE48zgY=&X-Bogus=DFSzswVuEzTANCPSt-Ii7ZVIVi5j'

    # 2.伪装爬虫，应对网站的检查
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
        'cookie': 'xgplayer_user_id=236163169559; __ac_signature=_02B4Z6wo00f01RoY4sgAAIDDlDDIY5WK--kaOOZAACP2X1E9y4dcMZ0ETzwQxSFAqcwu7CuECXn1Q2co01GMmSVl7SPwTZcOLWZu8ol6Sqd1s0mOWBv4ElGD.SXA3ln-T6BVRXFJa049mSJ63d; ttwid=1%7C3jA4jyvAL-ex401SKf4c4qsvsr5lwY5cUntBar8dRBo%7C1711365194%7C9b9bbbd92fea7b75a355590ac2b9017e2e9accfa947ca1757c8a6c9baec0872f; dy_swidth=1536; dy_sheight=864; strategyABtestKey=%221711365196.552%22; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Atrue%2C%22volume%22%3A0.5%7D; passport_csrf_token=34a37f437d97103c6d80846539b2567d; passport_csrf_token_default=34a37f437d97103c6d80846539b2567d; FORCE_LOGIN=%7B%22videoConsumedRemainSeconds%22%3A180%7D; bd_ticket_guard_client_web_domain=2; douyin.com; device_web_cpu_core=12; device_web_memory_size=8; architecture=amd64; csrf_session_id=d93dd12237bc378f11abaffa089ffcad; passport_assist_user=CkF0aORcMtA-OpTejhz68J0ges7RJHUjwdAAyM0W6F6PulToRouPVPGPqNQ1pd0Kzg2Lc0R_ry_U96M11xCautdE9hpKCjywlBGs9zczcAhBx_i3WjNtkwR0VNRzUEL7dC2ab7_uUQIVwTjTKwkbf3RJGorFJa2dQZ2ELE4Xz6p3zDMQ1PHMDRiJr9ZUIAEiAQMuvYvZ; n_mh=TzaxQQO0D0kxzMcg31rw9FexTxQbnqoXlGOOnbbDHBc; sso_uid_tt=d93f407f5200b62c654f7e05bbd553fb; sso_uid_tt_ss=d93f407f5200b62c654f7e05bbd553fb; toutiao_sso_user=4bd60a61b1063cf0ef78250b23e8cfef; toutiao_sso_user_ss=4bd60a61b1063cf0ef78250b23e8cfef; sid_ucp_sso_v1=1.0.0-KGU0OWY2MmEwNWM4YjkxMGEzYmNkYmUwYzAxNDNhNjZiMWIxZGMxNWMKHwi32oD7zMzgBBDvwoWwBhjvMSAMMMXss6IGOAZA9AcaAmxmIiA0YmQ2MGE2MWIxMDYzY2YwZWY3ODI1MGIyM2U4Y2ZlZg; ssid_ucp_sso_v1=1.0.0-KGU0OWY2MmEwNWM4YjkxMGEzYmNkYmUwYzAxNDNhNjZiMWIxZGMxNWMKHwi32oD7zMzgBBDvwoWwBhjvMSAMMMXss6IGOAZA9AcaAmxmIiA0YmQ2MGE2MWIxMDYzY2YwZWY3ODI1MGIyM2U4Y2ZlZg; passport_auth_status=87ce6c74e4fcf51ad4ea089541f28779%2C; passport_auth_status_ss=87ce6c74e4fcf51ad4ea089541f28779%2C; uid_tt=b247fcf640d3050f73ca91dbd6639176; uid_tt_ss=b247fcf640d3050f73ca91dbd6639176; sid_tt=bd03addaf84a1df45eff3b880014808d; sessionid=bd03addaf84a1df45eff3b880014808d; sessionid_ss=bd03addaf84a1df45eff3b880014808d; __ac_nonce=066016171005fd83619a8; s_v_web_id=verify_lu6vfox3_fab1a91f_e47e_2ea8_af95_9abcf82cc7ba; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1536%2C%5C%22screen_height%5C%22%3A864%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A12%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A50%7D%22; LOGIN_STATUS=1; store-region=cn-ah; store-region-src=uid; _bd_ticket_crypt_doamin=2; _bd_ticket_crypt_cookie=f51deb1ffa1380fdefe47ef20abf105e; __security_server_data_status=1; sid_guard=bd03addaf84a1df45eff3b880014808d%7C1711366525%7C5183989%7CFri%2C+24-May-2024+11%3A35%3A14+GMT; sid_ucp_v1=1.0.0-KDAzNTZjMjkzZGIzYzljNDdjN2IwZmYxYWRiNzk1MjRkZDZhMGJiMjIKGwi32oD7zMzgBBD9woWwBhjvMSAMOAZA9AdIBBoCbGYiIGJkMDNhZGRhZjg0YTFkZjQ1ZWZmM2I4ODAwMTQ4MDhk; ssid_ucp_v1=1.0.0-KDAzNTZjMjkzZGIzYzljNDdjN2IwZmYxYWRiNzk1MjRkZDZhMGJiMjIKGwi32oD7zMzgBBD9woWwBhjvMSAMOAZA9AdIBBoCbGYiIGJkMDNhZGRhZjg0YTFkZjQ1ZWZmM2I4ODAwMTQ4MDhk; publish_badge_show_info=%220%2C0%2C0%2C1711366525391%22; odin_tt=93cadbd7600de07c38a2116ab3b824952bd854909495ec0fcb885af5fc6c89cbc6d2275dba6988fe76e5d7ce4d0e7889; tt_scid=SZp4c6wDNMeLFqBRwFVjWAghBO-FWTbPBGGVNFucs7lSMvFfyIVoES9U89bON6Ne3276; download_guide=%223%2F20240325%2F1%22; pwa2=%220%7C0%7C2%7C1%22; IsDouyinActive=true; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCTVo4YVl4MENTWFZpUTRUeWE2NWszSURaa3F0T1dxZ3M1QnUxc1VXQVVBYnAweTRvNVZ4OCtaZGJHQlpkUEE4QitHNVZWNGFJUTVLOWJlbnRrQjgvdmM9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoxfQ%3D%3D; passport_fe_beating_status=true; home_can_add_dy_2_desktop=%221%22; xg_device_score=7.802204888412783; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAAVNso0MTH7oIctkEfEGuMYFewT4pTmLociM51klKtpI7pfl4i_rl6c-LCFu_tKaYS%2F1711382400000%2F0%2F0%2F1711368249061%22; FOLLOW_NUMBER_YELLOW_POINT_INFO=%22MS4wLjABAAAAVNso0MTH7oIctkEfEGuMYFewT4pTmLociM51klKtpI7pfl4i_rl6c-LCFu_tKaYS%2F1711382400000%2F0%2F0%2F1711368849062%22; msToken=nMQJJYy7QXjJlmwTdAh5AfcmgxoHa16kqXQOzaF_6M_zo4aYz59nQ4QirS3FPbMLDB_IP1mHemnO_BLWa2C6DO4BjdeQXm-GJvsGqpJ6GNzGIfWxV7DK48zirdsUMVw=; stream_player_status_params=%22%7B%5C%22is_auto_play%5C%22%3A0%2C%5C%22is_full_screen%5C%22%3A0%2C%5C%22is_full_webscreen%5C%22%3A0%2C%5C%22is_mute%5C%22%3A1%2C%5C%22is_speed%5C%22%3A1%2C%5C%22is_visible%5C%22%3A1%7D%22; msToken=42m4WCwR5As60YXZWvMbkj2iJmA-IW0HfdRzLprVUIEjWahp44N91_lb46c4ClOvspWmMA61ygUesjXiN8VYyqvzjRntEQ5Y30yu8OM4GddOeMb-UGiax5v5hE48zgY=',
        'referer': 'https://www.douyin.com/?recommend=1'}

    # 3.请求网址得到数据
    res = requests.get(url, headers=headers)
    # print(res)，响应码200，重复爬取

    # 4.提取数据（筛选数据） 从大量的数据中找到我们真正需要的数据
    JSON = res.json()
    # 在JSON中的comments中，里面有若干条评论
    words = JSON['comments']
    for word in words[:101]:
        comments = word['text']
        ip = word['ip_label']

        id = word['user']['nickname']
        print(id, ':', ip, ':', comments)
        # print(f'[{昵称}]'说'[{评论的话}]')
    标尺 = JSON['cursor']
    print(标尺)

# cursor 标尺 cursor  pcursor xcursor
# 因为抖音评论是加载出来的，而不存在换页，因此在预览中找到cursor标尺，来爬取全部评论


# 将评论列表打印出来
print(words.head())

