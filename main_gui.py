# main_gui.py
import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import os
import sys

# 导入 Scrapy 启动器模块 (run_crawls.py)
# 确保项目根目录在 sys.path 中，以便导入 run_crawls
sys.path.append(os.getcwd())
import run_crawls
from scrapy.utils.project import get_project_settings # 导入 Scrapy 设置，用于检查

# 配置 CustomTkinter
ctk.set_appearance_mode("Dark")  # Modes: "System", "Dark", "Light"
ctk.set_default_color_theme("blue")

class BaikeCrawlerApp(ctk.CTk):
    
    def __init__(self):
        super().__init__()

        # --- 配置窗口 ---
        self.title("🌐 跨百科内容聚合器 - Kuro Games Edition")
        self.geometry("800x600")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(3, weight=1)
        
        # --- 变量 ---
        self.output_folder = ctk.StringVar(value=os.path.join(os.getcwd(), "crawled_data"))
        self.search_term = ctk.StringVar(value="")
        
        # --- 界面元素 ---
        self._create_widgets()

    def _create_widgets(self):
        # 1. 侧边栏 (Sidebar)
        self.sidebar_frame = ctk.CTkFrame(self, width=180, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="✅ 爬虫控制台", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # 2. 主控制区 (Main Control)
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=1, rowspan=4, padx=(20, 20), pady=(20, 20), sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(5, weight=1)

        # --- 自定义搜索 ---
        ctk.CTkLabel(self.main_frame, text="1. 搜索条目名称 (必填):").grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")
        self.search_entry = ctk.CTkEntry(self.main_frame, textvariable=self.search_term, placeholder_text="例如：漂泊者 或 维里奈", width=400)
        self.search_entry.grid(row=1, column=0, padx=20, pady=5, sticky="ew")

        # --- 输出路径 ---
        ctk.CTkLabel(self.main_frame, text="2. 结果保存路径:").grid(row=2, column=0, padx=20, pady=(15, 5), sticky="w")
        self.path_entry = ctk.CTkEntry(self.main_frame, textvariable=self.output_folder, width=400)
        self.path_entry.grid(row=3, column=0, padx=20, pady=5, sticky="ew")
        
        self.browse_button = ctk.CTkButton(self.main_frame, text="浏览", command=self.browse_output)
        self.browse_button.grid(row=3, column=1, padx=(0, 20), pady=5, sticky="e")

        # --- 启动按钮 ---
        self.start_button = ctk.CTkButton(self.main_frame, text="🚀 启动跨百科爬取", command=self.start_crawling_thread, height=50, fg_color="green", hover_color="#006400")
        self.start_button.grid(row=4, column=0, columnspan=2, padx=20, pady=(20, 10), sticky="ew")

        # --- 可视化进度条 ---
        self.progress_label = ctk.CTkLabel(self.main_frame, text="当前状态: 待命...", text_color="yellow")
        self.progress_label.grid(row=5, column=0, columnspan=2, padx=20, pady=(20, 5), sticky="sw")
        
        self.progressbar = ctk.CTkProgressBar(self.main_frame, orientation="horizontal", width=700)
        self.progressbar.grid(row=6, column=0, columnspan=2, padx=20, pady=(5, 20), sticky="ew")
        self.progressbar.set(0)

    # --- 界面操作方法 ---

    def browse_output(self):
        # 弹出文件夹选择对话框
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.output_folder.set(folder_selected)

    def start_crawling_thread(self):
        search_term = self.search_term.get().strip()
        output_path = self.output_folder.get().strip()

        if not search_term:
            messagebox.showerror("错误", "请输入搜索条目！")
            return
        
        if not os.path.isdir(output_path):
            try:
                os.makedirs(output_path)
            except Exception as e:
                messagebox.showerror("错误", f"无法创建输出目录：{e}")
                return

        # 禁用按钮，防止重复启动
        self.start_button.configure(state="disabled", text="正在爬取...")
        self.progressbar.set(0)
        self.progress_label.configure(text_color="cyan")
        self.progress_label.configure(text="当前状态: 启动爬虫，请稍候...")
        
        # 使用线程在后台运行爬虫，避免 GUI 冻结
        self.crawler_thread = threading.Thread(target=self.run_crawler_task, args=(search_term, output_path))
        self.crawler_thread.start()

    def run_crawler_task(self, search_term, output_path):
        """
        在后台线程中运行 Scrapy 任务。
        """
        try:
            # --- 模拟进度条更新 (Scrapy 本身难以实时报告进度，这里用模拟) ---
            self.update_progress_simulated(current_progress=0.0, max_progress=0.2, status="初始化和启动爬虫...")
            
            # 使用 Scrapy 内部 API 启动任务
            # 注意：我们必须确保 Scrapy 在正确的路径找到 settings
            
            # 运行 Scrapy 任务 (此处需要修改 run_crawls.py 才能接收 output_path)
            # 由于 run_crawls.py 中 hardcode 了输出路径，我们在这里先模拟
            
            # 实际调用 (需要修改 run_crawls.py 来接受 output_path)
            # run_crawls.start_crawlers(search_term=search_term, output_folder=output_path)
            
            # 简化版：直接调用 run_crawls.py 中硬编码的输出逻辑
            run_crawls.start_crawlers(search_term=search_term, output_filename=os.path.join(output_path, "results"))


            self.update_progress_simulated(current_progress=0.2, max_progress=0.95, status="正在爬取和筛选内容...", total_steps=30, delay=0.1)

            self.after(500, lambda: self.finish_task(success=True))

        except Exception as e:
            self.after(500, lambda: self.finish_task(success=False, error_message=str(e)))


    def update_progress_simulated(self, current_progress, max_progress, status, total_steps=10, delay=0.05):
        """模拟进度条更新，避免 GUI 冻结"""
        step_size = (max_progress - current_progress) / total_steps
        for i in range(total_steps):
            new_progress = current_progress + step_size * (i + 1)
            self.after(int(delay * 1000), lambda p=new_progress, s=status: self._update_gui_progress(p, s))
            time.sleep(delay) # 暂停线程

    def _update_gui_progress(self, progress_value, status_text):
        """线程安全地更新 GUI 元素"""
        self.progressbar.set(progress_value)
        self.progress_label.configure(text=f"当前状态: {status_text} ({int(progress_value * 100)}%)")

    def finish_task(self, success, error_message=None):
        """任务完成后更新 GUI"""
        self.start_button.configure(state="normal", text="🚀 启动跨百科爬取")
        self.progressbar.set(1)
        
        if success:
            self.progress_label.configure(text_color="lightgreen")
            self.progress_label.set_text(f"任务完成！结果已保存到 {self.output_folder.get()}")
            messagebox.showinfo("成功", "爬取任务已成功完成！")
        else:
            self.progress_label.configure(text_color="red")
            self.progress_label.set_text(f"任务失败！请检查日志。")
            messagebox.showerror("失败", f"爬取任务失败，详情请看控制台日志。")


if __name__ == "__main__":
    import time
    app = BaikeCrawlerApp()
    app.mainloop()