# coding=gbk
# -*- coding: utf-8 -*-
# 前程无忧内页

import random
from time import sleep
from lxml import etree
import pandas as pd
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import Chrome


def collect():
    options = Options()
    options.add_experimental_option('excludeSwitches', ['enable-automation'])

    # 使用 Service 指定 ChromeDriver 的路径
    service = Service('chromedriver.exe')  # 注意路径中的斜杠和文件名
    driver = Chrome(service=service, options=options)

    js = open('stealth.min.js', encoding='utf-8').read()  # 确保以正确的编码读取 JS 文件
    driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {'source': js})

    resLs = pd.read_excel('data.xlsx', engine='openpyxl').to_dict(orient='records')
    resLsPlus = []
    i = 1
    for dic in resLs:
        print(f'正在爬取第{i}条>>>')
        i += 1
        url = dic['详情页']
        if 'jobs.51job.com' in url:
            while True:
                try:
                    driver.get(url)
                    res = driver.page_source
                    if '职位信息' not in res:
                        raise Exception('no data')
                    break
                except Exception as e:
                    print(f'出现异常: {e}, URL: {url}')
                    input(f'出现滑块或其他问题: {url}: ')

            tree = etree.HTML(res)
            content = '\n'.join(tree.xpath('//div[@class="bmsg job_msg inbox"]//text()')).strip()
            print(content)
            print('-' * 100)
            dic['info'] = content
            resLsPlus.append(dic)
            sleep(5 + random.random())

            # 注意：这里不应该在循环中多次写入 Excel 文件，应该在循环结束后一次性写入
        # df = pd.DataFrame(resLsPlus)
        # df.to_excel('前程无忧.xls', encoding='utf-8', index=False)

    # 将结果写入 Excel 文件（移动到循环外部）
    df = pd.DataFrame(resLsPlus)
    df.to_excel('前程无忧.xlsx', index=False, engine='openpyxl')  # 推荐使用 .xlsx 扩展名

    driver.quit()


if __name__ == '__main__':
    collect()