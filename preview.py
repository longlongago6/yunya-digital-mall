# 本地预览版（静态前端）
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import webbrowser
root = Path(__file__).resolve().parent
import os
os.chdir(root)
url='http://127.0.0.1:8080/'
print(f'商城预览地址：{url}\n按 Ctrl+C 停止服务。')
try:
    ThreadingHTTPServer(('127.0.0.1', 8080), SimpleHTTPRequestHandler).serve_forever()
except KeyboardInterrupt:
    print('\n预览服务已停止。')
