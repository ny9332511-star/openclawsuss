#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DrissionPage 抖音自动发布脚本
使用说明：
1. 先手动启动 Chrome: google-chrome --remote-debugging-port=9222
2. 在 Chrome 中登录抖音创作者平台
3. 运行此脚本发布视频
"""

import sys
import time
sys.path.insert(0, '/root/.openclaw/workspace/venv-drission/lib/python3.12/site-packages')

from DrissionPage import ChromiumPage

class DouyinPoster:
    def __init__(self, debug_port=9222):
        self.page = ChromiumPage(debug_port)
        
    def post_video(self, video_path, title, tags=None):
        """发布视频到抖音"""
        print(f"📱 准备发布视频: {video_path}")
        
        # 打开抖音创作者平台
        self.page.get('https://creator.douyin.com/')
        time.sleep(2)
        
        # 点击上传按钮
        try:
            upload_btn = self.page.ele('text:上传视频', timeout=5)
            upload_btn.click()
            time.sleep(1)
        except:
            print("⚠️ 未找到上传按钮，可能未登录")
            return False
        
        # 上传文件
        try:
            file_input = self.page.ele('css:input[type=file]', timeout=5)
            file_input.input(video_path)
            print("✅ 文件已选择")
            time.sleep(3)  # 等待上传
        except Exception as e:
            print(f"❌ 上传失败: {e}")
            return False
        
        # 填写标题
        try:
            title_input = self.page.ele('@placeholder:添加合适的话题', timeout=5)
            title_input.input(title)
            print("✅ 标题已填写")
        except:
            print("⚠️ 未找到标题输入框")
        
        # 添加标签
        if tags:
            try:
                tag_input = self.page.ele('@placeholder:添加合适的话题', timeout=5)
                for tag in tags:
                    tag_input.input(f"#{tag}")
                    time.sleep(0.5)
                print(f"✅ 标签已添加: {tags}")
            except:
                pass
        
        print("⏳ 等待视频处理完成...")
        time.sleep(10)
        
        # 点击发布
        try:
            publish_btn = self.page.ele('text:发布', timeout=5)
            # 如需自动发布，取消下面注释
            # publish_btn.click()
            print("✅ 准备就绪，请手动确认发布")
            return True
        except:
            print("⚠️ 未找到发布按钮")
            return False

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='抖音自动发布')
    parser.add_argument('video', help='视频文件路径')
    parser.add_argument('--title', '-t', required=True, help='视频标题')
    parser.add_argument('--tags', '-g', help='标签，逗号分隔')
    
    args = parser.parse_args()
    
    tags = args.tags.split(',') if args.tags else []
    
    poster = DouyinPoster()
    poster.post_video(args.video, args.title, tags)
