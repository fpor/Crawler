# coding=gbk
# -*- coding:uft-8 -*-
# 前程无忧内页

import random
from time import sleep
from lxml import etree
import pandas as pd
from selenium.webdriver import ChromeOptions
from selenium import webdriver


def collect():
    options = ChromeOptions()
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    driver = webdriver.Chrome(executable_path='C:/Program Files/Google\Chrome/Application/chromedriver.exe', options=options)
    js = open('stealth.min.js').read()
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
                except:
                    input(f'出现滑块: {url}: ')
            tree = etree.HTML(res)
            content = '\n'.join(tree.xpath('//div[@class="bmsg job_msg inbox"]//text()')).strip()
            print(content)
            print('-' * 100)
            dic['info'] = content
            resLsPlus.append(dic)
            sleep(5 + random.random())
        df = pd.DataFrame(resLsPlus)
        df.to_excel('前程无忧.xls', encoding='utf-8', index=False)
    driver.quit()


if __name__ == '__main__':
    collect()
