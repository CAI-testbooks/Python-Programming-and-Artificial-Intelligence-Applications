import os
import json
import html
import requests
import urllib.parse
from bs4 import BeautifulSoup

def download_snow_images(num_images=50, save_dir='snow_images'):
    # 创建保存图片的目录
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
    # Bing 图片搜索的 URL
    search_term = 'snow street real-world person auto-driven'
    query = urllib.parse.quote(search_term)
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                              "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
    # 下载图片（翻页）
    count = 0
    first = 1
    while count < num_images:
        url = f'https://www.bing.com/images/search?q={query}&first={first}&mkt=en-US'
        response = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(response.text, 'html.parser')
        # 查找所有图片结果项
        a_tags = soup.find_all('a', class_='iusc')
        if not a_tags:
            break
        for a in a_tags:
            if count >= num_images:
                break
            try:
                img_url = json.loads(html.unescape(a['m']))['murl']
                img_resp = requests.get(img_url, headers=headers, timeout=15)
                if img_resp.headers.get('Content-Type', '').startswith('image/'):
                    ext = img_resp.headers['Content-Type'].split('/')[1].split(';')[0]
                    with open(os.path.join(save_dir, f'snow_image_{count + 1}.{ext}'), 'wb') as handler:
                        handler.write(img_resp.content)
                    print(f'Downloaded image {count + 1} ')
                    count += 1
            except Exception as e:
                print(f'Error downloading image: {e}')
        first += 35
    print(f'Downloaded {count} images to {save_dir}')

# 调用函数下载50张雪天图片
download_snow_images(50)