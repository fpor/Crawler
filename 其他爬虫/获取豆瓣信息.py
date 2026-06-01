'''1.打开目标网站
2.复制浏览器地址
3.回车发送请求
4.获取返回数据 == 整理数据
5.提取需要数据
6.保存数据，想要的文件格式
'''

'''
响应状态码
200 成功
301 跳转
404 文件不存在
403 无权限访问
502 服务器错误
'''

import csv
with open('豆瓣信息.csv', mode='a', encoding='utf-8', newline='') as f:
    cs = csv.DictWriter(f, fieldnames=['电影名称', '导演', '评价数', '简介', '引言'])
    cs.writeheader()


for page in range(0,249,25):

    # 打开目标网站
    url = f'https://movie.douban.com/top250?start={page}&filter='#变量赋值
    #print(url)
    headers = {
    'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    import requests#请求库
    response = requests.get(url = url,headers = headers)#通过浏览器 向目标网站地址发送请求，获取数据
    print(response.status_code)

    #获取返回数据 ==整理数据 lxml re

    import parsel
    #在html页面查询需要的数据，pip install parsel
    #通过查询模块 ==》
    se = parsel.Selector(response.text)

    list = se.xpath('//ol[@class="grid_view"]/li')


    #class ="rating_num" property="v:average" > 9.7 < / span >
    for i in list:
        电影名称 = i.xpath('.//div[@class="hd"]/a/span[1]/text()').get()
        导演 = i.xpath('.//div[@class="bd"]/p[1]/text（）').get().strip()  #删除空格之后的部分，保留先要的部分
        评价数 = i.xpath('.//div[@class="star"]/span[4]/text()').get()
        简介 = i.xpath('.//div[@class="bd"]/p[2]/span/text()').get()
        引言 = i.xpath('.//div[@class="quote"])/span/text()').get()



    with open('豆瓣信息.csv',mode ='a',encoding='utf-8',newline ='') as f:
        cs.writer(f)
        cs.writerow(['电影名称','导演','评价数','简介','引言'])


    print('------下载成功------')