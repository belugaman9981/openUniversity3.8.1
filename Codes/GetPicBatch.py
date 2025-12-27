import urllib.request, re
from urllib import request


def getPicHtml(url):
    with request.urlopen(url) as f:
        content = f.read()
        print(content)
        
        for k, v in f.getheaders():
            print('%s: %s' % (k, v))
        
        
if __name__ == '__main__':
    url = "https://tieba.baidu.com/p/2555125530?pn=1"
    getPicHtml(url)
    