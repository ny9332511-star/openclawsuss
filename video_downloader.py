#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DrissionPage 视频下载助手 - 适用于无法直接下载的网站
"""

import sys
import time
import os
sys.path.insert(0, '/root/.openclaw/workspace/venv-drission/lib/python3.12/site-packages')

from DrissionPage import ChromiumPage

class VideoDownloader:
    def __init__(self, debug_port=9222):
        self.page = ChromiumPage(debug_port)
        
    def get_video_url(self, page_url):
        """获取视频真实地址"""
        print(f"🌐 打开页面: {page_url}")
        self.page.get(page_url)
        time.sleep(3)
        
        # 查找视频元素
        try:
            video_ele = self.page.ele('css:video', timeout=5)
            video_url = video_ele.attr('src')
            if video_url:
                print(f"✅ 找到视频地址: {video_url}")
                return video_url
        except:
            pass
        
        # 通过 JS 获取
        try:
            video_url = self.page.run_js('''
                var v = document.querySelector('video');
                return v ? v.src : null;
            ''')
            if video_url:
                print(f"✅ 找到视频地址: {video_url}")
                return video_url
        except:
            pass
        
        print("❌ 未找到视频地址")
        return None
    
    def download_with_curl(self, video_url, output_path):
        """使用 curl 下载视频"""
        print(f"📥 下载视频到: {output_path}")
        
        import subprocess
        cmd = ['curl', '-L', '-o', output_path, video_url]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ 下载完成")
            return True
        else:
            print(f"❌ 下载失败: {result.stderr}")
            return False
    
    def download_from_page(self, page_url, output_name=None):
        """从页面下载视频"""
        if not output_name:
            output_name = f"video_{int(time.time())}.mp4"
        
        video_url = self.get_video_url(page_url)
        if video_url:
            return self.download_with_curl(video_url, output_name)
        return False

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='视频下载助手')
    parser.add_argument('url', help='视频页面URL')
    parser.add_argument('-o', '--output', help='输出文件名')
    
    args = parser.parse_args()
    
    downloader = VideoDownloader()
    downloader.download_from_page(args.url, args.output)
