from DrissionPage import ChromiumPage
import json
#from openpyxl import Workbook
from pypinyin import pinyin, Style

# 实例化浏览器对象
dp = ChromiumPage()

# 访问网站
dp.get('https://we.51job.com/pc/search?keyword=统计&searchType=2&sortType=0&metro=')

# .joblist-item 表示定位类名为joblist-item标签
divs = dp.eles('css:.joblist-item')
#print(divs)

# 函数：从 jobArea 提取城市名称并转换为拼音
def get_city_pinyin(job_area):
    # 字符串分割 '苏州·姑苏区' -> ['苏州', '姑苏区'] '合肥' -> ['合肥']
    AreaInfo = json_data['jobArea'].split('·')
    if len(AreaInfo) == 2:
        city = AreaInfo[0]
        area = AreaInfo[1]
    else:
        city = AreaInfo[0]
        area = '未知'
    city_pinyin_list = pinyin(city, style=Style.NORMAL)
    #print(city_pinyin_list)
    # 使用列表推导和字符串拼接来合并字符串
    city_pinyin = ''.join([item[0] for item in city_pinyin_list])
    #print(city_pinyin))
    # 使用映射字典获取城市拼音
    return city_pinyin

# for 遍历循环，提取列表中元素
for div in divs:
    #提取职位数据
    info = div.ele("css:.joblist-item-job").attr('sensorsdata')
    #把json字符串转换成json字典
    json_data = json.loads(info)
    print(json_data)
    #print(json_data)
    c_name = div.ele('css:.cname').attr('title')
    # 列表推导式
    c_info_list = [i.text for i in div.eles('css:.dc')]
    tags = ' '.join([j.text for j in div.eles('css:.tag')])
    # 字符串分割 '苏州·姑苏区' -> ['苏州', '姑苏区'] '合肥' -> ['合肥']
    print(get_city_pinyin(json_data["jobArea"]))
