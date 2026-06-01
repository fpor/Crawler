# coding=gbk
# -*- coding: utf-8 -*-
# 爬取网页

import random
from time import sleep
from lxml import etree
import pandas as pd
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def switch_ip():
    # 在这里实现切换IP的逻辑
    print("切换IP...")
    # 示例：调用某个API或脚本来切换IP
    # switch_ip_command = "your_switch_ip_command"
    # os.system(switch_ip_command)
    sleep(5)  # 模拟切换IP的时间


def collect():
    options = Options()
    options.add_experimental_option('excludeSwitches', ['enable-automation'])

    # 使用 Service 指定 ChromeDriver 路径
    service = Service('chromedriver.exe')  # 注意路径中的具体文件名
    driver = Chrome(service=service, options=options)

    js = open('stealth.min.js').read()  # 确保路径正确读取 JS 文件
    driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {'source': js})

    resLs = pd.read_excel('data.xlsx', engine='openpyxl').to_dict(orient='records')
    resLsPlus = []
    i = 1
    for dic in resLs:
        print(f'正在获取第{i}条>>>')
        i += 1
        url = dic['详情页']
        if 'jobs.51job.com' in url:
            max_retries = 3  # 最大重试次数
            retries = 0
            while retries < max_retries:
                try:
                    driver.get(url)
                    # 等待页面加载完成，直到找到包含职位信息的元素
                    WebDriverWait(driver, 10).until(
                        EC.presence_of_element_located((By.XPATH, '//div[@class="bmsg job_msg inbox"]'))
                    )
                    res = driver.page_source
                    if '职位信息' not in res:
                        if '暂停招聘' in res:
                            print('岗位已暂停招聘，跳过此页面')
                            break
                        else:
                            raise Exception('职位信息不存在')
                    tree = etree.HTML(res)
                    content = '\n'.join(tree.xpath('//div[@class="bmsg job_msg inbox"]//text()')).strip()
                    print(content)
                    print('-' * 100)
                    dic['info'] = content
                    resLsPlus.append(dic)
                    sleep(5 + random.random())
                    break
                except Exception as e:
                    print(f'发生错误: {e}')
                    if '暂停招聘' in str(e):
                        print('岗位已暂停招聘，跳过此页面')
                        break
                    else:
                        print(f'等待10秒并切换IP，重试次数: {retries + 1}/{max_retries}...')
                        sleep(10)
                        switch_ip()
                        retries += 1
            else:
                print(f'达到最大重试次数，跳过此页面: {url}')
        df = pd.DataFrame(resLsPlus)
        df.to_excel('爬取结果.xls', encoding='utf-8', index=False)
    driver.quit()


if __name__ == '__main__':
    collect()