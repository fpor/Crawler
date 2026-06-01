url = 'https://www.qidian.com/chapter/1031940621/705235484/'

headers ={
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

import requests
res = requests.get(url=url,headers = headers)

#print(res.text)
#4.整理数据，解析数据，json
from lxml import etree
html = etree.HTML(res.text)#整理html数据
#print(html)

#5.获取数据
#//*[@id="reader-content"]/div[2]/div/div[2]/div/h1/text()
name = html.xpath('.//*[@id="reader-content"]/div[2]/div/div[2]/div/h1/text()')
#print(name)
#//*[@id="reader-content"]/div[2]/div/div[2]/div/div[1]

#

#//*[@id="c-705235484"]/p[1]/span[1]
#//*[@id="c-705235484"]
list_text = html.xpath('//*[@id="c-705235484"]/p[*]/span[1]/text()')
print(list_text)

#将列表数据转换成字符串
book= ''.join(name)
book= book+'/n'

#循环小说文字，拼在一起
for text in list_text:
    book = book+text+'/n'
print(book)
#
#5.语音播报
import pyttsx3
yuyin  = pyttsx3.init()#初始化语音播报系统
yuyin.say(book)
yuyin.runAndWait()
