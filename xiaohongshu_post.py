#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DrissionPage 小红书自动发布脚本
"""

import sys
import time
sys.path.insert(0, '/root/.openclaw/workspace/venv-drission/lib/python3.12/site-packages')

from DrissionPage import ChromiumPage

class XiaohongshuPoster:
    def __init__(self, debug_port=9222):
        self.page = ChromiumPage(debug_port)
        
    def post_note(self, title, content, image_paths=None):
        """发布图文笔记"""
        print(f"📕 准备发布小红书笔记: {title}")
        
        # 打开小红书创作平台
        self.page.get('https://creator.xiaohongshu.com/')
        time.sleep(2)
        
        # 点击发布
        try:
            publish_btn = self.page.ele('text:发布笔记', timeout=5)
            publish_btn.click()
            time.sleep(1)
        except:
            print("⚠️ 未找到发布按钮，可能未登录")
            return False
        
        # 上传图片
        if image_paths:
            try:
                file_input = self.page.ele('css:input[type=file]', timeout=5)
                file_input.input('\n'.join(image_paths))
                print(f"✅ 已上传 {len(image_paths)} 张图片")
                time.sleep(2)
            except Exception as e:
                print(f"⚠️ 上传图片失败: {e}")
        
        # 填写标题
        try:
            title_input = self.page.ele('@placeholder:填写标题', timeout=5)
            title_input.input(title)
            print("✅ 标题已填写")
        except:
            print("⚠️ 未找到标题输入框")
        
        # 填写内容
        try:
            content_input = self.page.ele('@placeholder:填写正文', timeout=5)
            content_input.input(content)
            print("✅ 内容已填写")
        except:
            print("⚠️ 未找到内容输入框")
        
        print("✅ 准备就绪，请手动确认发布")
        return True
    
    def post_video(self, video_path, title, desc=None):
        """发布视频"""
        print(f"📕 准备发布视频: {title}")
        
        self.page.get('https://creator.xiaohongshu.com/')
        time.sleep(2)
        
        # 切换到视频发布
        try:
            video_tab = self.page.ele('text:发布视频', timeout=5)
            video_tab.click()
            time.sleep(1)
        except:
            print("⚠️ 未找到视频发布选项")
            return False
        
        # 上传视频
        try:
            file_input = self.page.ele('css:input[type=file]', timeout=5)
            file_input.input(video_path)
            print("✅ 视频已上传")
            time.sleep(5)  # 等待处理
        except Exception as e:
            print(f"❌ 上传失败: {e}")
            return False
        
        # 填写标题
        try:
            title_input = self.page.ele('@placeholder:填写标题', timeout=5)
            title_input.input(title)
            print("✅ 标题已填写")
        except:
            pass
        
        print("✅ 准备就绪，请手动确认发布")
        return True

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='小红书自动发布')
    parser.add_argument('--title', '-t', required=True, help='标题')
    parser.add_argument('--content', '-c', help='内容')
    parser.add_argument('--video', '-v', help='视频文件路径')
    parser.add_argument('--images', '-i', help='图片路径，逗号分隔')
    
    args = parser.parse_args()
    
    poster = XiaohongshuPoster()
    
    if args.video:
        poster.post_video(args.video, args.title, args.content)
    else:
        images = args.images.split(',') if args.images else []
        poster.post_note(args.title, args.content or "", images)
