from lxml import etree
import requests

url = 'https://www.inspur.com/lcjtww/445068/445237/index.html'
response = requests.get(url)
# 指定编码格式，可根据实际情况修改
response.encoding = response.apparent_encoding
html = response.text 

tree = etree.HTML(html)

# 使用XPath提取数据
# 例如提取新闻标题
news_titles = tree.xpath('//h4/text()')  # 根据实际XPath表达式修改
for title in news_titles:
    print(title)