import scrapy
from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor
from scrapy.exceptions import CloseSpider

class JobItem(scrapy.Item):
    title = scrapy.Field()
    company = scrapy.Field()
    location = scrapy.Field()
    salary = scrapy.Field()
    description = scrapy.Field()

class JobSpider(CrawlSpider):
    name = '51job'
    allowed_domains = ['51job.com']
    start_urls = [
        'https://search.51job.com/list/000000,000000,0000,00,9,99,机械,2,1.html'
    ]
    handle_httpstatus_list = [302]
    custom_settings = {
        'DOWNLOAD_DELAY': 1,  # 每次请求间隔1秒
        'CONCURRENT_REQUESTS_PER_DOMAIN': 1  # 每个域名同时最多1个请求
    }

    rules = (
        Rule(LinkExtractor(allow=r'list/000000,000000,0000,00,9,99,统计,2,\d+.html'), callback='parse_item', follow=True),
    )

    def start_requests(self):
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
            'Accept-Language': 'en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7',
            'Referer': 'https://www.51job.com/'
        }
        for url in self.start_urls:
            yield scrapy.Request(url, headers=headers, dont_filter=True)

    def parse_start_url(self, response):
        return self.parse_item(response)

    def parse_item(self, response):
        if response.status == 302:
            redirect_url = response.headers.get('Location').decode('utf-8')
            self.logger.info(f'Redirected to {redirect_url}')
            yield scrapy.Request(redirect_url, callback=self.parse_item, dont_filter=True)
        else:
            for job in response.css('div.job-list ul li'):
                item = JobItem()
                item['title'] = job.css('div.p_top a::attr(title)').get()
                item['company'] = job.css('div.p_top a::attr(title)').get()
                item['location'] = job.css('span.dq::text').get()
                item['salary'] = job.css('span.salary::text').get()
                item['description'] = job.css('div.job_title::text').get()
                yield item

            # 提取下一页链接
            next_page = response.css('a.next::attr(href)').get()
            if next_page:
                yield response.follow(next_page, self.parse_item)

    def parse(self, response):
        if response.status == 302:
            redirect_url = response.headers.get('Location').decode('utf-8')
            self.logger.info(f'Redirected to {redirect_url}')
            yield scrapy.Request(redirect_url, callback=self.parse, dont_filter=True)
        else:
            # 解析逻辑
            for job in response.css('div.job-list ul li'):
                item = JobItem()
                item['title'] = job.css('div.p_top a::attr(title)').get()
                item['company'] = job.css('div.p_top a::attr(title)').get()
                item['location'] = job.css('span.dq::text').get()
                item['salary'] = job.css('span.salary::text').get()
                item['description'] = job.css('div.job_title::text').get()
                yield item

            # 提取下一页链接
            next_page = response.css('a.next::attr(href)').get()
            if next_page:
                yield response.follow(next_page, self.parse)
