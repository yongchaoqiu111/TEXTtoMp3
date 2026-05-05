import edge_tts
import asyncio
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import re

class TTSGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Text to Speech Tool (edge-tts)")
        self.root.geometry("700x600")
        
        # 音色数据库
        self.voices = {
            "中文 (Chinese)": [
                ("晓晓（女声温柔）", "zh-CN-XiaoxiaoNeural"),
                ("云希（男声沉稳）", "zh-CN-YunxiNeural"),
                ("云健（男声）", "zh-CN-YunjianNeural"),
                ("晓艺（女声）", "zh-CN-XiaoyiNeural"),
            ],
            "English": [
                ("Jenny (Female, Warm)", "en-US-JennyNeural"),
                ("Guy (Male, Professional)", "en-US-GuyNeural"),
                ("Aria (Female, Friendly)", "en-US-AriaNeural"),
                ("Davis (Male, Confident)", "en-US-DavisNeural"),
            ],
            "Español (Spanish)": [
                ("Elvira (Female, Spain)", "es-ES-ElviraNeural"),
                ("Alvaro (Male, Spain)", "es-ES-AlvaroNeural"),
                ("Dalia (Female, Mexico)", "es-MX-DaliaNeural"),
                ("Jorge (Male, Mexico)", "es-MX-JorgeNeural"),
            ],
            "日本語 (Japanese)": [
                ("七海 (Nanami, Female)", "ja-JP-NanamiNeural"),
                ("圭太 (Keita, Male)", "ja-JP-KeitaNeural"),
            ],
        }
        
        self.setup_ui()
    
    def clean_markdown(self, text):
        # 移除标题标记 (# ## ### 等)
        text = re.sub(r'^#{1,6}\s+', '', text, flags=re.MULTILINE)
        # 移除粗体和斜体标记 (**bold** *italic*)
        text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
        text = re.sub(r'\*(.+?)\*', r'\1', text)
        # 移除链接 [text](url) -> text
        text = re.sub(r'\[(.+?)\]\(.+?\)', r'\1', text)
        # 移除图片 ![alt](url)
        text = re.sub(r'!\[.+?\]\(.+?\)', '', text)
        # 移除代码块标记 ```code```
        text = re.sub(r'```[\s\S]*?```', '', text)
        # 移除行内代码 `code`
        text = re.sub(r'`(.+?)`', r'\1', text)
        # 移除引用标记 >
        text = re.sub(r'^>\s+', '', text, flags=re.MULTILINE)
        # 移除水平线 ---
        text = re.sub(r'^---+$', '', text, flags=re.MULTILINE)
        # 移除列表标记
        text = re.sub(r'^[\s]*[-*+]\s+', '', text, flags=re.MULTILINE)
        text = re.sub(r'^[\s]*\d+\.\s+', '', text, flags=re.MULTILINE)
        # 移除多余空行（保留最多2个连续空行）
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()
    
    def setup_ui(self):
        # 语言选择
        lang_frame = ttk.LabelFrame(self.root, text="1. Select Language / 选择语言", padding=10)
        lang_frame.pack(fill="x", padx=10, pady=5)
        
        self.lang_var = tk.StringVar(value="中文 (Chinese)")
        lang_combo = ttk.Combobox(lang_frame, textvariable=self.lang_var, state="readonly", width=30)
        lang_combo["values"] = list(self.voices.keys())
        lang_combo.pack(side="left")
        lang_combo.bind("<<ComboboxSelected>>", self.update_voices)
        
        # 音色选择
        voice_frame = ttk.LabelFrame(self.root, text="2. Select Voice / 选择音色", padding=10)
        voice_frame.pack(fill="x", padx=10, pady=5)
        
        self.voice_var = tk.StringVar()
        self.voice_listbox = tk.Listbox(voice_frame, height=4, selectmode="single")
        self.voice_listbox.pack(fill="x")
        self.update_voices()
        
        # 文件选择
        file_frame = ttk.LabelFrame(self.root, text="3. Select Text File / 选择文本文件", padding=10)
        file_frame.pack(fill="x", padx=10, pady=5)
        
        self.file_path = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.file_path, state="readonly").pack(side="left", fill="x", expand=True, padx=(0, 5))
        ttk.Button(file_frame, text="Browse...", command=self.select_file).pack(side="right")
        
        # 输出文件
        output_frame = ttk.LabelFrame(self.root, text="4. Output File / 输出文件", padding=10)
        output_frame.pack(fill="x", padx=10, pady=5)
        
        self.output_path = tk.StringVar()
        ttk.Entry(output_frame, textvariable=self.output_path, state="readonly").pack(side="left", fill="x", expand=True, padx=(0, 5))
        ttk.Button(output_frame, text="Browse...", command=self.select_output).pack(side="right")
        
        # 转换按钮
        self.convert_btn = ttk.Button(self.root, text="Start Conversion / 开始转换", command=self.start_conversion)
        self.convert_btn.pack(pady=20)
        
        # 状态标签
        self.status_label = ttk.Label(self.root, text="Ready / 就绪", foreground="blue")
        self.status_label.pack()
        
        # 底部信息
        info_label = ttk.Label(self.root, text="官网：Chaseqiu.top | 作者QQ：86609013", foreground="gray")
        info_label.pack(side="bottom", pady=10)
    
    def update_voices(self, event=None):
        self.voice_listbox.delete(0, tk.END)
        lang = self.lang_var.get()
        for display_name, voice_id in self.voices[lang]:
            self.voice_listbox.insert(tk.END, display_name)
        self.voice_listbox.selection_set(0)
        self.voice_var.set(self.voices[lang][0][1])
        
        self.voice_listbox.bind("<<ListboxSelect>>", self.on_voice_select)
    
    def on_voice_select(self, event):
        selection = self.voice_listbox.curselection()
        if selection:
            lang = self.lang_var.get()
            voice_id = self.voices[lang][selection[0]][1]
            self.voice_var.set(voice_id)
    
    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="Select Text/Markdown File",
            filetypes=[("Text/Markdown Files", "*.txt *.md"), ("All Files", "*.*")]
        )
        if file_path:
            self.file_path.set(file_path)
            if not self.output_path.get():
                output = file_path.rsplit(".", 1)[0] + ".mp3"
                self.output_path.set(output)
    
    def select_output(self):
        file_path = filedialog.asksaveasfilename(
            title="Save Audio File",
            defaultextension=".mp3",
            filetypes=[("MP3 Files", "*.mp3"), ("All Files", "*.*")]
        )
        if file_path:
            self.output_path.set(file_path)
    
    def start_conversion(self):
        if not self.file_path.get():
            messagebox.showwarning("Warning", "Please select a text file first!")
            return
        
        if not self.output_path.get():
            messagebox.showwarning("Warning", "Please select output file path!")
            return
        
        self.convert_btn.config(state="disabled")
        self.status_label.config(text="Converting... / 正在转换...", foreground="orange")
        
        thread = threading.Thread(target=self.run_conversion)
        thread.start()
    
    def run_conversion(self):
        try:
            voice = self.voice_var.get()
            text_file = self.file_path.get()
            output_file = self.output_path.get()
            
            with open(text_file, "r", encoding="utf-8") as f:
                text = f.read()
            
            # 如果是md文件，清理markdown标记
            if text_file.endswith('.md'):
                text = self.clean_markdown(text)
            
            communicate = edge_tts.Communicate(text, voice)
            asyncio.run(communicate.save(output_file))
            
            self.root.after(0, self.conversion_success)
        except Exception as e:
            self.root.after(0, lambda: self.conversion_error(str(e)))
    
    def conversion_success(self):
        self.convert_btn.config(state="normal")
        self.status_label.config(text="Conversion Complete! / 转换完成！", foreground="green")
        messagebox.showinfo("Success", f"Audio saved to:\n{self.output_path.get()}")
    
    def conversion_error(self, error):
        self.convert_btn.config(state="normal")
        self.status_label.config(text="Conversion Failed / 转换失败", foreground="red")
        messagebox.showerror("Error", f"Conversion failed:\n{error}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TTSGUI(root)
    root.mainloop()
