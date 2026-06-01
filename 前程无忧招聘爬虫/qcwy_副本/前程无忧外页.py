# coding=gbk
# -*- coding:uft-8 -*-
# 前程无忧外页

import requests
import random
from time import sleep
from urllib import parse
import pandas as pd


def collect(key):
    global ckOut
    resLs = []
    page = 0
    while len(resLs) < 500:
        page += 1
        url = f'https://cupid.51job.com/open/noauth/hr/card/20377904?api_key=51job&timestamp=1729941862&schemeFrom=pc_searchhr_app&jobId=158954801,{parse.quote(key)},2,{page}.html'
        headers = {
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Cookie': ckOut,
            'Referer': url,
            'Host': 'search.51job.com',
            'User-Agent': ua
        }
        params = {
            'lang': 'c',
            'postchannel': '0000',
            'workyear': '99',
            'cotype': '99',
            'degreefrom': '99',
            'jobterm': '99',
            'companysize': '99',
            'ord_field': '0',
            'dibiaoid': '0',
            'line': '',
            'welfare': ''
        }
        while True:
            try:
                res = requests.get(url=url, headers=headers, params=params).json()
                break
            except:
                ckOut = input(f'取包错误: {url}: ').strip()
                headers['Cookie'] = ckOut
        for li in res['engine_jds']:
            try:
                dic = {
                    'name': li['job_name'],
                    'time': li['issuedate'],
                    'salary': li['providesalary_text'],
                    'company': li['company_name'],
                    'city': li['attribute_text'][0],
                    'experience': li['attribute_text'][1],
                    'education': li['attribute_text'][2],
                    'companytype': li['companytype_text'],
                    'companyind': li['companyind_text'],
                    'href': li['job_href']
                }
                print(dic)
                resLs.append(dic)
            except Exception as e:
                print('出错跳过: ' + str(e))
        print(f'length: {len(resLs)}')
        sleep(5 + random.random())
    df = pd.DataFrame(resLs)
    df.to_excel('外页.xlsx', encoding='utf-8', index=False)


if __name__ == '__main__':
    ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36'
    ckOut = input('初始化cookieOut: ').strip()
    k = '爬虫'
    collect(k)
