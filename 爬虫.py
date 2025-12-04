import requests
a=input('请输入你想要查找的单词：')
url=f'https://fanyi.baidu.com/sug'
dat={
    'kw':a
}
resp=requests.post(url,data=dat)
print(resp.json())