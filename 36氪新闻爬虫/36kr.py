"""
[课程内容]: JS逆向案例: Python采集某新闻咨询网站内容保存PDF https://36kr.com/information/web_news/

[环境使用]:
    Python 3.10
    Pycharm
    wkhtmltopdf (软件加木子老师领取)
[模块使用]:
    requests --> pip install requests
    execjs --> pip install pyexecjs
    json
    re
    pdfkit  --> pip install pdfkit
---------------------------------------------------------------------------------------------------
win + R 输入cmd 输入安装命令 pip install 模块名 (如果你觉得安装速度比较慢, 你可以切换国内镜像源)
先听一下歌 等一下后面进来的同学,20:05正式开始讲课 [有什么喜欢听得歌曲 也可以在公屏发一下]
相对应的安装包/安装教程/激活码/使用教程/学习资料/工具插件 可以加木子老师微信python10080
---------------------------------------------------------------------------------------------------
html_str ='''
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Document</title>
</head>
<body>
{article}
</body>
</html>
'''

案例分为两部分:
    1. 单篇新闻内容采集
    2. 批量新闻内容采集

JS逆向有一定基础:
    前提: python基础扎实 + 爬虫知识点要扎实 + 最后在逆向方面 (加密规则/如何调试/如何跟栈分析...)

"""
# 导入数据请求模块: 需要安装 pip install requests
import requests
# 导入正则表达式模块: 内置模块 不需要安装
import re
# 导入编译js代码模块: 需要安装 pip install pyexecjs
import execjs
# 导入格式化输出模块: 内置模块 不需要安装
from pprint import pprint
# 导入pdf模块
import pdfkit
"""发送请求"""
# 模拟浏览器: 使用请求头参数, 用字典接收
headers = {
    # User-Agent 用户代理, 表示浏览器/设备基本身份信息
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
}
# 请求网址: 新闻详情页
url = 'https://36kr.com/p/3006388312159110'
# 发送请求
response = requests.get(url=url, headers=headers)
"""获取数据"""
# 获取响应的文本数据
html = response.text
"""解析数据"""
# 提取标题
title = re.findall('<title data-react-helmet="true">(.*?)-36氪</title>', html)[0]
# 提取密文
Mw = re.findall('"state":"(.*?)",', html)[0]
"""把密文转成明文数据"""
# 读取js代码文件
js_file = open('36.js', encoding='utf-8').read()
# 编译js代码
js_code = execjs.compile(js_file)
# 调用js解密函数
json_data = js_code.call('GetContent', Mw)
print(title)
print(Mw)
# 字典取值, 提取新闻
summary = json_data['articleDetail']['articleDetailData']['data']['summary']
# 提取新闻内容
widgetContent = json_data['articleDetail']['articleDetailData']['data']['widgetContent']
# 字符串拼接
string = summary + widgetContent
# 前端模板
html_str ='''
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Document</title>
</head>
<body>
{article}
</body>
</html>
'''
content = html_str.format(article=string)
"""保存数据"""
html_path = 'html\\' + title + '.html'
with open(file=html_path, mode='w', encoding='utf-8') as f:
    f.write(content)
print(summary)
print(widgetContent)
# 配置软件
config = pdfkit.configuration(wkhtmltopdf=r'D:\demo\wkhtmltopdf\bin\wkhtmltopdf.exe')
# 文件路径
pdf_path = 'pdf\\' + title + '.pdf'
# 把html文件转成pdf文件
pdfkit.from_file(html_path, pdf_path, configuration=config)

