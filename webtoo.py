import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import socket
import requests
import ssl
import time
from datetime import datetime
import urllib.parse
import webbrowser
import subprocess
import platform
import json
import sys
import os
import ctypes
import zipfile
import hashlib
import base64
from collections import defaultdict
import html
import uuid
import itertools
import select
from PIL import Image, ImageTk
import io
import re

# 禁用SSL警告
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 启用DPI感知
if platform.system() == "Windows":
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass


class WebToolV6:
    # 常量定义
    COLORS = {
        "bg": "#0a0a0a",
        "bg_light": "#1a1a1a",
        "bg_lighter": "#2a2a2a",
        "fg": "#00ffcc",
        "accent": "#007acc",
        "accent_dark": "#005a8c",
        "error": "#ff5555",
        "warning": "#ff9900",
        "success": "#00ff99",
        "info": "#00ccff",
        "dns": "#66ccff",
        "tcp": "#00ccff",
        "udp": "#ff9966",
        "http": "#00ff99",
        "https": "#ffcc00",
        "ssl": "#ffcc00",
        "wol": "#cc66ff",
        "ping": "#66ff66",
        "trace": "#ff66ff",
        "send": "#00ccff",
        "receive": "#00ff99",
        "text_bg": "#1a1a1a",
        "status_bg": "#1a1a1a",
        "border": "#333333",
        "button_hover": "#3a3a3a"
    }
    
    LOG_COLORS = {
        "INFO": COLORS["info"],
        "DNS": COLORS["dns"],
        "ERROR": COLORS["error"],
        "WARNING": COLORS["warning"],
        "TCP": COLORS["tcp"],
        "UDP": COLORS["udp"],
        "HTTP": COLORS["http"],
        "HTTPS": COLORS["https"],
        "SSL": COLORS["ssl"],
        "WOL": COLORS["wol"],
        "PING": COLORS["ping"],
        "TRACE": COLORS["trace"],
        "发送": COLORS["send"],
        "接收": COLORS["receive"],
        "SUCCESS": COLORS["success"],
        "SERVER": "#ff66cc"  # 服务器信息特殊颜色
    }
    
    COMMON_PORTS = [
        21, 22, 23, 25, 53, 80, 110, 143, 
        443, 465, 587, 993, 995, 3306, 3389, 
        8080, 8443
    ]
    
    EXPORT_FORMATS = {
        "txt": ("📄 导出为 TXT", "TXT"),
        "html": ("🌐 导出为 HTML", "HTML"),
        "zip": ("📦 导出为 ZIP", "ZIP"),
        "wtl": ("🔐 导出为 WTL (加密)", "WTL"),
        "webtool": ("🔐 导出为 WEBTOOL (加密)", "WEBTOOL")
    }
    
    # 服务器信息数据库（可无限扩展）
    SERVER_DATABASE = {
        "volc-dcdn": {
            "logo_url": "https://lf3-static.bytednsdoc.com/obj/eden-cn/shayvw_lmjsvc/ljhwZthlaukjlkulzlp/logo-theme-light.svg",
            "name": "Volcengine DCDN",
            "versions": ["DCDN"],
            "website": "https://www.volcengine.com",
            "download": "https://www.volcengine.com",
            "description": "火山引擎提供的全站加速服务，它基于动态内容交付网络技术，旨在同时优化网站或应用中的静态资源和动态API请求的访问速度。",
            "color": "#ff6600"
        },
        "Tengine": {
            "logo_url": "https://ts1.tc.mm.bing.net/th/id/R-C.41394f9b4d39d0baabe90d1294b68b70?rik=KEUosjbwon0ATA&riu=http%3a%2f%2ftengine.taobao.org%2fimages%2flogo.png&ehk=cVmAueogeldbb4A3y4gYqQlgCYvhCAoxBp%2fs5WuVNR0%3d&risl=&pid=ImgRaw&r=0",
            "name": "Tengine",
            "versions": ["2.4.1", "2.4.0", "2.3.4"],
            "website": "https://tengine.taobao.org/",
            "download": "https://tengine.taobao.org/download.html",
            "description": "由淘宝网开发和维护的高性能Web服务器，基于Nginx，增加了多项功能和优化。",
            "color": "#f60"
        },
        "Apache": {
            "logo_url": "https://apache.org/images/asflogo_horizontal_color.svg",
            "name": "Apache HTTP Server",
            "versions": ["2.4", "2.2", "2.0"],
            "website": "https://apache.org/projects/",
            "download": "https://projects.apache.org/releases.html",
            "description": "Apache 一个开源的、跨平台的网页服务器软件，由Apache软件基金会开发和维护。互联网历史上最著名的开源项目之一",
            "color": "#d22128"
        },
        "nginx": {
            "logo_url": "https://nginx.org/img/nginx_logo.svg",
            "name": "Nginx",
            "versions": ["1.25", "1.23", "1.21"],
            "website": "https://nginx.org/",
            "download": "https://nginx.org/en/download.html",
            "description": "高性能的HTTP和反向代理服务器，以高并发、低内存占用著称。",
            "color": "#009639"
        },
        "Microsoft-IIS": {
            "logo_url": "https://uhf.microsoft.com/images/microsoft/RE1Mu3b.png",
            "name": "Microsoft Internet Information Services",
            "versions": ["10.0", "8.5", "7.5"],
            "website": "https://www.iis.net/",
            "download": "https://www.iis.net/downloads",
            "description": "微软的Web服务器，集成在Windows Server中，支持ASP.NET。",
            "color": "#00a4ef"
        },
        "Ubuntu": {
            "logo_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9e/UbuntuCoF.svg/128px-UbuntuCoF.svg.png",
            "name": "Ubuntu Server",
            "versions": ["22.04", "20.04", "18.04"],
            "website": "https://ubuntu.com/server",
            "download": "https://ubuntu.com/download/server",
            "description": "基于Debian的开源Linux发行版，广泛用于服务器环境。",
            "color": "#e95420"
        },
        "CentOS": {
            "logo_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/bf/CentOS_logo.svg/128px-CentOS_logo.svg.png",
            "name": "CentOS",
            "versions": ["Stream 9", "Stream 8", "7"],
            "website": "https://www.centos.org/",
            "download": "https://www.centos.org/download/",
            "description": "基于RHEL的企业级Linux发行版，以稳定性和安全性著称。",
            "color": "#932279"
        },
        "Debian": {
            "logo_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Debian-OpenLogo.svg/128px-Debian-OpenLogo.svg.png",
            "name": "Debian",
            "versions": ["12", "11", "10"],
            "website": "https://www.debian.org/",
            "download": "https://www.debian.org/distrib/",
            "description": "稳定可靠的Linux发行版，Ubuntu的基础。",
            "color": "#a80030"
        },
        "Tomcat": {
            "logo_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7b/Tomcat-logo.svg/128px-Tomcat-logo.svg.png",
            "name": "Apache Tomcat",
            "versions": ["10.1", "9.0", "8.5"],
            "website": "https://tomcat.apache.org/",
            "download": "https://tomcat.apache.org/download-90.cgi",
            "description": "Apache基金会的Java Servlet容器，用于部署Java Web应用。",
            "color": "#ff7e00"
        },
        "Node.js": {
            "logo_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d9/Node.js_logo.svg/128px-Node.js_logo.svg.png",
            "name": "Node.js",
            "versions": ["20.x", "18.x", "16.x"],
            "website": "https://nodejs.org/",
            "download": "https://nodejs.org/en/download/",
            "description": "基于Chrome V8引擎的JavaScript运行时，用于构建高性能网络应用。",
            "color": "#339933"
        },
        "Cloudflare": {
            "logo_url": "https://cf-assets.www.cloudflare.com/dzlvafdwdttg/69wNwfiY5mFmgpd9eQFW6j/d5131c08085a977aa70f19e7aada3fa9/1pixel-down__1_.svg",
            "name": "Cloudflare",
            "versions": ["CDN/Proxy"],
            "website": "https://www.cloudflare.com/",
            "download": "https://www.cloudflare.com/plans/",
            "description": "全球内容分发网络和DDoS防护服务提供商。",
            "color": "#f38020"
        },
        "OpenResty": {
            "logo_url": "https://openresty.org/images/logo.png",
            "name": "OpenResty",
            "versions": ["1.27","1.21", "1.19", "1.17"],
            "website": "https://openresty.org/",
            "download": "https://openresty.com/xray/",
            "description": "基于Nginx和Lua的高性能Web平台，支持动态脚本。",
            "color": "#ff6b6b"
        },
            # 扩展服务器数据库
        "CW": {
            "logo_url": "",
            "name": "CW     Web Server",
            "versions": ["NaN"],
            "website": "",
            "download": "",
            "description": "自定义的Web服务器标识",
            "color": "#666666"
        },
        "Amazon CloudFront": {
            "logo_url": "https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png",
            "name": "Amazon CloudFront",
            "versions": ["CDN"],
            "website": "https://aws.amazon.com/cloudfront/",
            "download": "https://aws.amazon.com/cloudfront/",
            "description": "亚马逊AWS提供的内容分发网络服务",
            "color": "#FF9900"
        },
        "Fastly": {
            "logo_url": "https://www.fastly.com/cdn/fastly-insights/favicon-32x32.png",
            "name": "Fastly",
            "versions": ["CDN"],
            "website": "https://www.fastly.com/",
            "download": "https://www.fastly.com/",
            "description": "边缘云平台，提供CDN、WAF和边缘计算服务",
            "color": "#FF0033"
        },
        "HAProxy": {
            "logo_url": "https://www.haproxy.org/favicon.ico",
            "name": "HAProxy",
            "versions": ["2.8", "2.6", "2.4"],
            "website": "https://www.haproxy.org/",
            "download": "https://www.haproxy.org/download/",
            "description": "高性能的TCP/HTTP负载均衡器和反向代理",
            "color": "#1E90FF"
        },
        "LiteSpeed": {
            "logo_url": "https://www.litespeedtech.com/support/wiki/images/6/64/Litespeed_favicon.png",
            "name": "LiteSpeed Web Server",
            "versions": ["6.0", "5.4", "5.3"],
            "website": "https://www.litespeedtech.com/",
            "download": "https://www.litespeedtech.com/products/litespeed-web-server/download",
            "description": "高性能的专有Web服务器，兼容Apache",
            "color": "#00BFFF"
        },
        "Caddy": {
            "logo_url": "https://caddyserver.com/resources/images/favicon.png",
            "name": "Caddy",
            "versions": ["2.7", "2.6", "2.5"],
            "website": "https://caddyserver.com/",
            "download": "https://caddyserver.com/download",
            "description": "用Go编写的现代Web服务器，自动HTTPS",
            "color": "#00CED1"
        },
        "Google Web Server": {
            "logo_url": "https://www.google.com/favicon.ico",
            "name": "Google Web Server",
            "versions": ["自定义"],
            "website": "https://www.google.com/",
            "download": "",
            "description": "Google自定义的Web服务器，用于其各类服务",
            "color": "#4285F4"
        }
    }
    # 协议映射
    
    # 协议映射
    PROTOCOL_MAP = {
        "HTTP": ("HTTP", False),
        "HTTPS": ("HTTPS", True),
        "TCP": ("TCP", None),
        "UDP": ("UDP", None),
        "WOL": ("WOL", None),
        "DNS诊断": ("DNS", None),
        "全面检测": ("FULL", None),
        "网页浏览": ("BROWSE", None)
    }

    def __init__(self, root):
        self.root = root
        self.root.title("WebTool v6.0")
        self.root.geometry("1600x900")  # 增加宽度以容纳服务器信息栏
        
        # 设置窗口图标
        self.set_window_icon()
        
        # 检查是否已经运行
        self.lock_file = os.path.join(os.path.expanduser("~"), ".webtool.lock")
        if not self.handle_running_instance():
            return
        
        # 创建数据目录
        self.data_dir = "WebTool-DATA"
        self.create_data_directories()
        
        # 多语言支持
        self.languages = self.load_languages()
        self.current_lang = "zh"
        self.texts = self.languages[self.current_lang]
        
        # 初始化变量
        self.protocol_var = tk.StringVar(value="HTTP")
        self.lang_var = tk.StringVar(value="中文")
        self.is_running = False
        self.history = []
        self.log_data = []
        self.current_tab = 0
        self.cmd_history = []
        self.cmd_history_index = -1
        
        # 网页浏览相关变量
        self.web_history = []
        self.web_history_index = -1
        self.current_url = ""
        
        # 服务器信息相关
        self.current_server = None
        self.server_icons = {}  # 缓存服务器图标
        
        # 设置样式
        self.setup_styles()
        
        # 创建UI
        self.setup_ui()
        
        # 初始化网络信息
        self.update_network_info()
        
        # 设置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # 标记为已运行
        self.mark_as_running()
        
        # 绑定快捷键
        self.bind_shortcuts()
    
    def enhanced_identify_server(self, server_string):
        """增强版服务器识别"""
        try:
            # 清理服务器字符串
            server_string = server_string.strip()
            
            # 提取可能的版本号
            version = None
            version_match = re.search(r'(\d+\.\d+(?:\.\d+)?)', server_string)
            if version_match:
                version = version_match.group(1)
            
            # 识别常见服务器模式
            identified_server = self.identify_common_servers(server_string)

            if identified_server:
                return identified_server, None, version, server_string
            
            # 如果不在数据库中，尝试深度识别
            server_key = self.deep_analyze_server(server_string)
            
            if server_key:
                # 返回识别的服务器键名，其他信息后续处理
                return server_key, None, version, server_string
            
            return None, None, version, server_string
            
        except Exception as e:
            self.log_message(f"增强识别失败: {str(e)}", "ERROR")
            return None, None, None, server_string

    def identify_common_servers(self, server_string):
        """识别常见服务器模式"""
        server_patterns = {
            # 官方服务器
            r'n(?:ginx|ovember)': "nginx",
            r'apache': "Apache",
            r'iis': "Microsoft-IIS",
            r'openresty': "OpenResty",
            r'tengine': "Tengine",
            r'tomcat': "Tomcat",
            r'node(?:\.js)?': "Node.js",
            
            # CDN和云服务
            r'cloudflare': "Cloudflare",
            r'cloudfront': "Amazon CloudFront",
            r'akamai': "Akamai",
            r'fastly': "Fastly",
            r'volc': "volc-dcdn",
            r'baidubce': "百度云",
            r'cdn\.alicdn': "阿里云CDN",
            r'tencent': "腾讯云",
            
            # 反向代理
            r'haproxy': "HAProxy",
            r'varnish': "Varnish",
            r'squid': "Squid",
            
            # 应用服务器
            r'jetty': "Jetty",
            r'j(boss|boss)': "JBoss",
            r'weblogic': "WebLogic",
            r'glassfish': "GlassFish",
            
            # 语言运行时
            r'gunicorn': "Gunicorn",
            r'uwsgi': "uWSGI",
            r'php(\/\d+)?': "PHP",
            r'python(\/\d+)?': "Python",
            r'go': "Go",
            
            # 自定义/隐藏
            r'cw$': "CW (疑似OpenResty)",
            r'lite(?:speed)?': "LiteSpeed",
            r'caddy': "Caddy",
            r'cherokee': "Cherokee",
            r'lighttpd': "Lighttpd",
            r'boa': "Boa",
        }
        
        server_string_lower = server_string.lower()
        
        # 特殊识别逻辑
        special_cases = [
            (r'^cw$', "CW"),
            (r'openresty', "OpenResty"),
            (r'tengine', "Tengine"),
            (r'node(?:\.js)?', "Node.js"),
            (r'php-fpm', "PHP-FPM"),
            (r'gws', "Google Web Server"),
            (r'sffe', "Google Frontend"),
            (r'ats', "Apache Traffic Server"),
            (r'big-ip', "F5 BIG-IP"),
        ]
        
        for pattern, server_name in special_cases:
            if re.search(pattern, server_string_lower):
                return server_name
        
        # 通用模式匹配
        for pattern, server_name in server_patterns.items():
            if re.search(pattern, server_string_lower):
                return server_name
        
        # 检查是否为隐藏/自定义名称
        if len(server_string) <= 10 and server_string.isupper():
            # 可能是简写，如CW, LS, AP等
            return self.identify_abbreviation(server_string)
        
        return None

    def identify_abbreviation(self, abbreviation):
        """识别服务器缩写"""
        abbreviation_map = {
            'CW': 'CW (Custom Web Server)',
            'LS': 'LiteSpeed',
            'WS': 'WebSphere',
            'AS': 'Apache',
            'NS': 'Nginx',
            'IS': 'IIS',
            'TS': 'Tomcat',
            'JB': 'JBoss',
            'WL': 'WebLogic',
            'GF': 'GlassFish',
            'HP': 'HAProxy',
            'VR': 'Varnish',
            'SQ': 'Squid',
            'CF': 'Cloudflare',
            'AK': 'Akamai',
            'GC': 'Google Cloud',
            'AWS': 'Amazon Web Services',
            'AZ': 'Azure',
            'OC': 'Oracle Cloud',
            'IBM': 'IBM HTTP Server',
        }
        
        return abbreviation_map.get(abbreviation.upper(), None)

    def deep_analyze_server(self, server_string):
        """深度分析服务器信息"""
        try:
            # 分析字符串特征
            features = {
                'has_version': bool(re.search(r'\d+\.\d+', server_string)),
                'has_os': self.contains_os_hint(server_string),
                'has_framework': self.contains_framework_hint(server_string),
                'has_cloud': self.contains_cloud_hint(server_string),
                'is_abbreviation': len(server_string) <= 5 and server_string.isupper(),
                'has_slash': '/' in server_string,
                'has_paren': '(' in server_string or ')' in server_string,
                'has_brackets': '[' in server_string or ']' in server_string,
            }
            
            # 根据特征分类
            if features['has_cloud']:
                return "云服务/CDN"
            elif features['has_framework']:
                return "Web框架"
            elif features['has_os']:
                return "操作系统相关"
            elif features['is_abbreviation']:
                return "自定义缩写"
            elif features['has_slash']:
                # 可能是 软件/版本 格式
                parts = server_string.split('/')
                if len(parts) == 2 and re.search(r'\d+', parts[1]):
                    return parts[0]
            
            # 检查常见模式
            patterns = [
                (r'(\w+)\s*/\s*\d+\.\d+', 1),  # nginx/1.18
                (r'(\w+)\s+(\d+\.\d+)', 1),     # nginx 1.18
                (r'^(\w+)-', 1),                # openresty-
                (r'-(\w+)$', 1),                # -nginx
            ]
            
            for pattern, group in patterns:
                match = re.search(pattern, server_string, re.IGNORECASE)
                if match:
                    return match.group(group).capitalize()
            
            return None
            
        except Exception as e:
            self.log_message(f"深度分析失败: {str(e)}", "ERROR")
            return None

    def contains_os_hint(self, server_string):
        """检查是否包含操作系统提示"""
        os_hints = [
            'ubuntu', 'debian', 'centos', 'redhat', 'rhel', 'fedora',
            'windows', 'win32', 'win64', 'linux', 'unix', 'freebsd',
            'darwin', 'macos', 'android', 'ios'
        ]
        
        server_string_lower = server_string.lower()
        return any(hint in server_string_lower for hint in os_hints)

    def contains_framework_hint(self, server_string):
        """检查是否包含框架提示"""
        framework_hints = [
            'django', 'flask', 'rails', 'spring', 'laravel', 'express',
            'symfony', 'yii', 'codeigniter', 'cakephp', 'asp.net',
            'jsp', 'servlet', 'fastapi', 'gin', 'echo'
        ]
        
        server_string_lower = server_string.lower()
        return any(hint in server_string_lower for hint in framework_hints)

    def contains_cloud_hint(self, server_string):
        """检查是否包含云服务提示"""
        cloud_hints = [
            'cloud', 'cdn', 'edge', 'proxy', 'balancer', 'load',
            'frontend', 'gateway', 'api', 'aws', 'azure', 'gcp',
            'alibaba', 'tencent', 'huawei', 'oracle', 'ibm'
        ]
        
        server_string_lower = server_string.lower()
        return any(hint in server_string_lower for hint in cloud_hints)

    def lookup_extended_database(self, server_key):
        """从扩展数据库中查找服务器信息"""
        # 首先尝试精确匹配
        if server_key in self.SERVER_DATABASE:
            return self.SERVER_DATABASE[server_key]
        
        # 尝试部分匹配
        for key, info in self.EXTENDED_SERVER_DB.items():
            if server_key.lower() in key.lower() or key.lower() in server_key.lower():
                return info
        
        return None

    def handle_running_instance(self):
        """处理运行实例检查"""
        if self.check_if_running():
            result = messagebox.askyesnocancel(
                "WebTool 运行状态",
                "WebTool 似乎已经在运行中。\n\n"
                "选择操作：\n"
                "• 是(Y): 强制启动新实例（可能不稳定）\n"
                "• 否(N): 退出程序\n"
                "• 取消: 清除锁文件并启动"
            )
            
            if result is None:  # 取消：清除锁文件
                try:
                    if os.path.exists(self.lock_file):
                        os.remove(self.lock_file)
                    return True
                except:
                    messagebox.showerror("错误", "无法清除锁文件")
                    return False
            elif result:  # 是：强制启动
                return True
            else:  # 否：退出
                self.root.destroy()
                return False
        return True
    
    def bind_shortcuts(self):
        """绑定快捷键"""
        #self.root.bind('<Control-c>', lambda e: self.copy_log())
        self.root.bind('<Control-l>', lambda e: self.clear_log())
        self.root.bind('<Control-e>', lambda e: self.export_log_menu())
        self.root.bind('<F5>', lambda e: self.start_analysis())
        self.root.bind('<Control-r>', lambda e: self.refresh_web_page())
    
    def create_data_directories(self):
        """创建数据目录结构"""
        directories = [
            self.data_dir,
            os.path.join(self.data_dir, "logs"),
            os.path.join(self.data_dir, "exports"),
            os.path.join(self.data_dir, "exports", "txt"),
            os.path.join(self.data_dir, "exports", "html"),
            os.path.join(self.data_dir, "exports", "zip"),
            os.path.join(self.data_dir, "exports", "7z"),
            os.path.join(self.data_dir, "exports", "wtl"),
            os.path.join(self.data_dir, "exports", "webtool"),
            os.path.join(self.data_dir, "server_icons")  # 服务器图标缓存目录
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def set_window_icon(self):
        """设置窗口图标"""
        try:
            icon_path = "webtool.ico"
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except:
            pass
    
    def check_if_running(self):
        """检查是否已经运行"""
        try:
            if os.path.exists(self.lock_file):
                file_time = os.path.getmtime(self.lock_file)
                if time.time() - file_time > 600:  # 10分钟
                    os.remove(self.lock_file)
                    return False
                else:
                    try:
                        with open(self.lock_file, 'r') as f:
                            pid = int(f.read().strip())
                        if platform.system() != "Windows":
                            os.kill(pid, 0)
                        return True
                    except:
                        # 进程已结束，删除锁文件
                        os.remove(self.lock_file)
                        return False
        except:
            pass
        return False
    
    def mark_as_running(self):
        """标记为正在运行"""
        try:
            with open(self.lock_file, 'w') as f:
                f.write(str(os.getpid()))
        except:
            pass
    
    def unmark_as_running(self):
        """取消运行标记"""
        try:
            if os.path.exists(self.lock_file):
                os.remove(self.lock_file)
        except:
            pass
    
    def load_languages(self):
        """加载多语言文本"""
        return {
            "zh": {
                "title": "🌐 WebTool v6.0",
                "subtitle": "高级网络诊断与网页浏览工具",
                "target_url": "目标地址：",
                "protocol": "协议：",
                "protocols": ["HTTP", "HTTPS", "TCP", "UDP", "WOL", "DNS诊断", "全面检测", "网页浏览"],
                "start_analysis": "▶ 开始分析",
                "open_browser": "🌐 浏览器打开",
                "language": "语言：",
                "languages": ["中文", "English"],
                "dns_server": "DNS服务器：",
                "timeout": "超时(秒)：",
                "tabs": ["分析日志", "网页预览", "网络诊断", "命令行", "更新日志"],
                "status_ready": "🟢 就绪 | 输入URL开始分析",
                "status_analyzing": "🟡 分析中...",
                "status_complete": "🟢 分析完成",
                "status_failed": "🔴 分析失败",
                "preview_text": "网页预览将使用默认浏览器打开",
                "clear_log": "清空日志",
                "copy_log": "复制日志",
                "export_log": "导出日志",
                "trace_route": "路由追踪",
                "ping_test": "Ping测试",
                "scan_ports": "端口扫描",
                "cmd_terminal": "管理员终端",
                "changelog": "更新日志",
                "back": "后退",
                "forward": "前进",
                "refresh": "刷新",
                "home": "主页",
                "stop": "停止",
                "enter_command": "输入命令...",
                "execute": "执行",
                "clear": "清屏",
                "admin_mode": "管理员模式",
                "msg_enter_url": "请输入URL",
                "msg_success": "操作成功",
                "msg_export_success": "日志已导出到：\n{path}",
                "log_analysis_start": "开始分析：{url} 协议：{protocol}",
                "log_analysis_complete": "分析完成",
                "diagnosis": "网络诊断",
                "local_ip": "本地IP：{ip}",
                "public_ip": "公网IP：{ip}",
                "dns_cache": "DNS缓存",
                "flush_dns": "清理DNS缓存",
                "enter_host": "输入主机名：",
                "scan": "扫描",
                "open_folder": "打开文件夹",
                "network_info": "网络信息",
                "port_scan": "端口扫描",
                "getting": "获取中...",
                "server_info": "服务器信息",
                "unknown_server": "未知服务器",
                "website": "官网",
                "download": "获取",
                "version": "版本",
                "detected_server": "检测到的服务器"
            },
            "en": {
                "title": "🌐 WebTool v6.0",
                "subtitle": "Advanced Network Diagnostics & Web Browser",
                "target_url": "Target URL：",
                "protocol": "Protocol：",
                "protocols": ["HTTP", "HTTPS", "TCP", "UDP", "WOL", "DNS Diagnosis", "Full Check", "Web Browse"],
                "start_analysis": "▶ Start Analysis",
                "open_browser": "🌐 Open in Browser",
                "language": "Language：",
                "languages": ["Chinese", "English"],
                "dns_server": "DNS Server：",
                "timeout": "Timeout(s)：",
                "tabs": ["Analysis Log", "Web Preview", "Network Diagnostics", "Command Line", "Changelog"],
                "status_ready": "🟢 Ready | Enter URL to start",
                "status_analyzing": "🟡 Analyzing...",
                "status_complete": "🟢 Analysis Complete",
                "status_failed": "🔴 Analysis Failed",
                "preview_text": "Web preview will open in default browser",
                "clear_log": "Clear Log",
                "copy_log": "Copy Log",
                "export_log": "Export Log",
                "trace_route": "Trace Route",
                "ping_test": "Ping Test",
                "scan_ports": "Port Scan",
                "cmd_terminal": "Admin Terminal",
                "changelog": "Changelog",
                "back": "Back",
                "forward": "Forward",
                "refresh": "Refresh",
                "home": "Home",
                "stop": "Stop",
                "enter_command": "Enter command...",
                "execute": "Execute",
                "clear": "Clear Screen",
                "admin_mode": "Admin Mode",
                "msg_enter_url": "Please enter URL",
                "msg_success": "Operation successful",
                "msg_export_success": "Log exported to：\n{path}",
                "log_analysis_start": "Starting analysis：{url} Protocol：{protocol}",
                "log_analysis_complete": "Analysis complete",
                "diagnosis": "Network Diagnostics",
                "local_ip": "Local IP：{ip}",
                "public_ip": "Public IP：{ip}",
                "dns_cache": "DNS Cache",
                "flush_dns": "Flush DNS Cache",
                "enter_host": "Enter hostname：",
                "scan": "Scan",
                "open_folder": "Open Folder",
                "network_info": "Network Information",
                "port_scan": "Port Scan",
                "getting": "Getting...",
                "server_info": "Server Information",
                "unknown_server": "Unknown Server",
                "website": "Website",
                "download": "Get",
                "version": "Version",
                "detected_server": "Detected Server"
            }
        }
    
    def setup_styles(self):
        """设置现代化样式"""
        self.style = ttk.Style()
        
        # 配置标签样式
        self.style.configure("Custom.TLabel",
                           background=self.COLORS["bg"],
                           foreground=self.COLORS["fg"],
                           font=("Microsoft YaHei UI", 10))
        
        # 配置按钮样式
        self.style.configure("Custom.TButton",
                           background=self.COLORS["accent"],
                           foreground="white",
                           borderwidth=0,
                           focuscolor="none",
                           font=("Microsoft YaHei UI", 10, "bold"),
                           padding=8)
        
        self.style.map("Custom.TButton",
                      background=[("active", self.COLORS["accent_dark"])],
                      foreground=[("active", "white")])
        
        # 配置组合框样式
        self.style.configure("Custom.TCombobox",
                           fieldbackground=self.COLORS["text_bg"],
                           background=self.COLORS["text_bg"],
                           foreground=self.COLORS["fg"],
                           selectbackground=self.COLORS["accent"],
                           selectforeground="white",
                           borderwidth=1,
                           relief="flat")
        
        # 配置框架样式
        self.style.configure("Custom.TFrame",
                           background=self.COLORS["bg"])
        
        # 配置标签页样式
        self.style.configure("Custom.TNotebook",
                           background=self.COLORS["bg"],
                           borderwidth=0,
                           tabmargins=[2, 5, 2, 0])
        
        self.style.configure("Custom.TNotebook.Tab",
                           background=self.COLORS["bg_lighter"],
                           foreground="#888888",
                           padding=[15, 5],
                           font=("Microsoft YaHei UI", 10),
                           borderwidth=1,
                           relief="flat")
        
        self.style.map("Custom.TNotebook.Tab",
                      background=[("selected", self.COLORS["accent"]),
                                 ("active", self.COLORS["bg_light"])],
                      foreground=[("selected", "white"),
                                 ("active", self.COLORS["fg"])])
        
        self.style.theme_use("default")
    
    def setup_ui(self):
        """创建现代化UI"""
        self.root.configure(bg=self.COLORS["bg"])
        
        # 主容器 - 使用PanedWindow实现可调整大小的分割
        main_paned = tk.PanedWindow(self.root, orient=tk.HORIZONTAL, bg=self.COLORS["bg"], sashwidth=5, sashrelief="flat")
        main_paned.pack(fill="both", expand=True, padx=5, pady=5)
        
        # ========== 左侧服务器信息栏 ==========
        server_frame = tk.Frame(main_paned, bg=self.COLORS["bg_lighter"], width=300)
        server_frame.pack_propagate(False)
        
        # 服务器信息标题
        server_title = tk.Label(
            server_frame,
            text=self.texts["server_info"],
            font=("Microsoft YaHei UI", 14, "bold"),
            bg=self.COLORS["bg_lighter"],
            fg=self.COLORS["fg"],
            pady=15
        )
        server_title.pack(fill="x")
        
        # 分割线
        separator = tk.Frame(server_frame, height=2, bg=self.COLORS["border"])
        separator.pack(fill="x", padx=10, pady=(0, 15))
        
        # 服务器内容区域
        server_content = tk.Frame(server_frame, bg=self.COLORS["bg_lighter"])
        server_content.pack(fill="both", expand=True, padx=10, pady=5)
        
        # 默认显示：无服务器信息
        self.server_content_label = tk.Label(
            server_content,
            text=f"🔍 {self.texts['detected_server']}",
            font=("Microsoft YaHei UI", 11),
            bg=self.COLORS["bg_lighter"],
            fg="#888888",
            justify="left"
        )
        self.server_content_label.pack(fill="both", expand=True)
        
        # 服务器信息详情框架（动态更新）
        self.server_detail_frame = tk.Frame(server_content, bg=self.COLORS["bg_lighter"])
        
        main_paned.add(server_frame)
        
        # ========== 右侧主内容区 ==========
        main_container = tk.Frame(main_paned, bg=self.COLORS["bg"])
        main_paned.add(main_container)

        # 设置初始分割比例 - 使用正确的方法
        # 注意：PanedWindow 需要在添加窗格后设置位置
        # 先移除添加，然后重新添加并设置位置
        main_paned.remove(server_frame)
        main_paned.remove(main_container)

        # 重新添加窗格并设置位置
        main_paned.add(server_frame, width=300)
        main_paned.add(main_container)


        
        # ========== 标题区域 ==========
        title_frame = tk.Frame(main_container, bg=self.COLORS["bg"])
        title_frame.pack(fill="x", pady=(0, 15))
        
        # 左侧：标题
        title_left = tk.Frame(title_frame, bg=self.COLORS["bg"])
        title_left.pack(side="left", fill="y")
        
        self.title_label = tk.Label(
            title_left,
            text=self.texts["title"],
            font=("Microsoft YaHei UI", 22, "bold"),
            bg=self.COLORS["bg"],
            fg=self.COLORS["fg"]
        )
        self.title_label.pack(side="left", padx=(0, 15))
        
        self.subtitle_label = tk.Label(
            title_left,
            text=self.texts["subtitle"],
            font=("Microsoft YaHei UI", 11),
            bg=self.COLORS["bg"],
            fg="#888888"
        )
        self.subtitle_label.pack(side="left")
        
        # 右侧：控制按钮
        title_right = tk.Frame(title_frame, bg=self.COLORS["bg"])
        title_right.pack(side="right", fill="y")
        
        # 语言选择
        lang_frame = tk.Frame(title_right, bg=self.COLORS["bg"])
        lang_frame.pack(side="left", padx=5)
        
        lang_label = tk.Label(
            lang_frame,
            text=self.texts["language"],
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["bg"],
            fg=self.COLORS["fg"]
        )
        lang_label.pack(side="left", padx=(0, 5))
        
        self.lang_combo = ttk.Combobox(
            lang_frame,
            textvariable=self.lang_var,
            values=self.texts["languages"],
            state="readonly",
            width=10,
            style="Custom.TCombobox"
        )
        self.lang_combo.pack(side="left")
        self.lang_combo.bind("<<ComboboxSelected>>", self.change_language)
        
        # 更新日志按钮
        changelog_btn = self.create_button(
            title_right,
            text=self.texts["changelog"],
            command=self.show_changelog,
            bg="#8a2be2",
            padding=8
        )
        changelog_btn.pack(side="left", padx=5)
        
        # ========== 控制面板 ==========
        control_frame = tk.Frame(main_container, bg=self.COLORS["bg_lighter"], bd=1, relief="flat")
        control_frame.pack(fill="x", pady=(0, 10))
        
        # URL输入
        url_frame = tk.Frame(control_frame, bg=self.COLORS["bg_lighter"])
        url_frame.pack(fill="x", padx=15, pady=10)
        
        url_label = tk.Label(
            url_frame,
            text=self.texts["target_url"],
            font=("Microsoft YaHei UI", 11),
            bg=self.COLORS["bg_lighter"],
            fg=self.COLORS["fg"]
        )
        url_label.pack(side="left", padx=(0, 10))
        
        self.url_entry = tk.Entry(
            url_frame,
            font=("Microsoft YaHei UI", 11),
            bg=self.COLORS["text_bg"],
            fg="white",
            insertbackground=self.COLORS["fg"],
            relief="flat",
            width=50
        )
        self.url_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.url_entry.insert(0, "https://time.is")
        self.url_entry.bind("<Return>", lambda e: self.start_analysis())
        
        # 协议选择
        protocol_label = tk.Label(
            url_frame,
            text=self.texts["protocol"],
            font=("Microsoft YaHei UI", 11),
            bg=self.COLORS["bg_lighter"],
            fg=self.COLORS["fg"]
        )
        protocol_label.pack(side="left", padx=(0, 10))
        
        self.protocol_combo = ttk.Combobox(
            url_frame,
            textvariable=self.protocol_var,
            values=self.texts["protocols"],
            state="readonly",
            width=12,
            style="Custom.TCombobox"
        )
        self.protocol_combo.pack(side="left")
        self.protocol_var.trace_add("write", self.on_protocol_change)
        
                # 在控制面板的协议选择附近添加一个帮助标签
        protocol_help = tk.Label(
            url_frame,
            text="",
            font=("Microsoft YaHei UI", 9),
            bg=self.COLORS["bg_lighter"],
            fg="#888888",
            cursor="hand2"
        )
        protocol_help.pack(side="left", padx=(10, 0))
        
        def update_protocol_help(*args):
            protocol = self.protocol_var.get()
            help_texts = {
                "WOL": "WOL需要目标设备的MAC地址 (如: 00:a1:2b:c3:Dd:E5)",
                "DNS诊断": "检查域名的DNS解析情况",
                "TCP": "测试TCP端口连接",
                "UDP": "测试UDP端口连接",
                "HTTP": "HTTP协议分析",
                "HTTPS": "HTTPS协议分析",
                "全面检测": "执行全面的网络诊断",
                "网页浏览": "在软件内浏览网页"
            }
            if protocol in help_texts:
                protocol_help.config(text=f"提示: {help_texts[protocol]}")
            else:
                protocol_help.config(text="")
        
        self.protocol_var.trace_add("write", update_protocol_help)
        update_protocol_help()  # 初始调用

        # 工具按钮
        button_frame = tk.Frame(control_frame, bg=self.COLORS["bg_lighter"])
        button_frame.pack(fill="x", padx=15, pady=(0, 10))
        
        self.analyze_btn = self.create_button(
            button_frame,
            text=self.texts["start_analysis"],
            command=self.start_analysis,
            bg=self.COLORS["accent"],
            fg="white",
            font=("Microsoft YaHei UI", 11, "bold"),
            padding=10
        )
        self.analyze_btn.pack(side="left", padx=(0, 8))
        
        self.browse_btn = self.create_button(
            button_frame,
            text=self.texts["open_browser"],
            command=self.open_in_browser,
            bg="#2a2a2a",
            fg="white",
            font=("Microsoft YaHei UI", 10),
            padding=8
        )
        self.browse_btn.pack(side="left", padx=(0, 8))
        
        self.ping_btn = self.create_button(
            button_frame,
            text=self.texts["ping_test"],
            command=self.ping_test,
            bg="#2a7a2a",
            fg="white",
            font=("Microsoft YaHei UI", 10),
            padding=8
        )
        self.ping_btn.pack(side="left", padx=(0, 8))
        
        self.trace_btn = self.create_button(
            button_frame,
            text=self.texts["trace_route"],
            command=self.trace_route,
            bg="#8a2be2",
            fg="white",
            font=("Microsoft YaHei UI", 10),
            padding=8
        )
        self.trace_btn.pack(side="left", padx=(0, 8))
        
        # ========== 标签页区域 ==========
        tab_frame = tk.Frame(main_container, bg=self.COLORS["bg"])
        tab_frame.pack(fill="both", expand=True)
        
        # 创建自定义标签页控件
        self.create_tab_control(tab_frame)
        
        # ========== 状态栏 ==========
        status_frame = tk.Frame(main_container, bg=self.COLORS["status_bg"], height=30)
        status_frame.pack(side="bottom", fill="x", pady=(10, 0))
        status_frame.pack_propagate(False)
        
        self.status_bar = tk.Label(
            status_frame,
            text=self.texts["status_ready"],
            font=("Microsoft YaHei UI", 9),
            bg=self.COLORS["status_bg"],
            fg="#888888",
            anchor="w"
        )
        self.status_bar.pack(side="left", padx=15, fill="both", expand=True)
        
        self.network_status = tk.Label(
            status_frame,
            text="●",
            font=("Microsoft YaHei UI", 12),
            bg=self.COLORS["status_bg"],
            fg=self.COLORS["success"],
            anchor="e"
        )
        self.network_status.pack(side="right", padx=15)
    
    def create_tab_control(self, parent):
        """创建自定义标签页控件"""
        self.tab_header = tk.Frame(parent, bg=self.COLORS["bg"])
        self.tab_header.pack(fill="x", pady=(0, 2))
        
        self.tab_buttons = []
        self.tab_contents = []
        
        for i, tab_name in enumerate(self.texts["tabs"]):
            btn = tk.Button(
                self.tab_header,
                text=tab_name,
                font=("Microsoft YaHei UI", 10),
                bg=self.COLORS["bg_lighter"],
                fg="#888888",
                activebackground=self.COLORS["accent"],
                activeforeground="white",
                relief="flat",
                bd=0,
                padx=20,
                pady=8,
                cursor="hand2"
            )
            btn.config(command=lambda idx=i: self.select_tab(idx))
            btn.pack(side="left", padx=(0, 2))
            self.tab_buttons.append(btn)
            
            content_frame = tk.Frame(parent, bg=self.COLORS["bg"])
            self.tab_contents.append(content_frame)
        
        self.select_tab(0)
        
        self.create_log_tab()
        self.create_web_tab()
        self.create_diagnosis_tab()
        self.create_cmd_tab()
        self.create_changelog_tab()
    
    def select_tab(self, index):
        """选择标签页"""
        for content in self.tab_contents:
            content.pack_forget()
        
        for btn in self.tab_buttons:
            btn.config(bg=self.COLORS["bg_lighter"], fg="#888888")
        
        self.tab_contents[index].pack(fill="both", expand=True)
        self.tab_buttons[index].config(bg=self.COLORS["accent"], fg="white")
        self.current_tab = index
    
    def create_log_tab(self):
        """创建日志标签页"""
        frame = self.tab_contents[0]
        
        toolbar = tk.Frame(frame, bg=self.COLORS["bg_lighter"], height=40)
        toolbar.pack(fill="x", pady=(0, 5))
        toolbar.pack_propagate(False)
        
        toolbar_buttons = [
            (self.texts["clear_log"], self.clear_log, "#333333"),
            (self.texts["copy_log"], self.copy_log, "#333333"),
            (self.texts["export_log"], self.export_log_menu, self.COLORS["accent"])
        ]
        
        for text, command, color in toolbar_buttons:
            btn = self.create_button(
                toolbar,
                text=text,
                command=command,
                bg=color,
                fg="white",
                font=("Microsoft YaHei UI", 9),
                padding=6
            )
            btn.pack(side="left", padx=(10, 5))
        
        log_container = tk.Frame(frame, bg=self.COLORS["bg"])
        log_container.pack(fill="both", expand=True)
        
        border_frame = tk.Frame(log_container, bg=self.COLORS["border"])
        border_frame.pack(fill="both", expand=True, padx=1, pady=1)
        
        self.log_text = scrolledtext.ScrolledText(
            border_frame,
            font=("Consolas", 10),
            bg=self.COLORS["text_bg"],
            fg="white",
            insertbackground=self.COLORS["fg"],
            relief="flat",
            wrap="word",
            borderwidth=0,
            highlightthickness=0
        )
        self.log_text.pack(fill="both", expand=True, padx=0, pady=0)
        
        self.setup_log_tags()
    
    def create_web_tab(self):
        """创建网页预览标签页（内嵌浏览器）"""
        frame = self.tab_contents[1]
        
        # 浏览器工具栏
        web_toolbar = tk.Frame(frame, bg=self.COLORS["bg_lighter"], height=40)
        web_toolbar.pack(fill="x", pady=(0, 5))
        web_toolbar.pack_propagate(False)
        
        # 浏览器控制按钮
        web_buttons = [
            ("◀", self.web_back, "后退"),
            ("▶", self.web_forward, "前进"),
            ("⟳", self.refresh_web_page, "刷新"),
            ("⌂", self.web_home, "主页")
        ]
        
        for text, command, tooltip in web_buttons:
            btn = self.create_button(
                web_toolbar,
                text=text,
                command=command,
                bg=self.COLORS["bg_lighter"],
                fg=self.COLORS["fg"],
                font=("Microsoft YaHei UI", 12),
                padding=5
            )
            btn.pack(side="left", padx=2)
        
        # 地址栏
        self.web_url_entry = tk.Entry(
            web_toolbar,
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["text_bg"],
            fg="white",
            insertbackground=self.COLORS["fg"],
            relief="flat"
        )
        self.web_url_entry.pack(side="left", fill="x", expand=True, padx=10, pady=5)
        self.web_url_entry.insert(0, "https://time.is")
        self.web_url_entry.bind("<Return>", lambda e: self.load_web_page())
        
        # 访问按钮
        go_btn = self.create_button(
            web_toolbar,
            text="访问",
            command=self.load_web_page,
            bg=self.COLORS["accent"],
            fg="white",
            font=("Microsoft YaHei UI", 10),
            padding=5
        )
        go_btn.pack(side="left", padx=(0, 5))
        
        # 在外部浏览器中打开按钮
        external_btn = self.create_button(
            web_toolbar,
            text="🌐",
            command=self.open_in_external_browser,
            bg="#2a2a2a",
            fg="white",
            font=("Microsoft YaHei UI", 12),
            padding=5
        )
        external_btn.pack(side="left", padx=(0, 5))
        
        # 网页显示区域
        web_container = tk.Frame(frame, bg=self.COLORS["bg"])
        web_container.pack(fill="both", expand=True)
        
        # 网页内容显示
        border_frame = tk.Frame(web_container, bg=self.COLORS["border"])
        border_frame.pack(fill="both", expand=True, padx=1, pady=1)
        
        # 使用Text组件显示HTML内容
        self.web_content = scrolledtext.ScrolledText(
            border_frame,
            font=("Microsoft YaHei UI", 10),
            bg="white",
            fg="black",
            relief="flat",
            wrap="word",
            borderwidth=0,
            highlightthickness=0,
            state="disabled"
        )
        self.web_content.pack(fill="both", expand=True, padx=0, pady=0)
        
        # 状态显示
        self.web_status = tk.Label(
            web_container,
            text="就绪",
            font=("Microsoft YaHei UI", 9),
            bg=self.COLORS["bg"],
            fg="#888888",
            anchor="w"
        )
        self.web_status.pack(fill="x", pady=(5, 0))
    
    def create_diagnosis_tab(self):
        """创建网络诊断标签页"""
        frame = self.tab_contents[2]
        
        canvas = tk.Canvas(frame, bg=self.COLORS["bg"], highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.COLORS["bg"])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        content_frame = tk.Frame(scrollable_frame, bg=self.COLORS["bg"])
        content_frame.pack(fill="x", padx=20, pady=20)
        
        info_frame = self.create_section(content_frame, self.texts["network_info"])
        
        local_ip_frame = tk.Frame(info_frame, bg=self.COLORS["bg_lighter"])
        local_ip_frame.pack(fill="x", padx=10, pady=5)
        
        local_label = tk.Label(
            local_ip_frame,
            text="本地IP：",
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["bg_lighter"],
            fg=self.COLORS["fg"]
        )
        local_label.pack(side="left", padx=(5, 10))
        
        self.local_ip_value = tk.Label(
            local_ip_frame,
            text=self.texts["getting"],
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["bg_lighter"],
            fg="#888888"
        )
        self.local_ip_value.pack(side="left")
        
        public_ip_frame = tk.Frame(info_frame, bg=self.COLORS["bg_lighter"])
        public_ip_frame.pack(fill="x", padx=10, pady=5)
        
        public_label = tk.Label(
            public_ip_frame,
            text="公网IP：",
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["bg_lighter"],
            fg=self.COLORS["fg"]
        )
        public_label.pack(side="left", padx=(5, 10))
        
        self.public_ip_value = tk.Label(
            public_ip_frame,
            text=self.texts["getting"],
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["bg_lighter"],
            fg="#888888"
        )
        self.public_ip_value.pack(side="left")
        
        dns_frame = tk.Frame(info_frame, bg=self.COLORS["bg_lighter"])
        dns_frame.pack(fill="x", padx=10, pady=10)
        
        flush_btn = self.create_button(
            dns_frame,
            text=self.texts["flush_dns"],
            command=self.flush_dns_cache,
            bg="#8a2be2",
            fg="white",
            font=("Microsoft YaHei UI", 10),
            padding=8
        )
        flush_btn.pack(side="left", padx=5)
        
        scan_frame = self.create_section(content_frame, self.texts["port_scan"])
        
        scan_input_frame = tk.Frame(scan_frame, bg=self.COLORS["bg_lighter"])
        scan_input_frame.pack(fill="x", padx=10, pady=10)
        
        scan_label = tk.Label(
            scan_input_frame,
            text=self.texts["enter_host"],
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["bg_lighter"],
            fg=self.COLORS["fg"]
        )
        scan_label.pack(side="left", padx=(5, 10))
        
        self.scan_host_entry = tk.Entry(
            scan_input_frame,
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["text_bg"],
            fg="white",
            width=30,
            relief="flat"
        )
        self.scan_host_entry.pack(side="left", padx=(0, 10))
        self.scan_host_entry.insert(0, "time.is")
        
        scan_btn = self.create_button(
            scan_input_frame,
            text=self.texts["scan"],
            command=self.scan_common_ports,
            bg=self.COLORS["accent"],
            fg="white",
            font=("Microsoft YaHei UI", 10),
            padding=8
        )
        scan_btn.pack(side="left")
        
        scan_result_frame = tk.Frame(scan_frame, bg=self.COLORS["bg"])
        scan_result_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        result_border = tk.Frame(scan_result_frame, bg=self.COLORS["border"])
        result_border.pack(fill="both", expand=True)
        
        self.scan_result = scrolledtext.ScrolledText(
            result_border,
            font=("Consolas", 9),
            bg=self.COLORS["text_bg"],
            fg="white",
            height=15,
            relief="flat",
            borderwidth=0,
            highlightthickness=0
        )
        self.scan_result.pack(fill="both", expand=True)
    
    def create_cmd_tab(self):
        """创建命令行标签页"""
        frame = self.tab_contents[3]
        
        # 命令输入区域
        input_frame = tk.Frame(frame, bg=self.COLORS["bg_lighter"], height=50)
        input_frame.pack(fill="x", pady=(0, 5))
        input_frame.pack_propagate(False)
        
        # 工作目录显示
        self.cmd_dir_label = tk.Label(
            input_frame,
            text="",
            font=("Consolas", 10),
            bg=self.COLORS["bg_lighter"],
            fg="#888888",
            anchor="w"
        )
        self.cmd_dir_label.pack(side="left", fill="x", padx=10, pady=5)
        
        self.cmd_entry = tk.Entry(
            input_frame,
            font=("Consolas", 11),
            bg=self.COLORS["text_bg"],
            fg="white",
            insertbackground=self.COLORS["fg"],
            relief="flat"
        )
        self.cmd_entry.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.cmd_entry.insert(0, self.texts["enter_command"])
        self.cmd_entry.bind("<Return>", self.execute_command)
        self.cmd_entry.bind("<FocusIn>", self.clear_cmd_placeholder)
        self.cmd_entry.bind("<Up>", self.cmd_history_up)
        self.cmd_entry.bind("<Down>", self.cmd_history_down)
        
        execute_btn = self.create_button(
            input_frame,
            text=self.texts["execute"],
            command=self.execute_command,
            bg=self.COLORS["accent"],
            fg="white",
            font=("Microsoft YaHei UI", 10, "bold"),
            padding=10
        )
        execute_btn.pack(side="left", padx=(0, 10))
        
        # 命令输出区域
        output_frame = tk.Frame(frame, bg=self.COLORS["bg"])
        output_frame.pack(fill="both", expand=True)
        
        # 添加边框
        output_border = tk.Frame(output_frame, bg=self.COLORS["border"])
        output_border.pack(fill="both", expand=True, padx=0, pady=0)
        
        self.cmd_output = scrolledtext.ScrolledText(
            output_border,
            font=("Consolas", 10),
            bg="black",
            fg="#00ff00",
            insertbackground="white",
            relief="flat",
            borderwidth=0,
            highlightthickness=0
        )
        self.cmd_output.pack(fill="both", expand=True)
        
        # 更新工作目录显示
        self.update_cmd_dir()
        
        # 显示初始信息
        self.cmd_output.config(state="normal")
        self.cmd_output.insert("end", "WebTool v6.0 命令行终端\n")
        self.cmd_output.insert("end", "=" * 50 + "\n")
        self.cmd_output.insert("end", f"系统: {platform.system()} {platform.release()}\n")
        self.cmd_output.insert("end", f"Python: {platform.python_version()}\n")
        self.cmd_output.insert("end", f"工作目录: {os.getcwd()}\n")
        self.cmd_output.insert("end", "=" * 50 + "\n\n")
        self.cmd_output.insert("end", "提示: 输入 'help' 查看可用命令\n\n")
        self.cmd_output.config(state="disabled")
    
    def create_changelog_tab(self):
        """创建更新日志标签页"""
        frame = self.tab_contents[4]
        
        changelog_text = scrolledtext.ScrolledText(
            frame,
            font=("Microsoft YaHei UI", 10),
            bg=self.COLORS["text_bg"],
            fg="white",
            relief="flat",
            wrap="word",
            borderwidth=0,
            highlightthickness=0
        )
        changelog_text.pack(fill="both", expand=True, padx=0, pady=0)
        
        changelog_content = """WebTool v7.0 更新日志
========================

版本 7.0.0-Bata 运行中
-------------------
• 新增服务器信息和服务获取字典
• 纠正功能名称误导问题
• 优化体验，去除了Ctrl + C组合键问题
• 
• 解决了部分问题
• 性能优化



版本 6.0.0
-------------------
• 优化的界面布局和用户体验
• 新增服务器信息识别功能，支持用户自添加服务器信息
• 提供已知的Web服务器官网链接和下载地址
• 解决程序锁文件处理问题
• 解决了部分已知问题
• 提升整体性能和稳定性


版本 5.0.0
-------------------
• 修复了多窗口问题
• 改进了日志导出功能
• 优化了界面布局和颜色
• 增加了详细的网络分析
• 改进了网页预览功能

版本 4.0.0
-------------------
• 全新的现代化UI设计
• 支持多种日志导出格式
• 内置网络诊断工具
• 管理员命令行终端
• 自动DPI感知支持
• 多语言界面支持

主要特性:
--------
1. 🌐 网络协议分析 (HTTP/HTTPS/TCP/UDP/WOL)
2. 🔍 详细的连接过程显示
3. 📊 多种日志导出格式 (TXT/HTML/ZIP/7Z/WTL)
4. 🛠️ 网络诊断工具 (Ping/路由追踪/端口扫描)
5. 💻 内置管理员命令行
6. 🎨 现代化科技风界面
7. 🌍 多语言支持 (中文/英文)
8. 🖥️ 服务器信息识别与展示

技术改进:
--------
• 使用自定义标签页控件
• 改进的颜色编码系统
• 优化的性能表现
• 更好的错误处理
• 增强的数据导出功能
• 服务器信息数据库系统

系统要求:
--------
• Windows 7/8/10/11
• Python 3.6+
• 管理员权限(部分功能)
• PIL/Pillow库（用于服务器图标）

开发团队: Silent Studio
联系: SilentStudio@feedback.email.com
更新日期: 2025年12月9日

注意事项:
--------
• 部分网络功能需要管理员权限
• 加密格式(WTL/WEBTOOL)仅本软件可读取
• 建议定期导出重要日志数据
• 服务器图标需要网络连接下载
"""
        
        changelog_text.insert("1.0", changelog_content)
        changelog_text.config(state="disabled")
    
    def create_section(self, parent, title):
        """创建带标题的区块"""
        section_frame = tk.Frame(parent, bg=self.COLORS["bg"])
        section_frame.pack(fill="x", pady=(0, 15))
        
        title_label = tk.Label(
            section_frame,
            text=title,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg=self.COLORS["bg"],
            fg=self.COLORS["fg"]
        )
        title_label.pack(anchor="w", pady=(0, 10))
        
        content_frame = tk.Frame(section_frame, bg=self.COLORS["bg_lighter"], relief="flat", bd=1)
        content_frame.pack(fill="x")
        
        return content_frame
    
    def create_button(self, parent, text, command, bg, fg="white", font=None, padding=8):
        """创建现代化按钮"""
        if font is None:
            font = ("Microsoft YaHei UI", 10)
        
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            font=font,
            bg=bg,
            fg=fg,
            activebackground=self.COLORS["button_hover"],
            activeforeground=fg,
            relief="flat",
            bd=0,
            padx=padding,
            pady=padding//2,
            cursor="hand2"
        )
        
        def on_enter(e):
            if btn['state'] != 'disabled':
                btn['bg'] = self.darken_color(bg, 20)
        
        def on_leave(e):
            if btn['state'] != 'disabled':
                btn['bg'] = bg
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
        return btn
    
    def darken_color(self, color, percent):
        """使颜色变暗"""
        if color.startswith('#'):
            color = color[1:]
        
        r, g, b = int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)
        
        r = max(0, r - int(r * percent / 100))
        g = max(0, g - int(g * percent / 100))
        b = max(0, b - int(b * percent / 100))
        
        return f"#{r:02x}{g:02x}{b:02x}"
    
    def setup_log_tags(self):
        """设置日志标签颜色"""
        for level, color in self.LOG_COLORS.items():
            self.log_text.tag_config(level, foreground=color)
            self.log_text.tag_config(f"BOLD_{level}", foreground=color, font=("Consolas", 10, "bold"))
    
    def update_network_info(self):
        """更新网络信息"""
        try:
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            self.local_ip_value.config(text=f"{local_ip} ({hostname})")
        except:
            self.local_ip_value.config(text="获取失败")
        
        threading.Thread(target=self.get_public_ip, daemon=True).start()
    
    def get_public_ip(self):
        """获取公网IP"""
        try:
            response = requests.get("https://api.ipify.org?format=json", timeout=5)
            public_ip = response.json()["ip"]
            self.root.after(0, lambda: self.public_ip_value.config(text=public_ip))
        except:
            self.root.after(0, lambda: self.public_ip_value.config(text="获取失败"))
    
    # ========== 核心功能 ==========
    
    def log_message(self, message, level="INFO"):
        """添加彩色日志消息"""
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        
        color = self.LOG_COLORS.get(level, self.COLORS["fg"])
        
        formatted_msg = f"[{timestamp}] [{level}] {message}\n"
        
        log_entry = {
            "timestamp": timestamp,
            "level": level,
            "message": message,
            "full_message": formatted_msg
        }
        self.log_data.append(log_entry)
        
        self.log_text.config(state="normal")
        self.log_text.insert("end", f"[{timestamp}] ", "INFO")
        self.log_text.insert("end", f"[{level}] ", level)
        self.log_text.insert("end", f"{message}\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")
        
        # 检测服务器信息
        if level == "接收" and "Server:" in message:
            self.detect_server_from_log(message)
        
        self.root.update()
    
    def detect_server_from_log(self, log_message):
        """从日志消息中检测服务器信息"""
        try:
            # 提取Server头内容
            server_match = re.search(r'Server:\s*([^\r\n]+)', log_message, re.IGNORECASE)
            if server_match:
                server_string = server_match.group(1).strip()
                self.log_message(f"检测到服务器信息: {server_string}", "SERVER")
                
                # 在新线程中处理服务器识别
                threading.Thread(target=self.identify_server, args=(server_string,), daemon=True).start()
        except Exception as e:
            self.log_message(f"服务器检测失败: {str(e)}", "ERROR")
    
    def identify_server(self, server_string):
        """识别服务器类型"""
        try:
            # 使用增强识别
            server_key, server_info, version, cleaned_string = self.enhanced_identify_server(server_string)
            
            if server_key:
                # 检查是否在数据库中
                    info = self.SERVER_DATABASE[server_key]
                    if info:
                        # 在主线程中更新服务器信息显示
                        self.root.after(0, lambda: self.update_server_info(
                            server_key, info, version, cleaned_string
                        ))
                    else:
                        # 创建临时信息
                        temp_info = {
                            "logo_url": "",
                            "name": server_key,
                            "versions": [version] if version else ["未知"],
                            "website": "",
                            "download": "",
                            "description": f"识别的服务器: {cleaned_string}",
                            "color": self.COLORS["accent"]
                        }
                        self.root.after(0, lambda: self.update_server_info(
                            server_key, temp_info, version, cleaned_string
                        ))
            else:
                # 未知服务器
                self.root.after(0, lambda: self.update_unknown_server_info(server_string))
                
        except Exception as e:
            self.log_message(f"服务器识别失败: {str(e)}", "ERROR")
    
    def load_server_icon(self, logo_url, max_size=(80, 80)):
        """加载服务器图标（按比例缩放）"""
        try:
            # 检查URL是否有效
            if not logo_url or not logo_url.startswith(('http://', 'https://')):
                self.log_message(f"无效的图标URL: {logo_url}", "WARNING")
                return None
            
            # 检查缓存目录
            cache_dir = os.path.join(self.data_dir, "server_icons")
            os.makedirs(cache_dir, exist_ok=True)
            
            # 生成缓存文件名（包含尺寸信息）
            cache_key = f"{logo_url}_{max_size[0]}x{max_size[1]}"
            filename = hashlib.md5(cache_key.encode()).hexdigest() + ".png"
            cache_path = os.path.join(cache_dir, filename)
            
            # 检查缓存文件是否存在且未过期（30天）
            if os.path.exists(cache_path):
                file_time = os.path.getmtime(cache_path)
                if time.time() - file_time < 30 * 24 * 3600:  # 30天缓存
                    try:
                        img = Image.open(cache_path)
                        photo = ImageTk.PhotoImage(img)
                        return photo
                    except Exception as e:
                        self.log_message(f"读取缓存图标失败: {str(e)}", "WARNING")
                        # 删除损坏的缓存文件
                        try:
                            os.remove(cache_path)
                        except:
                            pass
            
            # 从网络下载
            self.log_message(f"正在下载服务器图标: {logo_url}", "INFO")
            
            # 设置请求头和超时
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            }
            
            try:
                response = requests.get(logo_url, headers=headers, timeout=10, verify=False)
                
                if response.status_code != 200:
                    self.log_message(f"下载图标失败: HTTP {response.status_code}", "WARNING")
                    return None
                
                # 检查内容类型
                content_type = response.headers.get('content-type', '').lower()
                if not any(img_type in content_type for img_type in ['image/png', 'image/jpeg', 'image/jpg', 'image/gif', 'image/webp']):
                    self.log_message(f"不支持的图片格式: {content_type}", "WARNING")
                    return None
                
                # 加载图片
                img = Image.open(io.BytesIO(response.content))
                
                # 转换为RGBA模式以支持透明度
                if img.mode not in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGBA')
                
                # 按比例缩放
                img_width, img_height = img.size
                
                if img_width > max_size[0] or img_height > max_size[1]:
                    # 计算缩放比例
                    width_ratio = max_size[0] / img_width
                    height_ratio = max_size[1] / img_height
                    scale_ratio = min(width_ratio, height_ratio)
                    
                    # 计算新尺寸
                    new_width = int(img_width * scale_ratio)
                    new_height = int(img_height * scale_ratio)
                    
                    # 保持图片质量
                    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
                # 保存到缓存
                try:
                    img.save(cache_path, 'PNG', optimize=True)
                except Exception as e:
                    self.log_message(f"保存图标缓存失败: {str(e)}", "WARNING")
                
                photo = ImageTk.PhotoImage(img)
                return photo
                
            except requests.exceptions.Timeout:
                self.log_message(f"下载图标超时: {logo_url}", "WARNING")
                return None
            except requests.exceptions.RequestException as e:
                self.log_message(f"下载图标请求错误: {str(e)}", "WARNING")
                return None
                
        except Exception as e:
            self.log_message(f"图标加载失败: {str(e)}", "WARNING")
            return None
    
    def get_icon_dimensions(self, logo_url):
        """获取图标尺寸信息（用于调试）"""
        try:
            if not logo_url or not logo_url.startswith(('http://', 'https://')):
                return "无效URL"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            }
            
            response = requests.get(logo_url, headers=headers, timeout=5, verify=False, stream=True)
            
            if response.status_code == 200:
                # 只读取前100KB来判断图片尺寸
                img_data = io.BytesIO(response.content[:100000])
                img = Image.open(img_data)
                width, height = img.size
                return f"{width}x{height}"
            
            return f"HTTP {response.status_code}"
        except Exception as e:
            return f"错误: {str(e)}"
    
    def update_server_info(self, server_key, server_info, version, original_string):
        """更新服务器信息显示"""
        try:
            # 清除现有内容
            self.server_content_label.pack_forget()
            if hasattr(self, 'server_detail_frame') and self.server_detail_frame.winfo_exists():
                self.server_detail_frame.pack_forget()
            
            # 创建新的服务器信息框架
            self.server_detail_frame = tk.Frame(self.server_content_label.master, bg=self.COLORS["bg_lighter"])
            self.server_detail_frame.pack(fill="both", expand=True)
            
            # 图标区域 - 先显示加载中的状态
            icon_frame = tk.Frame(self.server_detail_frame, bg=self.COLORS["bg_lighter"])
            icon_frame.pack(fill="x", pady=(0, 10))
            
            loading_label = tk.Label(
                icon_frame,
                text="⏳",
                font=("Microsoft YaHei UI", 32),
                bg=self.COLORS["bg_lighter"],
                fg="#888888"
            )
            loading_label.pack(pady=5)
            
            # 异步加载图标
            def load_icon_async():
                icon = self.load_server_icon(server_info["logo_url"], max_size=(80, 80))
                if icon:
                    self.server_icons[server_key] = icon  # 缓存图标
                    self.root.after(0, lambda: self.display_server_icon_with_loading(icon_frame, loading_label, icon, server_info))
                else:
                    # 使用默认图标
                    self.root.after(0, lambda: self.display_server_icon_with_loading(icon_frame, loading_label, None, server_info))
            
            threading.Thread(target=load_icon_async, daemon=True).start()
            
            # 服务器名称
            name_label = tk.Label(
                self.server_detail_frame,
                text=server_info["name"],
                font=("Microsoft YaHei UI", 16, "bold"),
                bg=self.COLORS["bg_lighter"],
                fg=server_info.get("color", self.COLORS["fg"]),
                wraplength=280,
                justify="center"
            )
            name_label.pack(pady=(0, 5))
            
            # 版本信息
            version_text = f"{self.texts['version']}: {version if version else server_info['versions'][0]}"
            version_label = tk.Label(
                self.server_detail_frame,
                text=version_text,
                font=("Microsoft YaHei UI", 11),
                bg=self.COLORS["bg_lighter"],
                fg="#888888"
            )
            version_label.pack(pady=(0, 10))
            
            # 分割线
            sep = tk.Frame(self.server_detail_frame, height=1, bg=self.COLORS["border"])
            sep.pack(fill="x", pady=5)
            
            # 描述信息
            desc_label = tk.Label(
                self.server_detail_frame,
                text=server_info["description"],
                font=("Microsoft YaHei UI", 10),
                bg=self.COLORS["bg_lighter"],
                fg="#cccccc",
                wraplength=280,
                justify="left"
            )
            desc_label.pack(pady=10)
            
            # 按钮框架
            button_frame = tk.Frame(self.server_detail_frame, bg=self.COLORS["bg_lighter"])
            button_frame.pack(fill="x", pady=(10, 0))
            
            # 官网按钮
            website_btn = self.create_button(
                button_frame,
                text=f"🌐 {self.texts['website']}",
                command=lambda: webbrowser.open(server_info["website"]),
                bg=server_info.get("color", self.COLORS["accent"]),
                fg="white",
                font=("Microsoft YaHei UI", 9),
                padding=6
            )
            website_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
            
            # 下载按钮
            download_btn = self.create_button(
                button_frame,
                text=f"⬇ {self.texts['download']}",
                command=lambda: webbrowser.open(server_info["download"]),
                bg=self.COLORS["accent_dark"],
                fg="white",
                font=("Microsoft YaHei UI", 9),
                padding=6
            )
            download_btn.pack(side="left", fill="x", expand=True)

            # 添加技术标签
            if server_key:
                tags = self.get_server_tags(server_key, original_string)
                if tags:
                    tags_frame = tk.Frame(self.server_detail_frame, bg=self.COLORS["bg_lighter"])
                    tags_frame.pack(pady=(5, 10))
                
                    for tag in tags[:5]:  # 最多显示5个标签
                        tag_label = tk.Label(
                            tags_frame,
                            text=f" #{tag}",
                            font=("Microsoft YaHei UI", 8),
                            bg=self.COLORS["bg_lighter"],
                            fg="#888888",
                            padx=4,
                            pady=1
                        )
                        tag_label.pack(side="left", padx=2)
            
            # 原始服务器字符串
            original_label = tk.Label(
                self.server_detail_frame,
                text=f"原始: {original_string[:50]}...",
                font=("Consolas", 8),
                bg=self.COLORS["bg_lighter"],
                fg="#666666",
                wraplength=280,
                justify="left"
            )
            original_label.pack(pady=(10, 0))
            
            # 保存当前服务器信息
            self.current_server = {
                "key": server_key,
                "info": server_info,
                "version": version,
                "original": original_string
            }
            
        except Exception as e:
            self.log_message(f"更新服务器信息失败: {str(e)}", "ERROR")

    def get_server_tags(self, server_key, server_string):
        """获取服务器技术标签"""
        tags = []
        
        # 根据服务器类型添加标签
        if any(x in server_key.lower() for x in ['nginx', 'apache', 'iis', 'openresty']):
            tags.append("Web服务器")
        
        if any(x in server_key.lower() for x in ['cloudflare', 'cdn', 'cloudfront', 'volc']):
            tags.append("CDN")
            tags.append("反向代理")
        
        if any(x in server_key.lower() for x in ['tengine', 'haproxy']):
            tags.append("负载均衡")
        
        if any(x in server_key.lower() for x in ['node', 'tomcat', 'jetty']):
            tags.append("应用服务器")
        
        # 分析版本信息
        if re.search(r'tls', server_string, re.IGNORECASE):
            tags.append("TLS")
        
        if re.search(r'http/\d', server_string, re.IGNORECASE):
            tags.append("HTTP/2" if "2" in server_string else "HTTP/1.1")
        
        # 分析操作系统
        if re.search(r'ubuntu|debian|centos', server_string, re.IGNORECASE):
            tags.append("Linux")
        elif re.search(r'windows', server_string, re.IGNORECASE):
            tags.append("Windows")
        
        return tags
    
    def suggest_server_info(self, server_string):
        """根据常见模式建议服务器信息"""
        suggestions = []
        
        # 检查是否为CDN
        cdn_patterns = [
            (r'^(cw|cfs|cdn|edge)$', "可能是CDN或反向代理服务器"),
            (r'[a-z]{2,3}\d+-', "可能是云服务商的CDN节点"),
            (r'\.cdn\.', "CDN服务"),
            (r'\d+\.\d+\.\d+\.\d+', "可能是IP地址，而不是服务器软件"),
        ]
        
        for pattern, suggestion in cdn_patterns:
            if re.search(pattern, server_string, re.IGNORECASE):
                suggestions.append(suggestion)
        
        # 检查是否为负载均衡器
        lb_patterns = [
            (r'lb[-\d]', "负载均衡器"),
            (r'^slb$', "软件负载均衡"),
            (r'balancer', "负载均衡"),
        ]
        
        for pattern, suggestion in lb_patterns:
            if re.search(pattern, server_string, re.IGNORECASE):
                suggestions.append(suggestion)
        
        return suggestions if suggestions else ["未知服务器类型"]

    def display_server_icon(self, parent, icon):
        """显示服务器图标"""
        if icon:
            icon_label = tk.Label(
                parent,
                image=icon,
                bg=self.COLORS["bg_lighter"]
            )
            icon_label.image = icon  # 保持引用
            icon_label.pack(pady=5)
        else:
            # 显示默认图标
            default_label = tk.Label(
                parent,
                text="🖥️",
                font=("Microsoft YaHei UI", 48),
                bg=self.COLORS["bg_lighter"],
                fg=self.COLORS["accent"]
            )
            default_label.pack(pady=5)
    
    def display_server_icon_with_loading(self, parent, loading_label, icon, server_info):
        """显示服务器图标并移除加载状态"""
        loading_label.destroy()
        
        if icon:
            icon_label = tk.Label(
                parent,
                image=icon,
                bg=self.COLORS["bg_lighter"]
            )
            icon_label.image = icon  # 保持引用
            icon_label.pack(pady=5)
        else:
            # 显示默认图标
            default_label = tk.Label(
                parent,
                text="🖥️",
                font=("Microsoft YaHei UI", 48),
                bg=self.COLORS["bg_lighter"],
                fg=server_info.get("color", self.COLORS["accent"])
            )
            default_label.pack(pady=5)
    
    def update_unknown_server_info(self, server_string):
        """更新未知服务器信息显示"""
        try:
            # 清除现有内容
            self.server_content_label.pack_forget()
            if hasattr(self, 'server_detail_frame') and self.server_detail_frame.winfo_exists():
                self.server_detail_frame.pack_forget()
            
            # 创建新的服务器信息框架
            self.server_detail_frame = tk.Frame(self.server_content_label.master, bg=self.COLORS["bg_lighter"])
            self.server_detail_frame.pack(fill="both", expand=True)
            
            # 未知服务器图标
            unknown_icon = tk.Label(
                self.server_detail_frame,
                text="❓",
                font=("Microsoft YaHei UI", 48),
                bg=self.COLORS["bg_lighter"],
                fg="#888888"
            )
            unknown_icon.pack(pady=10)
            
            # 未知服务器名称
            name_label = tk.Label(
                self.server_detail_frame,
                text=self.texts["unknown_server"],
                font=("Microsoft YaHei UI", 16, "bold"),
                bg=self.COLORS["bg_lighter"],
                fg="#888888"
            )
            name_label.pack(pady=(0, 10))
            
            # 服务器字符串
            string_label = tk.Label(
                self.server_detail_frame,
                text=server_string,
                font=("Consolas", 10),
                bg=self.COLORS["bg_lighter"],
                fg="#cccccc",
                wraplength=280,
                justify="center"
            )
            string_label.pack(pady=10)
            
            # 分割线
            sep = tk.Frame(self.server_detail_frame, height=1, bg=self.COLORS["border"])
            sep.pack(fill="x", pady=10)
            
            # 显示识别建议
            suggestions = self.suggest_server_info(server_string)
            if suggestions:
                suggestions_label = tk.Label(
                    self.server_detail_frame,
                    text="识别建议:\n" + "\n".join([f"• {s}" for s in suggestions[:3]]),
                    font=("Microsoft YaHei UI", 9),
                    bg=self.COLORS["bg_lighter"],
                    fg="#ffcc00",
                    wraplength=280,
                    justify="left"
                )
                suggestions_label.pack(pady=(10, 5))
            
            # 提示信息
            tip_label = tk.Label(
                self.server_detail_frame,
                text="此服务器不在数据库中\n您可以手动添加到配置文件",
                font=("Microsoft YaHei UI", 10),
                bg=self.COLORS["bg_lighter"],
                fg="#888888",
                wraplength=280,
                justify="center"
            )
            tip_label.pack(pady=10)
            
            # 添加按钮
            add_btn = self.create_button(
                self.server_detail_frame,
                text="📝 添加服务器信息",
                command=lambda: self.add_server_to_config(server_string),
                bg=self.COLORS["accent"],
                fg="white",
                font=("Microsoft YaHei UI", 10),
                padding=8
            )
            add_btn.pack(pady=(10, 0))
            
            # 清除当前服务器信息
            self.current_server = None
            
        except Exception as e:
            self.log_message(f"更新未知服务器信息失败: {str(e)}", "ERROR")
    
    def add_server_to_config(self, server_string):
        """添加服务器到配置文件"""
        try:
            # 创建添加服务器窗口
            add_window = tk.Toplevel(self.root)
            add_window.title("添加服务器信息")
            add_window.geometry("500x600")
            add_window.configure(bg=self.COLORS["bg"])
            add_window.resizable(False, False)
            
            # 居中显示
            add_window.transient(self.root)
            add_window.grab_set()
            
            # 标题
            title_label = tk.Label(
                add_window,
                text="添加新服务器信息",
                font=("Microsoft YaHei UI", 16, "bold"),
                bg=self.COLORS["bg"],
                fg=self.COLORS["fg"]
            )
            title_label.pack(pady=20)
            
            # 表单框架
            form_frame = tk.Frame(add_window, bg=self.COLORS["bg"])
            form_frame.pack(fill="both", expand=True, padx=20)
            
            # 表单字段
            fields = [
                ("检测到的服务器字符串", "server_string", server_string, True),
                ("服务器标识（关键字段）", "server_key", "", False),
                ("服务器名称", "name", "", False),
                ("Logo URL", "logo_url", "", False),
                ("版本（逗号分隔）", "versions", "1.0, 2.0", False),
                ("官网", "website", "", False),
                ("下载地址", "download", "", False),
                ("描述", "description", "", False),
                ("主题颜色", "color", "#007acc", False)
            ]
            
            entries = {}
            for i, (label_text, field_name, default_value, readonly) in enumerate(fields):
                frame = tk.Frame(form_frame, bg=self.COLORS["bg"])
                frame.pack(fill="x", pady=5)
                
                label = tk.Label(
                    frame,
                    text=label_text,
                    font=("Microsoft YaHei UI", 10),
                    bg=self.COLORS["bg"],
                    fg=self.COLORS["fg"],
                    width=20,
                    anchor="w"
                )
                label.pack(side="left", padx=(0, 10))
                
                if field_name == "description":
                    entry = scrolledtext.ScrolledText(
                        frame,
                        height=4,
                        font=("Microsoft YaHei UI", 9),
                        bg=self.COLORS["text_bg"],
                        fg="white",
                        relief="flat"
                    )
                    entry.insert("1.0", default_value)
                    entry.pack(side="left", fill="x", expand=True)
                else:
                    entry = tk.Entry(
                        frame,
                        font=("Microsoft YaHei UI", 10),
                        bg=self.COLORS["text_bg"],
                        fg="white",
                        relief="flat"
                    )
                    entry.insert(0, default_value)
                    if readonly:
                        entry.config(state="readonly")
                    entry.pack(side="left", fill="x", expand=True)
                
                entries[field_name] = entry
            
            # 按钮框架
            button_frame = tk.Frame(add_window, bg=self.COLORS["bg"])
            button_frame.pack(fill="x", pady=20, padx=20)
            
            def save_server():
                try:
                    server_data = {}
                    for field_name, entry in entries.items():
                        if field_name == "description":
                            value = entry.get("1.0", "end-1c").strip()
                        else:
                            value = entry.get().strip()
                        
                        if field_name == "versions":
                            value = [v.strip() for v in value.split(",")]
                        
                        server_data[field_name] = value
                    
                    # 验证必要字段
                    if not server_data.get("server_key"):
                        messagebox.showerror("错误", "服务器标识不能为空")
                        return
                    
                    if not server_data.get("name"):
                        messagebox.showerror("错误", "服务器名称不能为空")
                        return
                    
                    # 保存到配置文件
                    config_path = os.path.join(self.data_dir, "custom_servers.json")
                    custom_servers = {}
                    
                    if os.path.exists(config_path):
                        with open(config_path, "r", encoding="utf-8") as f:
                            custom_servers = json.load(f)
                    
                    server_key = server_data["server_key"]
                    custom_servers[server_key] = {
                        "logo_url": server_data["logo_url"],
                        "name": server_data["name"],
                        "versions": server_data["versions"],
                        "website": server_data["website"],
                        "download": server_data["download"],
                        "description": server_data["description"],
                        "color": server_data["color"]
                    }
                    
                    with open(config_path, "w", encoding="utf-8") as f:
                        json.dump(custom_servers, f, indent=2, ensure_ascii=False)
                    
                    # 更新内存中的数据库
                    self.SERVER_DATABASE[server_key] = custom_servers[server_key]
                    
                    messagebox.showinfo("成功", "服务器信息已保存")
                    add_window.destroy()
                    
                    # 重新识别服务器
                    self.identify_server(server_string)
                    
                except Exception as e:
                    messagebox.showerror("错误", f"保存失败: {str(e)}")
            
            save_btn = self.create_button(
                button_frame,
                text="💾 保存",
                command=save_server,
                bg=self.COLORS["success"],
                fg="white",
                font=("Microsoft YaHei UI", 11, "bold"),
                padding=10
            )
            save_btn.pack(side="left", fill="x", expand=True, padx=(0, 10))
            
            cancel_btn = self.create_button(
                button_frame,
                text="取消",
                command=add_window.destroy,
                bg=self.COLORS["error"],
                fg="white",
                font=("Microsoft YaHei UI", 11),
                padding=10
            )
            cancel_btn.pack(side="left", fill="x", expand=True)
            
        except Exception as e:
            messagebox.showerror("错误", f"创建添加窗口失败: {str(e)}")
    
    def update_status(self, message):
        """更新状态栏"""
        self.status_bar.config(text=message)
        
        if "就绪" in message or "Ready" in message:
            self.network_status.config(fg=self.COLORS["success"])
        elif "分析中" in message or "Analyzing" in message:
            self.network_status.config(fg=self.COLORS["warning"])
        elif "失败" in message or "Failed" in message:
            self.network_status.config(fg=self.COLORS["error"])
        
        self.root.update()
    
    def on_protocol_change(self, *args):
        """协议选择变化"""
        protocol = self.protocol_var.get()
        if protocol in ["网页浏览", "Web Browse"]:
            self.select_tab(1)
    
    def change_language(self, event=None):
        """切换语言"""
        lang_map = {"中文": "zh", "Chinese": "zh", "English": "en"}
        self.current_lang = lang_map[self.lang_var.get()]
        self.texts = self.languages[self.current_lang]
        self.update_ui_text()
    
    def update_ui_text(self):
        """更新UI文本"""
        self.title_label.config(text=self.texts["title"])
        self.subtitle_label.config(text=self.texts["subtitle"])
        self.analyze_btn.config(text=self.texts["start_analysis"])
        self.browse_btn.config(text=self.texts["open_browser"])
        self.ping_btn.config(text=self.texts["ping_test"])
        self.trace_btn.config(text=self.texts["trace_route"])
        
        for i, tab_name in enumerate(self.texts["tabs"]):
            self.tab_buttons[i].config(text=tab_name)
        
        self.update_status(self.texts["status_ready"])
    
    # ========== 日志管理 ==========
    
    def clear_log(self):
        """清空日志"""
        self.log_text.config(state="normal")
        self.log_text.delete(1.0, "end")
        self.log_text.config(state="disabled")
        self.log_data.clear()
        self.log_message("日志已清空", "INFO")
    
    def copy_log(self):
        """复制日志"""
        content = self.log_text.get(1.0, "end-1c")
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        messagebox.showinfo(self.texts["msg_success"], "日志已复制到剪贴板")
    
    def export_log_menu(self):
        """显示导出日志菜单"""
        menu = tk.Menu(self.root, tearoff=0, bg=self.COLORS["bg_lighter"], fg="white")
        
        for format_type, (label, _) in self.EXPORT_FORMATS.items():
            menu.add_command(
                label=label,
                command=lambda fmt=format_type: self.export_log(fmt),
                background=self.COLORS["bg_lighter"],
                foreground="white"
            )
        
        x, y = self.root.winfo_pointerxy()
        menu.tk_popup(x, y)
    
    def export_log(self, format_type):
        """导出日志"""
        if not self.log_data:
            messagebox.showwarning("警告", "没有日志数据可导出")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        export_dir = os.path.join(self.data_dir, "exports", format_type)
        os.makedirs(export_dir, exist_ok=True)
        
        filename = f"webtool_log_{timestamp}.{format_type}"
        filepath = os.path.join(export_dir, filename)
        
        try:
            export_methods = {
                "txt": self.export_txt,
                "html": self.export_html,
                "zip": self.export_zip,
                "wtl": self.export_encrypted,
                "webtool": self.export_encrypted
            }
            
            if format_type in export_methods:
                if format_type in ["wtl", "webtool"]:
                    export_methods[format_type](filepath, format_type)
                else:
                    export_methods[format_type](filepath)
            
            msg = self.texts["msg_export_success"].format(path=filepath)
            result = messagebox.askyesno("导出成功", f"{msg}\n\n是否打开所在文件夹？")
            
            if result:
                if platform.system() == "Windows":
                    os.startfile(export_dir)
                elif platform.system() == "Darwin":
                    subprocess.run(["open", export_dir])
                else:
                    subprocess.run(["xdg-open", export_dir])
            
        except Exception as e:
            messagebox.showerror("导出失败", f"导出时发生错误：{str(e)}")
    
    def export_txt(self, filepath):
        """导出为TXT格式"""
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("=" * 60 + "\n")
            f.write("WebTool v6.0 日志导出\n")
            f.write("=" * 60 + "\n")
            f.write(f"导出时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"日志条目: {len(self.log_data)}\n")
            f.write("=" * 60 + "\n\n")
            
            for entry in self.log_data:
                f.write(entry["full_message"])
        
        self.log_message(f"日志已导出为TXT: {filepath}", "INFO")
    
    def export_html(self, filepath):
        """导出为HTML格式"""
        html_content = self.generate_html_content()
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        self.log_message(f"日志已导出为HTML: {filepath}", "INFO")
    
    def generate_html_content(self):
        """生成HTML内容"""
        level_counts = defaultdict(int)
        for entry in self.log_data:
            level_counts[entry["level"]] += 1
        
        html_template = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WebTool v6.0 日志报告</title>
    <style>
        /* CSS样式保持不变，与之前相同 */
        {self.get_html_css()}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌐 WebTool v6.0 日志报告</h1>
            <div class="subtitle">高级网络诊断与网页浏览工具</div>
            <div class="meta">
                <span>生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span>
                <span>日志条目: {len(self.log_data)}</span>
                <span>软件版本: v6.0.0</span>
            </div>
        </div>
        
        <div class="tabs">
            <div class="tab active" onclick="switchTab('logs')">📝 日志详情</div>
            <div class="tab" onclick="switchTab('stats')">📊 统计数据</div>
            <div class="tab" onclick="switchTab('summary')">📋 报告摘要</div>
        </div>
        
        <div id="logs" class="tab-content active">
            <h2 style="color: #00ffcc; margin-bottom: 15px;">📝 详细日志记录</h2>
            <div class="log-container">
"""
        
        for entry in self.log_data:
            html_template += f"""
                <div class="log-entry">
                    <span class="timestamp">[{entry['timestamp']}]</span>
                    <span class="level level-{entry['level']}">{entry['level']}</span>
                    <span class="message">{html.escape(entry['message'])}</span>
                </div>
            """
        
        html_template += f"""
            </div>
        </div>
        
        <div id="stats" class="tab-content">
            <h2 style="color: #00ffcc; margin-bottom: 20px;">📊 统计分析</h2>
            <div class="stats-grid">
                <div class="stat-box">
                    <div class="stat-label">总日志数</div>
                    <div class="stat-value">{len(self.log_data)}</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">信息日志</div>
                    <div class="stat-value">{level_counts.get('INFO', 0)}</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">错误日志</div>
                    <div class="stat-value">{level_counts.get('ERROR', 0)}</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">警告日志</div>
                    <div class="stat-value">{level_counts.get('WARNING', 0)}</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">成功日志</div>
                    <div class="stat-value">{level_counts.get('SUCCESS', 0)}</div>
                </div>
                <div class="stat-box">
                    <div class="stat-label">网络日志</div>
                    <div class="stat-value">{level_counts.get('HTTP', 0) + level_counts.get('HTTPS', 0) + level_counts.get('TCP', 0) + level_counts.get('UDP', 0)}</div>
                </div>
            </div>
        </div>
        
        <div id="summary" class="tab-content">
            <div class="summary">
                <h3>📋 报告摘要</h3>
                <p>本报告由 WebTool 自动生成，包含完整的网络分析日志记录。</p>
                <p>报告时间范围: {self.log_data[0]['timestamp'] if self.log_data else 'N/A'} 至 {self.log_data[-1]['timestamp'] if self.log_data else 'N/A'}</p>
                <p>错误率: {(level_counts.get('ERROR', 0) / len(self.log_data) * 100 if self.log_data else 0):.1f}%</p>
                <p>成功操作: {level_counts.get('SUCCESS', 0)} 次</p>
                <p>网络请求: {level_counts.get('HTTP', 0) + level_counts.get('HTTPS', 0)} 次</p>
                <p>诊断测试: {level_counts.get('PING', 0) + level_counts.get('TRACE', 0)} 次</p>
            </div>
        </div>
        
        <div class="footer">
            <p>© 2025 WebTool v6.0 | Silent Studio | 本报告仅供参考</p>
            <p>生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    </div>
    
    <script>
        function switchTab(tabName) {{
            document.querySelectorAll('.tab-content').forEach(tab => {{
                tab.classList.remove('active');
            }});
            
            document.querySelectorAll('.tab').forEach(tab => {{
                tab.classList.remove('active');
            }});
            
            document.getElementById(tabName).classList.add('active');
            event.target.classList.add('active');
        }}
        
        document.querySelectorAll('.log-entry').forEach(entry => {{
            entry.addEventListener('click', function() {{
                this.style.transform = 'scale(0.98)';
                setTimeout(() => {{
                    this.style.transform = '';
                }}, 200);
            }});
        }});
    </script>
</body>
</html>
        """
        
        return html_template
    
    def get_html_css(self):
        """获取HTML CSS样式"""
        return """
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', 'Microsoft YaHei UI', Arial, sans-serif;
            background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%);
            color: #fff;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: rgba(30, 30, 30, 0.95);
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
            backdrop-filter: blur(10px);
        }
        
        .header {
            text-align: center;
            padding-bottom: 25px;
            margin-bottom: 30px;
            border-bottom: 2px solid #00ffcc;
            position: relative;
        }
        
        .header::after {
            content: '';
            position: absolute;
            bottom: -2px;
            left: 25%;
            width: 50%;
            height: 2px;
            background: linear-gradient(90deg, transparent, #00ffcc, transparent);
        }
        
        .header h1 {
            color: #00ffcc;
            font-size: 32px;
            margin-bottom: 10px;
            text-shadow: 0 0 10px rgba(0, 255, 204, 0.3);
        }
        
        .header .subtitle {
            color: #888;
            font-size: 16px;
            margin-bottom: 15px;
        }
        
        .header .meta {
            color: #666;
            font-size: 14px;
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
        }
        
        .tabs {
            display: flex;
            background: #2a2a2a;
            border-radius: 8px;
            margin-bottom: 25px;
            overflow: hidden;
            border: 1px solid #333;
        }
        
        .tab {
            padding: 14px 28px;
            cursor: pointer;
            transition: all 0.3s ease;
            border-right: 1px solid #1a1a1a;
            font-weight: 500;
            position: relative;
            overflow: hidden;
        }
        
        .tab:hover {
            background: #3a3a3a;
            transform: translateY(-1px);
        }
        
        .tab.active {
            background: linear-gradient(135deg, #007acc, #005a8c);
            color: white;
            box-shadow: 0 2px 8px rgba(0, 122, 204, 0.3);
        }
        
        .tab-content {
            display: none;
            animation: fadeIn 0.5s ease;
        }
        
        .tab-content.active {
            display: block;
        }
        
        .log-container {
            max-height: 600px;
            overflow-y: auto;
            padding-right: 10px;
        }
        
        .log-container::-webkit-scrollbar {
            width: 8px;
        }
        
        .log-container::-webkit-scrollbar-track {
            background: #1a1a1a;
            border-radius: 4px;
        }
        
        .log-container::-webkit-scrollbar-thumb {
            background: #007acc;
            border-radius: 4px;
        }
        
        .log-entry {
            padding: 12px 15px;
            margin: 8px 0;
            background: #1a1a1a;
            border-radius: 6px;
            border-left: 4px solid #007acc;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }
        
        .log-entry:hover {
            transform: translateX(5px);
            background: #2a2a2a;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        }
        
        .log-entry::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(0, 255, 204, 0.1), transparent);
            transition: left 0.5s ease;
        }
        
        .log-entry:hover::before {
            left: 100%;
        }
        
        .timestamp {
            color: #888;
            font-size: 0.9em;
            font-family: 'Consolas', monospace;
        }
        
        .level {
            font-weight: bold;
            padding: 3px 10px;
            border-radius: 4px;
            margin: 0 12px;
            font-size: 0.9em;
            display: inline-block;
            min-width: 60px;
            text-align: center;
        }
        
        .message {
            margin-left: 10px;
            line-height: 1.5;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .stat-box {
            background: linear-gradient(135deg, #1a1a1a, #2a2a2a);
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            border-top: 3px solid #007acc;
            transition: transform 0.3s ease;
        }
        
        .stat-box:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
        }
        
        .stat-value {
            font-size: 36px;
            font-weight: bold;
            color: #00ffcc;
            margin: 15px 0;
            text-shadow: 0 0 10px rgba(0, 255, 204, 0.3);
        }
        
        .stat-label {
            color: #888;
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .summary {
            background: linear-gradient(135deg, #1a1a1a, #2a2a2a);
            padding: 25px;
            border-radius: 10px;
            margin-top: 25px;
        }
        
        .summary h3 {
            color: #00ffcc;
            margin-bottom: 15px;
            font-size: 20px;
        }
        
        .summary p {
            line-height: 1.6;
            color: #ccc;
            margin-bottom: 10px;
        }
        
        .footer {
            text-align: center;
            margin-top: 40px;
            padding-top: 25px;
            border-top: 1px solid #333;
            color: #666;
            font-size: 14px;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .level-INFO { background: rgba(0, 204, 255, 0.2); color: #00ccff; border: 1px solid rgba(0, 204, 255, 0.3); }
        .level-ERROR { background: rgba(255, 85, 85, 0.2); color: #ff5555; border: 1px solid rgba(255, 85, 85, 0.3); }
        .level-WARNING { background: rgba(255, 153, 0, 0.2); color: #ff9900; border: 1px solid rgba(255, 153, 0, 0.3); }
        .level-DNS { background: rgba(102, 204, 255, 0.2); color: #66ccff; border: 1px solid rgba(102, 204, 255, 0.3); }
        .level-TCP { background: rgba(0, 204, 255, 0.2); color: #00ccff; border: 1px solid rgba(0, 204, 255, 0.3); }
        .level-UDP { background: rgba(255, 153, 102, 0.2); color: #ff9966; border: 1px solid rgba(255, 153, 102, 0.3); }
        .level-HTTP { background: rgba(0, 255, 153, 0.2); color: #00ff99; border: 1px solid rgba(0, 255, 153, 0.3); }
        .level-HTTPS { background: rgba(255, 204, 0, 0.2); color: #ffcc00; border: 1px solid rgba(255, 204, 0, 0.3); }
        .level-SUCCESS { background: rgba(0, 255, 153, 0.2); color: #00ff99; border: 1px solid rgba(0, 255, 153, 0.3); }
        """
    
    def export_zip(self, filepath):
        """导出为ZIP格式"""
        try:
            with zipfile.ZipFile(filepath, 'w', zipfile.ZIP_DEFLATED) as zipf:
                txt_content = "WebTool v6.0 日志导出\n" + "="*50 + "\n"
                for entry in self.log_data:
                    txt_content += entry["full_message"]
                
                zipf.writestr("log.txt", txt_content)
                
                metadata = {
                    "export_time": datetime.now().isoformat(),
                    "total_entries": len(self.log_data),
                    "software_version": "WebTool v6.0.0",
                    "platform": platform.platform(),
                    "log_format": "txt"
                }
                zipf.writestr("metadata.json", json.dumps(metadata, indent=2, ensure_ascii=False))
            
            self.log_message(f"日志已导出为ZIP: {filepath}", "INFO")
            
        except Exception as e:
            raise Exception(f"创建ZIP文件失败: {str(e)}")
    
    def export_encrypted(self, filepath, format_type):
        """导出为加密格式"""
        try:
            export_data = {
                "version": "1.0",
                "format": format_type.upper(),
                "timestamp": datetime.now().isoformat(),
                "software": "WebTool v6.0",
                "entries": self.log_data,
                "metadata": {
                    "total_entries": len(self.log_data),
                    "platform": platform.platform(),
                    "python_version": platform.python_version()
                }
            }
            
            json_data = json.dumps(export_data, indent=2, ensure_ascii=False)
            
            key = hashlib.sha256(b"WebToolV6SecretKey2025").digest()
            encrypted = self.simple_encrypt(json_data.encode(), key)
            
            file_header = f"WEBTOOL_{format_type.upper()}_ENCRYPTED_V1\n".encode()
            file_header += f"Version: 1.0\n".encode()
            file_header += f"Created: {datetime.now().isoformat()}\n".encode()
            file_header += f"Checksum: {hashlib.sha256(encrypted).hexdigest()}\n".encode()
            file_header += b"---BEGIN ENCRYPTED DATA---\n"
            
            with open(filepath, "wb") as f:
                f.write(file_header)
                f.write(base64.b64encode(encrypted))
                f.write(b"\n---END ENCRYPTED DATA---\n")
            
            self.log_message(f"日志已导出为加密格式{format_type.upper()}: {filepath}", "INFO")
            
        except Exception as e:
            raise Exception(f"加密导出失败: {str(e)}")
    
    def simple_encrypt(self, data, key):
        """简单的XOR加密"""
        key_stream = itertools.cycle(key)
        encrypted = bytes(a ^ b for a, b in zip(data, key_stream))
        return encrypted
    
    # ========== 网络分析功能 ==========
    
    def start_analysis(self):
        """开始分析"""
        if self.is_running:
            return
        
        url = self.url_entry.get().strip()
        protocol = self.protocol_var.get()
        
        if not url:
            messagebox.showwarning("警告", self.texts["msg_enter_url"])
            return
        
        self.clear_log()
        
        self.is_running = True
        self.analyze_btn.config(state="disabled", text="⏳ 分析中...")
        self.update_status(f"🟡 {self.texts['status_analyzing']}")
        
        thread = threading.Thread(target=self.perform_analysis, args=(url, protocol))
        thread.daemon = True
        thread.start()
    
    def perform_analysis(self, url, protocol):
        """执行网络分析"""
        try:
            self.log_message(self.texts["log_analysis_start"].format(url=url, protocol=protocol), "INFO")
            
            protocol_handler = {
                "网页浏览": lambda: self.load_web_page_internal(url),
                "Web Browse": lambda: self.load_web_page_internal(url),
                "全面检测": lambda: self.full_network_check(url),
                "Full Check": lambda: self.full_network_check(url),
                "DNS诊断": lambda: self.dns_diagnosis(url),
                "DNS Diagnosis": lambda: self.dns_diagnosis(url),
                "HTTP": lambda: self.analyze_http(url, secure=False),
                "HTTPS": lambda: self.analyze_http(url, secure=True),
                "TCP": lambda: self.analyze_tcp(url),
                "UDP": lambda: self.analyze_udp(url),
                "WOL": lambda: self.analyze_wol(url)
            }
            
            if protocol in protocol_handler:
                # 对于WOL协议，增加额外的验证
                if protocol in ["WOL"]:
                    # 检查输入是否合理
                    parsed_url = urllib.parse.urlparse(url if "://" in url else f"wol://{url}")
                    target = parsed_url.hostname or url
                    
                    if self.looks_like_domain(target):
                        self.log_message(f"警告: 检测到域名输入，WOL需要MAC地址而非域名", "WARNING")
                        self.log_message("建议使用MAC地址格式: 00:a1:2b:c3:Dd:E5", "INFO")
                
                protocol_handler[protocol]()
            else:
                self.analyze_http(url, secure=False)
            
            self.log_message(self.texts["log_analysis_complete"], "SUCCESS")
            self.update_status(f"🟢 {self.texts['status_complete']}")
            
        except Exception as e:
            error_msg = f"分析失败: {str(e)}"
            self.log_message(error_msg, "ERROR")
            self.update_status(f"🔴 {self.texts['status_failed']}")
        finally:
            self.is_running = False
            self.root.after(0, lambda: self.analyze_btn.config(
                state="normal", text=self.texts["start_analysis"]))
    
    def analyze_http(self, url, secure=False):
        """分析HTTP/HTTPS协议"""
        try:
            protocol_name = "HTTPS" if secure else "HTTP"
            self.log_message(f"开始 {protocol_name} 协议分析", protocol_name)
            
            parsed_url = self.parse_url(url, secure)
            if not parsed_url:
                return
            
            host = parsed_url.hostname
            port = parsed_url.port or (443 if secure else 80)
            path = parsed_url.path or "/"
            
            self.log_message(f"URL解析完成", "INFO")
            self.log_message(f"  主机名: {host}", "INFO")
            self.log_message(f"  端口: {port}", "INFO")
            self.log_message(f"  路径: {path}", "INFO")
            
            # DNS解析
            ipaddrlist = self.resolve_dns(host)
            if not ipaddrlist:
                return
            
            # 建立连接 - 针对time.is的特殊处理
            if host == "time.is":
                if not secure:
                    # time.is强制使用HTTPS
                    self.log_message("time.is 强制使用HTTPS，自动切换到HTTPS", "WARNING")
                    secure = True
                    protocol_name = "HTTPS"
                    port = 443
            
            if secure:
                self.https_connection(host, ipaddrlist[0], port, path)
            else:
                self.http_connection(host, ipaddrlist[0], port, path)
            
            self.log_message(f"{protocol_name}分析完成", "SUCCESS")
            
        except Exception as e:
            self.log_message(f"{protocol_name}分析失败: {str(e)}", "ERROR")
            raise
    
    def parse_url(self, url, secure=False):
        """解析URL"""
        if not url.startswith(('http://', 'https://')):
            url = ('https://' if secure else 'http://') + url
        
        try:
            return urllib.parse.urlparse(url)
        except Exception as e:
            self.log_message(f"URL解析失败: {str(e)}", "ERROR")
            return None
    
    def resolve_dns(self, hostname):
        """DNS解析"""
        self.log_message(f"开始DNS解析...", "DNS")
        start_time = time.time()
        
        try:
            _, _, ipaddrlist = socket.gethostbyname_ex(hostname)
            self.log_message(f"DNS解析成功", "DNS")
            self.log_message(f"  解析结果: {', '.join(ipaddrlist)}", "DNS")
            
            dns_time = time.time() - start_time
            self.log_message(f"DNS解析耗时: {dns_time:.3f}秒", "DNS")
            
            return ipaddrlist
        except socket.gaierror as e:
            self.log_message(f"DNS解析失败: {str(e)}", "ERROR")
            return []
    
    def http_connection(self, host, ip, port, path):
        """HTTP连接"""
        self.log_message(f"建立HTTP连接...", "HTTP")
        self.log_message(f"  目标地址: {ip}:{port}", "HTTP")
        
        timeout = 15  # 增加超时时间
        
        try:
            start_time = time.time()
            with socket.create_connection((ip, port), timeout=timeout) as sock:
                connect_time = time.time() - start_time
                self.log_message(f"HTTP连接成功", "SUCCESS")
                self.log_message(f"  连接耗时: {connect_time:.3f}秒", "HTTP")
                
                request = self.create_http_request(host, path)
                self.send_http_request(sock, request)
                response = self.receive_http_response(sock)
                self.parse_http_response(response)
                
        except socket.timeout:
            self.log_message(f"HTTP连接超时（{timeout}秒）", "ERROR")
        except ConnectionRefusedError:
            self.log_message("连接被拒绝", "ERROR")
        except Exception as e:
            self.log_message(f"HTTP连接错误: {str(e)}", "ERROR")
    
    def https_connection(self, host, ip, port, path):
        """HTTPS连接"""
        self.log_message(f"建立HTTPS连接...", "HTTPS")
        self.log_message(f"  目标地址: {ip}:{port}", "HTTPS")
        
        timeout = 15  # 增加超时时间
        
        try:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            
            start_time = time.time()
            with socket.create_connection((ip, port), timeout=timeout) as sock:
                with context.wrap_socket(sock, server_hostname=host) as ssock:
                    connect_time = time.time() - start_time
                    self.log_message(f"HTTPS连接成功", "SUCCESS")
                    self.log_message(f"  连接耗时: {connect_time:.3f}秒", "HTTPS")
                    
                    # SSL/TLS信息
                    self.log_ssl_info(ssock)
                    
                    request = self.create_http_request(host, path)
                    self.send_http_request(ssock, request)
                    response = self.receive_http_response(ssock)
                    self.parse_http_response(response)
                    
        except socket.timeout:
            self.log_message(f"HTTPS连接超时（{timeout}秒）", "ERROR")
        except ssl.SSLError as e:
            self.log_message(f"SSL错误: {str(e)}", "ERROR")
        except ConnectionRefusedError:
            self.log_message("连接被拒绝", "ERROR")
        except Exception as e:
            self.log_message(f"HTTPS连接错误: {str(e)}", "ERROR")
    
    def create_http_request(self, host, path):
        """创建HTTP请求"""
        request = f"GET {path} HTTP/1.1\r\n"
        request += f"Host: {host}\r\n"
        request += "User-Agent: WebTool-v6.0\r\n"
        request += "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8\r\n"
        request += "Accept-Language: zh-CN,zh;q=0.9,en;q=0.8\r\n"
        request += "Connection: close\r\n"
        request += "\r\n"
        return request
    
    def send_http_request(self, sock, request):
        """发送HTTP请求"""
        self.log_message("发送HTTP请求...", "发送")
        self.log_message("HTTP请求头:", "发送")
        
        for line in request.split('\r\n'):
            if line:
                self.log_message(f"  {line}", "发送")
        
        sock.send(request.encode())
        self.log_message("HTTP请求已发送", "发送")
    
    def receive_http_response(self, sock):
        """接收HTTP响应"""
        self.log_message("接收HTTP响应...", "接收")
        response = b""
        sock.settimeout(10)
        
        try:
            while True:
                ready = select.select([sock], [], [], 5)
                if ready[0]:
                    chunk = sock.recv(4096)
                    if not chunk:
                        break
                    response += chunk
                else:
                    break
        except socket.timeout:
            pass
        
        self.log_message(f"收到响应: {len(response)}字节", "接收")
        return response
    
    def parse_http_response(self, response):
        """解析HTTP响应"""
        if not response:
            self.log_message("未收到响应", "WARNING")
            return
        
        try:
            header_end = response.find(b"\r\n\r\n")
            if header_end != -1:
                headers = response[:header_end].decode('utf-8', errors='ignore')
                self.log_message("HTTP响应头:", "接收")
                
                lines = headers.split('\r\n')
                for line in lines[:15]:  # 显示更多响应头
                    if line:
                        self.log_message(f"  {line}", "接收")
                
                if lines:
                    status_line = lines[0]
                    if 'HTTP' in status_line:
                        self.log_message(f"状态码: {status_line}", "接收")
                        
                        # 提取状态码
                        try:
                            status_code = int(status_line.split()[1])
                            if status_code == 301 or status_code == 302:
                                # 重定向
                                for line in lines:
                                    if line.lower().startswith('location:'):
                                        redirect_url = line.split(':', 1)[1].strip()
                                        self.log_message(f"重定向到: {redirect_url}", "INFO")
                        except:
                            pass
                
                # 尝试显示部分内容
                body = response[header_end+4:header_end+9999]  # 只显示前9999字节
                if body:
                    try:
                        body_text = body.decode('utf-8', errors='ignore')
                        self.log_message("响应内容预览:", "接收")
                        self.log_message(f"  {body_text[:500]}...", "接收")
                    except:
                        pass
        except Exception as e:
            self.log_message(f"解析响应时出错: {str(e)}", "ERROR")
    
    def log_ssl_info(self, ssock):
        """记录SSL/TLS信息"""
        self.log_message("SSL/TLS握手信息:", "SSL")
        self.log_message(f"  协议版本: {ssock.version()}", "SSL")
        cipher = ssock.cipher()
        if cipher:
            self.log_message(f"  加密套件: {cipher[0]}", "SSL")
    
    def analyze_tcp(self, url):
        """分析TCP协议"""
        try:
            self.log_message("开始TCP协议分析", "TCP")
            
            parsed_url = urllib.parse.urlparse(url if "://" in url else f"tcp://{url}")
            host = parsed_url.hostname or parsed_url.path
            port = parsed_url.port or 80
            
            self.log_message(f"目标: {host}:{port}", "TCP")
            
            # DNS解析
            ip = self.resolve_single_dns(host)
            if not ip:
                return
            
            # TCP连接
            self.log_message("建立TCP连接...", "TCP")
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(10)
                sock.connect((ip, port))
                self.log_message("TCP连接成功", "SUCCESS")
                
                local_addr, local_port = sock.getsockname()
                self.log_message(f"本地地址: {local_addr}:{local_port}", "TCP")
                
                # 发送测试数据
                test_data = b"TCP_TEST_FROM_WEBTOOL"
                sock.send(test_data)
                self.log_message(f"发送测试数据: {len(test_data)}字节", "TCP")
                
                # 接收响应
                sock.settimeout(3)
                try:
                    response = sock.recv(1024)
                    if response:
                        self.log_message(f"收到响应: {len(response)}字节", "TCP")
                    else:
                        self.log_message("未收到响应", "TCP")
                except socket.timeout:
                    self.log_message("接收超时", "TCP")
                
                sock.close()
                self.log_message("TCP连接已关闭", "TCP")
                
            except ConnectionRefusedError:
                self.log_message("连接被拒绝", "ERROR")
            except socket.timeout:
                self.log_message("连接超时", "ERROR")
            
            self.log_message("TCP分析完成", "SUCCESS")
            
        except Exception as e:
            self.log_message(f"TCP分析失败: {str(e)}", "ERROR")
            raise
    
    def analyze_udp(self, url):
        """分析UDP协议"""
        try:
            self.log_message("开始UDP协议分析", "UDP")
            
            parsed_url = urllib.parse.urlparse(url if "://" in url else f"udp://{url}")
            host = parsed_url.hostname or parsed_url.path
            port = parsed_url.port or 53
            
            self.log_message(f"目标: {host}:{port}", "UDP")
            
            # DNS解析
            ip = self.resolve_single_dns(host)
            if not ip:
                return
            
            # UDP数据包
            self.log_message("发送UDP数据包...", "UDP")
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                sock.settimeout(5)
                
                test_data = b"UDP_TEST_FROM_WEBTOOL"
                sock.sendto(test_data, (ip, port))
                self.log_message(f"发送数据包: {len(test_data)}字节", "UDP")
                
                try:
                    response, addr = sock.recvfrom(1024)
                    self.log_message(f"收到响应: {len(response)}字节 来自 {addr}", "UDP")
                except socket.timeout:
                    self.log_message("接收超时", "UDP")
                
                sock.close()
                
            except Exception as e:
                self.log_message(f"UDP操作失败: {str(e)}", "ERROR")
            
            self.log_message("UDP分析完成", "SUCCESS")
            
        except Exception as e:
            self.log_message(f"UDP分析失败: {str(e)}", "ERROR")
            raise
    
    def analyze_wol(self, url):
        """分析WOL协议"""
        try:
            self.log_message("开始WOL协议分析", "WOL")
            
            if "://" in url:
                parsed_url = urllib.parse.urlparse(url)
                mac_str = parsed_url.hostname
            else:
                mac_str = url
            
            if not mac_str:
                mac_str = "00:11:22:33:44:55"
            
            self.log_message(f"目标MAC地址: {mac_str}", "WOL")

            # 检测输入是否是域名而不是MAC地址
            if self.looks_like_domain(mac_str):
                self.log_message(f"检测到输入可能是域名而不是MAC地址", "WARNING")
                self.log_message("提示: WOL需要有效的MAC地址格式，例如: 00:11:22:33:44:55", "INFO")

                # 尝试从域名获取服务器信息
                self.log_message(f"尝试分析域名: {mac_str} 的服务器信息...", "INFO")
                try:
                    ip = socket.gethostbyname(mac_str)
                    self.log_message(f"域名解析结果: {mac_str} -> {ip}", "INFO")
                    self.log_message("无法从域名获取MAC地址，WOL需要目标设备的物理MAC地址", "WARNING")
                except:
                    self.log_message(f"域名解析失败: {mac_str}", "ERROR")
                
                return
            
            # 清理MAC地址
            mac_str_clean = self.clean_mac_address(mac_str)
            
            if not mac_str_clean:
                self.log_message(f"MAC地址格式错误: {mac_str}", "ERROR")
                self.log_message("支持的MAC地址格式:", "INFO")
                self.log_message("  • 00:11:22:33:44:55 (冒号分隔)", "INFO")
                self.log_message("  • 00-11-22-33-44-55 (横线分隔)", "INFO")
                self.log_message("  • 0011.2233.4455 (点分隔)", "INFO")
                self.log_message("  • 001122334455 (无分隔符)", "INFO")
                return
            
            # 验证MAC地址长度
            if len(mac_str_clean) != 12:
                self.log_message(f"MAC地址长度错误: 需要12个字符，实际 {len(mac_str_clean)}", "ERROR")
                return
            
            # 验证MAC地址是否全为十六进制字符
            try:
                int(mac_str_clean, 16)
            except ValueError:
                self.log_message(f"MAC地址包含非十六进制字符: {mac_str_clean}", "ERROR")
                return
            
            # 创建魔术包
            try:
                mac_bytes = bytes.fromhex(mac_str_clean)
                magic_packet = b'\xff' * 6 + mac_bytes * 16
            
                self.log_message(f"创建魔术包: {len(magic_packet)}字节", "WOL")
                self.log_message(f"目标MAC: {self.format_mac_address(mac_str_clean)}", "WOL")
            
                # 发送魔术包
                sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
                
                # 尝试多个常见端口
                wol_ports = [9, 7, 0]  # 常见WOL端口
                
                sent_count = 0
                for port in wol_ports:
                    try:
                        sock.sendto(magic_packet, ('255.255.255.255', port))
                        self.log_message(f"魔术包已发送到端口 {port}", "SUCCESS")
                        sent_count += 1
                    except Exception as e:
                        self.log_message(f"发送到端口 {port} 失败: {str(e)}", "WARNING")
                
                sock.close()
                
                if sent_count > 0:
                    self.log_message(f"成功发送 {sent_count} 个魔术包", "SUCCESS")
                    self.log_message("目标设备应该会在几分钟内唤醒", "INFO")
                    self.log_message("提示: WOL需要设备在同一局域网内，且BIOS中启用了Wake-on-LAN功能", "INFO")

                else:
                        self.log_message("所有端口发送都失败", "ERROR")
                
            except Exception as e:
                self.log_message(f"发送失败: {str(e)}", "ERROR")
            
            self.log_message("WOL分析完成", "SUCCESS")
            
        except Exception as e:
            error_msg = f"WOL分析失败: {str(e)}"
            self.log_message(error_msg, "ERROR")
            # 提供更详细的错误信息
            if "fromhex()" in str(e):
                self.log_message("错误原因: MAC地址格式不正确，请检查是否为有效的十六进制MAC地址", "ERROR")
                self.log_message("正确格式示例: 00:1A:2B:3C:4D:5E", "INFO")
            raise

    def looks_like_domain(self, input_str):
        """检测输入是否像域名而不是MAC地址"""
        # MAC地址不应该包含点号（除了.分隔格式）或看起来像域名
        if '.' in input_str and not re.search(r'\d{4}\.\d{4}\.\d{4}', input_str):
            # 检查是否包含常见的域名后缀
            domain_suffixes = ['.com', '.cn', '.net', '.org', '.edu', '.gov', '.io']
            if any(suffix in input_str.lower() for suffix in domain_suffixes):
                return True
            
            # 检查是否看起来像域名（字母开头，包含点号）
            if re.match(r'^[a-zA-Z][a-zA-Z0-9.-]+$', input_str):
                return True
        
        return False
    
    def clean_mac_address(self, mac_str):
        """清理和标准化MAC地址"""
        try:
            # 移除所有分隔符
            mac_clean = mac_str.replace(':', '').replace('-', '').replace('.', '').replace(' ', '').lower()
            
            # 验证是否为有效的十六进制字符串
            if not re.match(r'^[0-9a-f]+$', mac_clean):
                return None
            
            return mac_clean
        except:
            return None
    
    def format_mac_address(self, mac_clean, separator=':'):
        """格式化MAC地址显示"""
        if len(mac_clean) != 12:
            return mac_clean
        
        # 按每2个字符一组添加分隔符
        formatted = separator.join(mac_clean[i:i+2] for i in range(0, len(mac_clean), 2))
        return formatted.upper()
    
    def resolve_single_dns(self, hostname):
        """解析单个DNS"""
        try:
            ip = socket.gethostbyname(hostname)
            self.log_message(f"解析结果: {hostname} -> {ip}", "DNS")
            return ip
        except socket.gaierror as e:
            self.log_message(f"DNS解析失败: {str(e)}", "ERROR")
            return None
    
    def full_network_check(self, url):
        """全面网络检查"""
        try:
            parsed_url = urllib.parse.urlparse(url if "://" in url else f"http://{url}")
            hostname = parsed_url.hostname or url
            
            self.log_message("开始全面网络检查", "INFO")
            
            # DNS诊断
            self.dns_diagnosis(url)
            
            # Ping测试
            self.ping_test(url)
            
            # 尝试HTTP/HTTPS
            try:
                self.analyze_http(url, secure=False)
            except:
                try:
                    self.analyze_http(url.replace('http://', 'https://'), secure=True)
                except:
                    pass
            
            self.log_message("全面网络检查完成", "SUCCESS")
            
        except Exception as e:
            self.log_message(f"全面检查失败: {str(e)}", "ERROR")
            raise
    
    def dns_diagnosis(self, url):
        """DNS诊断"""
        try:
            parsed_url = urllib.parse.urlparse(url if "://" in url else f"http://{url}")
            hostname = parsed_url.hostname or url
            
            self.log_message(f"开始DNS诊断: {hostname}", "DNS")
            
            try:
                _, _, ipaddrlist = socket.gethostbyname_ex(hostname)
                self.log_message(f"DNS解析结果:", "DNS")
                for ip in ipaddrlist:
                    self.log_message(f"  • {ip}", "DNS")
            except socket.gaierror as e:
                self.log_message(f"DNS查询失败: {str(e)}", "ERROR")
            
            self.log_message("DNS诊断完成", "SUCCESS")
            
        except Exception as e:
            self.log_message(f"DNS诊断失败: {str(e)}", "ERROR")
            raise
    
    # ========== 网页浏览功能 ==========
    
    def load_web_page_internal(self, url=None):
        """内部加载网页（用于分析功能）"""
        if not url:
            url = self.url_entry.get().strip()
        
        self.web_url_entry.delete(0, tk.END)
        self.web_url_entry.insert(0, url)
        self.load_web_page()
    
    def load_web_page(self, event=None):
        """加载网页内容"""
        url = self.web_url_entry.get().strip()
        if not url:
            return
        
        # 添加到历史
        if not self.web_history or self.web_history[-1] != url:
            self.web_history.append(url)
            self.web_history_index = len(self.web_history) - 1
        
        # 更新当前URL
        self.current_url = url
        
        # 更新状态
        self.web_status.config(text=f"正在加载: {url}")
        
        # 在新线程中加载网页
        thread = threading.Thread(target=self.fetch_web_content, args=(url,))
        thread.daemon = True
        thread.start()
    
    def fetch_web_content(self, url):
        """获取网页内容"""
        try:
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10, verify=False)
            
            # 在主线程中更新UI
            self.root.after(0, lambda: self.display_web_content(url, response))
            
        except requests.exceptions.Timeout:
            self.root.after(0, lambda: self.web_status.config(text=f"加载超时: {url}"))
        except requests.exceptions.RequestException as e:
            self.root.after(0, lambda: self.web_status.config(text=f"加载失败: {str(e)}"))
        except Exception as e:
            self.root.after(0, lambda: self.web_status.config(text=f"错误: {str(e)}"))
    
    def display_web_content(self, url, response):
        """显示网页内容"""
        self.web_content.config(state="normal")
        self.web_content.delete(1.0, tk.END)
        
        # 显示网页信息
        self.web_content.insert(tk.END, f"URL: {url}\n")
        self.web_content.insert(tk.END, f"状态码: {response.status_code}\n")
        self.web_content.insert(tk.END, f"内容类型: {response.headers.get('content-type', '未知')}\n")
        self.web_content.insert(tk.END, f"内容大小: {len(response.content)} 字节\n")
        self.web_content.insert(tk.END, "="*50 + "\n\n")
        
        # 显示网页内容（简化版）
        content_type = response.headers.get('content-type', '').lower()
        
        if 'text/html' in content_type:
            # 简化HTML显示
            html_content = response.text[:5000]  # 只显示前5000字符
            self.web_content.insert(tk.END, "网页内容预览:\n\n")
            self.web_content.insert(tk.END, html_content)
            if len(response.text) > 5000:
                self.web_content.insert(tk.END, "\n\n... (内容过长，已截断)")
        elif 'text/plain' in content_type:
            self.web_content.insert(tk.END, "文本内容:\n\n")
            self.web_content.insert(tk.END, response.text[:10000])
        else:
            self.web_content.insert(tk.END, "二进制内容，无法直接显示\n")
            self.web_content.insert(tk.END, f"十六进制预览:\n")
            hex_preview = response.content[:100].hex()
            for i in range(0, len(hex_preview), 32):
                self.web_content.insert(tk.END, hex_preview[i:i+32] + '\n')
        
        self.web_content.config(state="disabled")
        self.web_status.config(text=f"加载完成: {url}")
    
    def web_back(self):
        """后退"""
        if self.web_history_index > 0:
            self.web_history_index -= 1
            url = self.web_history[self.web_history_index]
            self.web_url_entry.delete(0, tk.END)
            self.web_url_entry.insert(0, url)
            self.load_web_page()
    
    def web_forward(self):
        """前进"""
        if self.web_history_index < len(self.web_history) - 1:
            self.web_history_index += 1
            url = self.web_history[self.web_history_index]
            self.web_url_entry.delete(0, tk.END)
            self.web_url_entry.insert(0, url)
            self.load_web_page()
    
    def refresh_web_page(self):
        """刷新网页"""
        if self.current_url:
            self.load_web_page()
    
    def web_home(self):
        """主页"""
        self.web_url_entry.delete(0, tk.END)
        self.web_url_entry.insert(0, "https://time.is")
        self.load_web_page()
    
    def open_in_browser(self):
        """在外部浏览器中打开URL"""
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("警告", self.texts["msg_enter_url"])
            return
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        try:
            webbrowser.open(url)
            self.log_message(f"已在外部浏览器中打开: {url}", "INFO")
        except Exception as e:
            self.log_message(f"打开浏览器失败: {str(e)}", "ERROR")
    
    def open_in_external_browser(self):
        """在外部浏览器中打开当前网页"""
        url = self.web_url_entry.get().strip()
        if not url:
            return
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        try:
            webbrowser.open(url)
            self.log_message(f"已在外部浏览器中打开: {url}", "INFO")
        except Exception as e:
            self.log_message(f"打开浏览器失败: {str(e)}", "ERROR")
    
    # ========== 命令行功能 ==========
    
    def update_cmd_dir(self):
        """更新命令提示符显示当前目录"""
        current_dir = os.getcwd()
        display_dir = current_dir
        if len(display_dir) > 40:
            display_dir = "..." + display_dir[-37:]
        
        self.cmd_dir_label.config(text=f"{display_dir}>")
    
    def clear_cmd_placeholder(self, event=None):
        """清除命令行占位符"""
        if self.cmd_entry.get() == self.texts["enter_command"]:
            self.cmd_entry.delete(0, "end")
    
    def cmd_history_up(self, event=None):
        """命令历史向上"""
        if self.cmd_history:
            if self.cmd_history_index < len(self.cmd_history) - 1:
                self.cmd_history_index += 1
                self.cmd_entry.delete(0, "end")
                self.cmd_entry.insert(0, self.cmd_history[self.cmd_history_index])
        return "break"
    
    def cmd_history_down(self, event=None):
        """命令历史向下"""
        if self.cmd_history:
            if self.cmd_history_index > 0:
                self.cmd_history_index -= 1
                self.cmd_entry.delete(0, "end")
                self.cmd_entry.insert(0, self.cmd_history[self.cmd_history_index])
            elif self.cmd_history_index == 0:
                self.cmd_history_index = -1
                self.cmd_entry.delete(0, "end")
        return "break"
    
    def execute_command(self, event=None):
        """执行命令"""
        command = self.cmd_entry.get().strip()
        if not command or command == self.texts["enter_command"]:
            return
        
        # 添加到历史
        if command not in self.cmd_history:
            self.cmd_history.insert(0, command)
            if len(self.cmd_history) > 50:  # 限制历史记录数量
                self.cmd_history.pop()
        self.cmd_history_index = -1
        
        # 显示命令
        self.cmd_output.config(state="normal")
        self.cmd_output.insert("end", f"\n$ {command}\n", "command")
        self.cmd_output.tag_config("command", foreground="#00ff00")
        
        try:
            # 特殊命令处理
            if command.lower() == "help":
                help_text = """
可用命令:
--------
help               - 显示帮助信息
clear              - 清屏
exit               - 退出程序
history            - 显示命令历史
cd <目录>          - 切换目录
pwd                - 显示当前目录
ls / dir           - 列出文件
type <文件>        - 显示文件内容

网络命令:
--------
ping <主机>        - Ping测试
tracert <主机>     - 路由追踪
ipconfig /all      - 网络配置
netstat -an        - 网络连接

系统命令:
--------
tasklist / ps      - 进程列表
systeminfo         - 系统信息
ver                - 系统版本

提示: 可以执行任何系统支持的命令
                """
                self.cmd_output.insert("end", help_text + "\n")
            elif command.lower() == "clear":
                self.clear_cmd_output()
                return
            elif command.lower() == "exit":
                self.root.quit()
                return
            elif command.lower() == "history":
                self.cmd_output.insert("end", "命令历史:\n")
                for i, cmd in enumerate(self.cmd_history[:20], 1):
                    self.cmd_output.insert("end", f"  {i:2d}. {cmd}\n")
            elif command.lower().startswith("cd "):
                # 切换目录
                try:
                    new_dir = command[3:].strip()
                    if not new_dir:
                        new_dir = os.path.expanduser("~")
                    elif new_dir == "..":
                        os.chdir("..")
                    elif new_dir == "/" or new_dir == "\\":
                        if platform.system() == "Windows":
                            os.chdir("C:\\")
                        else:
                            os.chdir("/")
                    else:
                        os.chdir(new_dir)
                    
                    self.update_cmd_dir()
                    self.cmd_output.insert("end", f"当前目录: {os.getcwd()}\n")
                except Exception as e:
                    self.cmd_output.insert("end", f"切换目录失败: {str(e)}\n", "error")
            elif command.lower() == "pwd":
                self.cmd_output.insert("end", f"{os.getcwd()}\n")
            elif command.lower().startswith("type "):
                # 显示文件内容
                filename = command[5:].strip()
                try:
                    with open(filename, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        self.cmd_output.insert("end", content + "\n")
                except Exception as e:
                    self.cmd_output.insert("end", f"读取文件失败: {str(e)}\n", "error")
            else:
                # 执行系统命令
                # 设置工作目录为System32（Windows）或保持当前目录
                cwd = None
                if platform.system() == "Windows":
                    system32_path = os.path.join(os.environ.get('SystemRoot', 'C:\\Windows'), 'System32')
                    if os.path.exists(system32_path):
                        cwd = system32_path
                
                # 使用更安全的命令执行方式
                try:
                    # 对于Windows，使用更兼容的方式
                    if platform.system() == "Windows":
                        # 使用cmd.exe执行命令
                        result = subprocess.run(
                            f'cmd /c "{command}"',
                            shell=True,
                            capture_output=True,
                            text=True,
                            timeout=10,
                            cwd=cwd,
                            encoding='gbk',
                            errors='ignore'
                        )
                    else:
                        # Linux/Mac使用sh
                        result = subprocess.run(
                            command,
                            shell=True,
                            capture_output=True,
                            text=True,
                            timeout=10,
                            cwd=cwd,
                            encoding='utf-8',
                            errors='ignore'
                        )
                    
                    # 显示输出
                    if result.stdout:
                        self.cmd_output.insert("end", result.stdout + "\n")
                    if result.stderr:
                        self.cmd_output.insert("end", f"错误: {result.stderr}\n", "error")
                        self.cmd_output.tag_config("error", foreground="#ff5555")
                    
                    self.cmd_output.insert("end", f"返回值: {result.returncode}\n")
                    
                except subprocess.TimeoutExpired:
                    self.cmd_output.insert("end", "命令执行超时（10秒）\n", "error")
                except Exception as e:
                    self.cmd_output.insert("end", f"执行错误: {str(e)}\n", "error")
                
        except Exception as e:
            self.cmd_output.insert("end", f"命令处理错误: {str(e)}\n", "error")
        
        # 滚动到底部
        self.cmd_output.see("end")
        self.cmd_output.config(state="disabled")
        
        # 清空输入框
        self.cmd_entry.delete(0, "end")
    
    def clear_cmd_output(self):
        """清空命令行输出"""
        self.cmd_output.config(state="normal")
        self.cmd_output.delete(1.0, "end")
        
        # 重新显示初始信息
        self.cmd_output.insert("end", "WebTool v6.0 命令行终端\n", "header")
        self.cmd_output.tag_config("header", foreground="#00ffcc", font=("Consolas", 11, "bold"))
        self.cmd_output.insert("end", "=" * 50 + "\n")
        self.cmd_output.insert("end", f"系统: {platform.system()} {platform.release()}\n")
        self.cmd_output.insert("end", f"Python: {platform.python_version()}\n")
        self.cmd_output.insert("end", f"工作目录: {os.getcwd()}\n")
        self.cmd_output.insert("end", "=" * 50 + "\n\n")
        self.cmd_output.insert("end", "提示: 输入 'help' 查看可用命令\n\n")
        
        self.cmd_output.config(state="disabled")
        self.cmd_output.see("end")
    
    # ========== 网络诊断功能 ==========
    
    def flush_dns_cache(self):
        """清理DNS缓存"""
        try:
            system = platform.system()
            
            if system == "Windows":
                result = subprocess.run(["ipconfig", "/flushdns"], shell=True, capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    self.log_message("DNS缓存已清理", "SUCCESS")
                    messagebox.showinfo("成功", "DNS缓存清理完成")
                else:
                    self.log_message(f"清理失败: {result.stderr}", "ERROR")
            elif system == "Darwin":
                subprocess.run(["sudo", "killall", "-HUP", "mDNSResponder"], shell=True)
                self.log_message("DNS缓存已清理", "SUCCESS")
            elif system == "Linux":
                subprocess.run(["sudo", "systemctl", "restart", "systemd-resolved"], shell=True)
                self.log_message("DNS缓存已清理", "SUCCESS")
            
        except Exception as e:
            messagebox.showerror("错误", f"清理DNS缓存失败: {str(e)}")
    
    def ping_test(self, url=None):
        """Ping测试"""
        if not url:
            url = self.url_entry.get().strip()
            if not url:
                messagebox.showwarning("警告", self.texts["msg_enter_url"])
                return
        
        def do_ping():
            parsed_url = urllib.parse.urlparse(url if "://" in url else f"http://{url}")
            hostname = parsed_url.hostname or url
            
            self.log_message(f"开始Ping测试: {hostname}", "PING")
            
            try:
                system = platform.system()
                
                if system == "Windows":
                    count_flag = "-n"
                    timeout_flag = "-w"
                else:
                    count_flag = "-c"
                    timeout_flag = "-W"
                
                # 减少ping次数和超时时间
                result = subprocess.run(
                    ["ping", count_flag, "2", timeout_flag, "2000", hostname],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                
                if result.returncode == 0:
                    self.log_message("Ping测试成功", "SUCCESS")
                    lines = result.stdout.split('\n')
                    for line in lines:
                        if any(keyword in line for keyword in ["时间=", "time=", "数据包:", "Packets:", "最短", "min"]):
                            self.log_message(line.strip(), "PING")
                else:
                    self.log_message("Ping测试失败", "ERROR")
                    
            except Exception as e:
                self.log_message(f"Ping测试错误: {str(e)}", "ERROR")
        
        threading.Thread(target=do_ping, daemon=True).start()
    
    def trace_route(self):
        """路由追踪 - 改进版本"""
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("警告", self.texts["msg_enter_url"])
            return
        
        def do_trace():
            parsed_url = urllib.parse.urlparse(url if "://" in url else f"http://{url}")
            hostname = parsed_url.hostname or url
            
            self.log_message(f"开始路由追踪: {hostname}", "TRACE")
            
            try:
                system = platform.system()
                
                if system == "Windows":
                    # 使用更快的参数：-h 最大跳数减少到10，-w 超时时间减少到1000ms
                    cmd = ["tracert", "-d", "-h", "10", "-w", "1000", hostname]
                    timeout = 15  # 总超时时间减少到15秒
                else:
                    cmd = ["traceroute", "-n", "-m", "10", "-w", "1", hostname]
                    timeout = 15
                
                # 使用Popen以便可以控制超时
                import subprocess as sp
                proc = sp.Popen(
                    cmd,
                    stdout=sp.PIPE,
                    stderr=sp.PIPE,
                    text=True,
                    encoding='utf-8',
                    errors='ignore'
                )
                
                try:
                    stdout, stderr = proc.communicate(timeout=timeout)
                    
                    if proc.returncode == 0 or "Trace complete" in stdout or "traceroute to" in stdout:
                        self.log_message("路由追踪完成:", "SUCCESS")
                        lines = stdout.split('\n')
                        line_count = 0
                        for line in lines:
                            if line.strip() and line_count < 20:  # 限制输出行数
                                self.log_message(f"  {line}", "TRACE")
                                line_count += 1
                    else:
                        self.log_message("路由追踪失败", "ERROR")
                        if stderr:
                            self.log_message(f"  错误信息: {stderr[:100]}", "ERROR")
                        
                except sp.TimeoutExpired:
                    proc.kill()
                    self.log_message("路由追踪超时", "ERROR")
                    self.log_message("提示: 可以尝试使用更少跳数或检查网络连接", "INFO")
                    
            except FileNotFoundError:
                self.log_message("tracert/traceroute命令未找到，请确保系统路径正确", "ERROR")
            except Exception as e:
                self.log_message(f"路由追踪错误: {str(e)}", "ERROR")
        
        threading.Thread(target=do_trace, daemon=True).start()
    
    def scan_common_ports(self):
        """扫描常用端口"""
        hostname = self.scan_host_entry.get().strip()
        if not hostname:
            messagebox.showwarning("警告", "请输入目标主机")
            return
        
        self.scan_result.delete("1.0", "end")
        self.scan_result.insert("end", f"开始扫描: {hostname}\n")
        self.scan_result.insert("end", "=" * 40 + "\n")
        
        def scan_port(ip, port):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(0.5)  # 减少超时时间
                    result = s.connect_ex((ip, port))
                    return result == 0
            except:
                return False
        
        def do_scan():
            try:
                ip = socket.gethostbyname(hostname)
                self.scan_result.insert("end", f"目标IP: {ip}\n\n")
                
                open_ports = []
                for port in self.COMMON_PORTS:
                    if scan_port(ip, port):
                        self.scan_result.insert("end", f"端口 {port:5d}: ✓ 开放\n")
                        open_ports.append(port)
                    else:
                        self.scan_result.insert("end", f"端口 {port:5d}: ✗ 关闭\n")
                
                self.scan_result.insert("end", "\n" + "=" * 40 + "\n")
                self.scan_result.insert("end", f"扫描完成，发现 {len(open_ports)} 个开放端口\n")
                if open_ports:
                    self.scan_result.insert("end", f"开放端口: {', '.join(map(str, open_ports))}\n")
                
            except Exception as e:
                self.scan_result.insert("end", f"扫描失败: {str(e)}\n")
        
        threading.Thread(target=do_scan, daemon=True).start()
    
    # ========== 更新日志 ==========
    
    def show_changelog(self):
        """显示更新日志"""
        self.select_tab(4)
    
    # ========== 窗口管理 ==========
    
    def on_closing(self):
        """窗口关闭事件"""
        self.unmark_as_running()
        self.root.destroy()


def main():
    """主函数"""
    root = tk.Tk()
    
    root.title("WebTool v6.0")
    
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    window_width = 1600  # 增加宽度
    window_height = 900
    
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    root.minsize(1300, 800)  # 增加最小宽度
    
    app = WebToolV6(root)
    
    root.mainloop()


if __name__ == "__main__":
    # 设置编码
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
    
    # 检查PIL/Pillow库
    try:
        from PIL import Image, ImageTk
    except ImportError:
        print("错误: 需要安装PIL/Pillow库来处理服务器图标")
        print("请运行: pip install pillow")
        sys.exit(1)
    
    # 运行程序
    main()
