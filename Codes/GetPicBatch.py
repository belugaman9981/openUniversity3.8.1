import urllib.request, re
from urllib import request


def getPicHtml(url):
    with request.urlopen(url) as f:
        content = f.read().decode('utf-8')
    return content