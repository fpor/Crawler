from DrissionPage import ChromiumPage
import json
from openpyxl import Workbook
from pypinyin import pinyin, Style

# 创建Excel工作簿
wb = Workbook()
# 选择默认的工作表
ws = wb.active

# 写入表头
ws.append([
    '职位',
    '薪资',
    '城市',
    '区域',
    '经验',
    '学历',
    '公司',
    '领域',
    '性质',
    '标签',
    '详情页',
])

# 实例化浏览器对象
dp = ChromiumPage()

# 访问网站
dp.get('https://we.51job.com/pc/search?keyword=统计&searchType=2&sortType=0&metro=')

# 构建循环翻页
for page in range(1, 51):
    print(f'正在采集第{page}页的数据内容')
    # 下滑页面
    dp.scroll.to_bottom()
    """可以通过元素面板定位数据, 获取相关的内容"""
    # .joblist-item 表示定位类名为joblist-item标签
    divs = dp.eles('css:.joblist-item')

    # for循环遍历, 提取列表里面元素
    for div in divs:
        try:
            # 提取具体职位数据
            info = div.ele('css:.joblist-item-job').attr('sensorsdata')
            # 把json字符串转成json字典
            json_data = json.loads(info)

            c_name = div.ele('css:.cname').attr('title')
            # 列表推导式
            c_info_list = [i.text for i in div.eles('css:.dc')]
            tags = ' '.join([j.text for j in div.eles('css:.tag')])
            # 字符串分割 '苏州·姑苏区' -> ['苏州', '姑苏区'] '合肥' -> ['合肥']
            AreaInfo = json_data['jobArea'].split('·')
            if len(AreaInfo) == 2:
                city = AreaInfo[0]
                area = AreaInfo[1]
            else:
                city = AreaInfo[0]
                area = '未知'

            # 函数：从 jobArea 提取城市名称并转换为拼音
            def get_city_pinyin(job_area):
                city_pinyin_list = pinyin(city, style=Style.NORMAL)
                # print(city_pinyin_list)
                # 使用列表推导和字符串拼接来合并字符串
                city_pinyin = ''.join([item[0] for item in city_pinyin_list])
                # print(city_pinyin))
                # 使用映射字典获取城市拼音
                return city_pinyin

            # 详情页
            link = f'https://jobs.51job.com/{get_city_pinyin(json_data["jobArea"])}/{json_data["jobId"]}.html'

            dit = {
                '职位': json_data['jobTitle'],
                '薪资': json_data['jobSalary'],
                '城市': city,
                '区域': area,
                '经验': json_data['jobYear'],
                '学历': json_data['jobDegree'],
                '公司': c_name,
                '领域': c_info_list[0],
                '性质': c_info_list[1],
                '标签': tags,
                '详情页': link,
            }
            # 写入数据
            ws.append([
                dit['职位'],
                dit['薪资'],
                dit['城市'],
                dit['区域'],
                dit['经验'],
                dit['学历'],
                dit['公司'],
                dit['领域'],
                dit['性质'],
                dit['标签'],
                dit['详情页'],
            ])
            print(dit)
        except Exception as e:
            print(e)
    # 点击下一页按钮
    dp.ele('css:.btn-next').click()

# 保存工作簿为Excel文件
wb.save("data.xlsx")