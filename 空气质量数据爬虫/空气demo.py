"""
[课程内容]: Python实现JS逆向解密采集网站数据 https://www.aqistudy.cn/historydata/daydata.php?city=%E5%8C%97%E4%BA%AC&month=201510

[授课老师]: 青灯教育-自游 [上课时间]: 20:05 可以点歌 可以问问题

[环境使用]:
    Python 3.10
    Pycharm
    nodejs
[模块使用]:
    import requests --> pip install requests
    import execjs --> pip install pyexecjs
    import json
---------------------------------------------------------------------------------------------------
win + R 输入cmd 输入安装命令 pip install 模块名 (如果你觉得安装速度比较慢, 你可以切换国内镜像源)
先听一下歌 等一下后面进来的同学,20:05正式开始讲课 [有什么喜欢听得歌曲 也可以在公屏发一下]
相对应的安装包/安装教程/激活码/使用教程/学习资料/工具插件 可以加木子老师微信 python10080

"""

from functools import partial
import subprocess
subprocess.Popen = partial(subprocess.Popen, encoding='utf-8')
# 导入编译js代码文件模块
import execjs
# 导入数据请求模块
import requests
# 导入格式化输出模块
from pprint import pprint
# 导入数据处理模块
import pandas as pd
# 导入文件操作模块
import os
"""获取加密参数"""
# 读取js代码文件
js_file = open('data.js', encoding='utf-8').read()
# 编译js代码文件
js_code = execjs.compile(js_file)
city = input('请输入你要采集城市数据: ')
"""自动创建文件夹"""
path = f'{city}\\'
if not os.path.exists(path):
    os.makedirs(path)
for year in range(2014, 2024):
    print(f'正在采集{year}年')
    for m in range(1, 13):
        print(f'{m}月的数据内容')
        if m < 10:
            month = '0' + str(m)
        else:
            month = str(m)
        # 调用js加密函数
        m0fhOhhGL = 'GETDAYDATA'
        oNLhNQ = {
            "city": city,
            "month": f"{year}{month}"
        }
        hA4Nse2cT = js_code.call('GetData', m0fhOhhGL, oNLhNQ)
        """发送请求:　模拟浏览器对于url地址发送请求"""
        # 模拟浏览器: 请求头参数内容, 用字典接收
        headers = {
            # User-Agent 用户代理, 表示浏览器基本身份信息
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36'
        }
        # url地址
        url = 'https://www.aqistudy.cn/historydata/api/historyapi.php'
        # 请求参数
        data = {
            'hA4Nse2cT': hA4Nse2cT
        }
        # 发送请求
        response = requests.post(url=url, data=data, headers=headers)
        """获取数据"""
        # 获取响应的文本数据
        text = response.text
        """对于密文数据进行解密"""
        json_data = js_code.call('dxvERkeEvHbS', text)

        # 根据字典取值, 提取空气质量数据
        items = json_data['result']['data']['items']
        """保存数据"""
        # 数据转换
        df = pd.DataFrame(items)
        # 保存Excel表格数据
        df.to_excel(path + f'{city}-{year}{month}.xlsx', index=False)
        print(items)



