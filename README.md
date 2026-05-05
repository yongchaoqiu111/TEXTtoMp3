# TEXTtoMp3 - 文本转MP3转换器

基于 Microsoft Edge TTS 的轻量级文本转语音工具，**无需AI大模型、完全免费、快速高效**，支持多语言、多音色选择，可将文本文件（.txt/.md）转换为高质量的 MP3 音频文件。

## 核心优势

- 🚀 **快速** - 即时转换，无需等待
- 💰 **免费** - 完全免费使用，无隐藏收费
- 🤖 **无需AI大模型** - 不依赖本地大模型，无需GPU，低配置电脑也能流畅运行
- 🌐 **在线服务** - 调用 Microsoft Edge TTS 云端服务，音质优秀
- 💻 **轻量级** - 程序小巧，启动迅速

## 立即下载

**推荐下载打包好的可执行文件，无需安装 Python，开箱即用！**

- 🖥️ **TTS文本转MP3转换器.exe** - [点击下载](https://github.com/yongchaoqiu111/TEXTtoMp3/raw/main/releases/TTS文本转MP3转换器.exe)
-  **TTS文本转MP3转换器.rar** - [点击下载](https://github.com/yongchaoqiu111/TEXTtoMp3/raw/main/releases/TTS文本转MP3转换器.rar)

## 功能特性

- ✅ 支持多种语言：中文、英文、西班牙语、日语
- ✅ 多种音色选择：男声、女声、不同风格
- ✅ 支持 Markdown 格式自动清理
- ✅ 图形化界面，操作简单
- ✅ 异步处理，转换效率高
- ✅ 可自定义输出路径

## 技术栈

### 核心依赖
- **edge-tts**: Microsoft Edge 在线 TTS 引擎，提供高质量语音合成
- **asyncio**: Python 异步IO库，用于异步调用 edge-tts API
- **tkinter**: Python 标准 GUI 库，构建图形用户界面
- **threading**: Python 多线程库，避免界面卡顿

### 标准库
- **re**: 正则表达式，用于清理 Markdown 标记
- **tkinter.ttk**: Tkinter 主题组件
- **tkinter.filedialog**: 文件选择对话框
- **tkinter.messagebox**: 消息提示框

### 打包工具
- **PyInstaller**: 将 Python 程序打包为独立可执行文件 (.exe)

## 安装依赖

```bash
pip install edge-tts
```

## 使用方法

### 运行源码
```bash
python tts_converter.py
```

### 打包为 exe
```bash
python build_tts_exe.py
```

或使用 PyInstaller 直接打包：
```bash
pyinstaller TTS文本转MP3转换器.spec
```

## 项目结构

```
TEXTtoMp3/
├── source/                   # 源码目录
│   ├── tts_converter.py      # 主程序源代码
│   ├── build_tts_exe.py      # 自动化打包脚本
│   ├── TTS文本转MP3转换器.spec # PyInstaller 配置文件
│   └── app_icon.ico          # 应用图标
├── examples/                 # 示例文件
│   ├── sample.txt            # 示例文本文件
│   └── sample.md             # 示例Markdown文件
├── LICENSE                   # Apache 2.0 许可证
└── README.md                 # 项目说明文档
```

## 支持的语言和音色

### 中文 (Chinese)
- 晓晓（女声温柔）- zh-CN-XiaoxiaoNeural
- 云希（男声沉稳）- zh-CN-YunxiNeural
- 云健（男声）- zh-CN-YunjianNeural
- 晓艺（女声）- zh-CN-XiaoyiNeural

### English
- Jenny (Female, Warm) - en-US-JennyNeural
- Guy (Male, Professional) - en-US-GuyNeural
- Aria (Female, Friendly) - en-US-AriaNeural
- Davis (Male, Confident) - en-US-DavisNeural

### Español (Spanish)
- Elvira (Female, Spain) - es-ES-ElviraNeural
- Alvaro (Male, Spain) - es-ES-AlvaroNeural
- Dalia (Female, Mexico) - es-MX-DaliaNeural
- Jorge (Male, Mexico) - es-MX-JorgeNeural

### 日本語 (Japanese)
- 七海 (Nanami, Female) - ja-JP-NanamiNeural
- 圭太 (Keita, Male) - ja-JP-KeitaNeural

## 为什么选择 TEXTtoMp3？

| 特性 | TEXTtoMp3 | AI大模型方案 |
|------|-----------|-------------|
| 硬件要求 | 低（无需GPU） | 高（需要GPU） |
| 启动速度 | 秒开 | 慢（需加载模型） |
| 使用成本 | 完全免费 | 可能需要付费API |
| 网络需求 | 仅需联网 | 本地/联网均可 |
| 程序大小 | 小巧（<50MB） | 庞大（数GB） |
| 音质 | 优秀（微软官方） | 取决于模型 |

## 注意事项

1. 需要联网使用（调用 Microsoft Edge TTS 在线服务）
2. 支持 `.txt` 和 `.md` 文件格式
3. Markdown 文件会自动清理格式标记（标题、粗体、链接等）
4. 输出格式为 MP3

---

### 作者简介
专注企业级AI系统架构设计、大模型落地、RAG/Agent工程化开发实战干货。

### 合作方向
- **架构咨询**：AI系统架构设计与技术选型
- **项目搭案**：从0到1的AI项目搭建与实施
- **技术方案输出**：定制化技术解决方案

### 联系方式
- **QQ**：86609013
- **主页**：[ChaseQiu.top](https://ChaseQiu.top)
- **私信说明需求**，可获取初步思路

## License

本项目采用 Apache License 2.0 开源许可证。详见 [LICENSE](LICENSE) 文件。