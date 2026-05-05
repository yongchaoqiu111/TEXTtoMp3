import PyInstaller.__main__
import os

# 设置工作目录
os.chdir('F:\\盗号书籍\\日本4')

PyInstaller.__main__.run([
    'tts_converter.py',
    '--onefile',
    '--windowed',
    '--name=TTS文本转MP3转换器',
    '--icon=F:\\盗号书籍\\日本4\\app_icon.ico',
    '--distpath=F:\\盗号书籍\\日本4\\dist',
    '--workpath=F:\\盗号书籍\\日本4\\build',
    '--specpath=F:\\盗号书籍\\日本4',
])
