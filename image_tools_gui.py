import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os

# 從其他模組導入功能
from pdf2img import pdf_to_images
from rename import rename_images
from pdf_cutter import extract_pdf_pages, parse_page_range

class ImageToolsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Tools - PDF工具 & 圖片重命名")
        self.root.geometry("650x550")
        
        # 建立 Notebook (分頁)
        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # PDF轉圖片分頁
        self.pdf_frame = ttk.Frame(notebook)
        notebook.add(self.pdf_frame, text="PDF轉圖片")
        self.setup_pdf_tab()
        
        # PDF裁切分頁
        self.cut_frame = ttk.Frame(notebook)
        notebook.add(self.cut_frame, text="PDF裁切")
        self.setup_cut_tab()
        
        # 圖片重命名分頁
        self.rename_frame = ttk.Frame(notebook)
        notebook.add(self.rename_frame, text="圖片重命名")
        self.setup_rename_tab()
    
    def setup_pdf_tab(self):
        # PDF 檔案選擇
        ttk.Label(self.pdf_frame, text="PDF 檔案路徑:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.pdf_path_var = tk.StringVar()
        ttk.Entry(self.pdf_frame, textvariable=self.pdf_path_var, width=50).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(self.pdf_frame, text="選擇檔案", command=self.browse_pdf).grid(row=0, column=2, padx=5, pady=5)
        
        # 輸出資料夾選擇
        ttk.Label(self.pdf_frame, text="輸出資料夾:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.output_dir_var = tk.StringVar(value="output_folder")
        ttk.Entry(self.pdf_frame, textvariable=self.output_dir_var, width=50).grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(self.pdf_frame, text="選擇資料夾", command=self.browse_output_dir).grid(row=1, column=2, padx=5, pady=5)
        
        # 執行按鈕
        ttk.Button(self.pdf_frame, text="開始轉換", command=self.convert_pdf).grid(row=2, column=1, pady=20)
        
        # 結果顯示
        self.pdf_result = tk.Text(self.pdf_frame, height=12, width=70)
        self.pdf_result.grid(row=3, column=0, columnspan=3, padx=5, pady=5)
        
        # 滾動條
        pdf_scrollbar = ttk.Scrollbar(self.pdf_frame, orient="vertical", command=self.pdf_result.yview)
        pdf_scrollbar.grid(row=3, column=3, sticky="ns", pady=5)
        self.pdf_result.configure(yscrollcommand=pdf_scrollbar.set)
    
    def setup_cut_tab(self):
        # 輸入 PDF 檔案選擇
        ttk.Label(self.cut_frame, text="輸入 PDF 檔案:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.input_pdf_var = tk.StringVar()
        ttk.Entry(self.cut_frame, textvariable=self.input_pdf_var, width=50).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(self.cut_frame, text="選擇檔案", command=self.browse_input_pdf).grid(row=0, column=2, padx=5, pady=5)
        
        # 輸出 PDF 檔案選擇
        ttk.Label(self.cut_frame, text="輸出 PDF 檔案:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.output_pdf_var = tk.StringVar(value="extracted_pages.pdf")
        ttk.Entry(self.cut_frame, textvariable=self.output_pdf_var, width=50).grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(self.cut_frame, text="選擇位置", command=self.browse_output_pdf).grid(row=1, column=2, padx=5, pady=5)
        
        # 頁碼輸入
        ttk.Label(self.cut_frame, text="頁碼 (例如: 1,3,5-8):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.pages_var = tk.StringVar(value="1")
        ttk.Entry(self.cut_frame, textvariable=self.pages_var, width=50).grid(row=2, column=1, padx=5, pady=5)
        
        # 說明文字
        help_text = "頁碼格式說明:\n• 單頁: 1,3,5\n• 範圍: 1-5 (第1到第5頁)\n• 組合: 1,3,5-8,10"
        ttk.Label(self.cut_frame, text=help_text, font=("Arial", 8), foreground="gray").grid(row=3, column=0, columnspan=2, sticky="w", padx=5, pady=2)
        
        # 執行按鈕
        ttk.Button(self.cut_frame, text="開始裁切", command=self.cut_pdf).grid(row=4, column=1, pady=20)
        
        # 結果顯示
        self.cut_result = tk.Text(self.cut_frame, height=10, width=70)
        self.cut_result.grid(row=5, column=0, columnspan=3, padx=5, pady=5)
        
        # 滾動條
        cut_scrollbar = ttk.Scrollbar(self.cut_frame, orient="vertical", command=self.cut_result.yview)
        cut_scrollbar.grid(row=5, column=3, sticky="ns", pady=5)
        self.cut_result.configure(yscrollcommand=cut_scrollbar.set)
    
    def setup_rename_tab(self):
        # 資料夾選擇
        ttk.Label(self.rename_frame, text="圖片資料夾:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.folder_var = tk.StringVar()
        ttk.Entry(self.rename_frame, textvariable=self.folder_var, width=50).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(self.rename_frame, text="選擇資料夾", command=self.browse_folder).grid(row=0, column=2, padx=5, pady=5)
        
        # 重命名參數
        ttk.Label(self.rename_frame, text="檔名前綴:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.prefix_var = tk.StringVar(value="img")
        ttk.Entry(self.rename_frame, textvariable=self.prefix_var, width=20).grid(row=1, column=1, sticky="w", padx=5, pady=5)
        
        ttk.Label(self.rename_frame, text="起始編號:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.start_var = tk.StringVar(value="1")
        ttk.Entry(self.rename_frame, textvariable=self.start_var, width=20).grid(row=2, column=1, sticky="w", padx=5, pady=5)
        
        ttk.Label(self.rename_frame, text="編號位數:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.digits_var = tk.StringVar(value="3")
        ttk.Entry(self.rename_frame, textvariable=self.digits_var, width=20).grid(row=3, column=1, sticky="w", padx=5, pady=5)
        
        # 執行按鈕
        ttk.Button(self.rename_frame, text="開始重命名", command=self.rename_images_gui).grid(row=4, column=1, pady=20)
        
        # 結果顯示
        self.rename_result = tk.Text(self.rename_frame, height=12, width=70)
        self.rename_result.grid(row=5, column=0, columnspan=3, padx=5, pady=5)
        
        # 滾動條
        rename_scrollbar = ttk.Scrollbar(self.rename_frame, orient="vertical", command=self.rename_result.yview)
        rename_scrollbar.grid(row=5, column=3, sticky="ns", pady=5)
        self.rename_result.configure(yscrollcommand=rename_scrollbar.set)
    
    def browse_pdf(self):
        filename = filedialog.askopenfilename(
            title="選擇 PDF 檔案",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if filename:
            self.pdf_path_var.set(filename)
    
    def browse_input_pdf(self):
        filename = filedialog.askopenfilename(
            title="選擇要裁切的 PDF 檔案",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if filename:
            self.input_pdf_var.set(filename)
    
    def browse_output_pdf(self):
        filename = filedialog.asksaveasfilename(
            title="選擇輸出 PDF 檔案位置",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if filename:
            self.output_pdf_var.set(filename)
    
    def browse_output_dir(self):
        folder = filedialog.askdirectory(title="選擇輸出資料夾")
        if folder:
            self.output_dir_var.set(folder)
    
    def browse_folder(self):
        folder = filedialog.askdirectory(title="選擇圖片資料夾")
        if folder:
            self.folder_var.set(folder)
    
    def convert_pdf(self):
        pdf_path = self.pdf_path_var.get()
        output_dir = self.output_dir_var.get()
        
        if not pdf_path:
            messagebox.showerror("錯誤", "請選擇 PDF 檔案")
            return
        
        if not os.path.exists(pdf_path):
            messagebox.showerror("錯誤", "PDF 檔案不存在")
            return
        
        try:
            self.pdf_result.delete(1.0, tk.END)
            self.pdf_result.insert(tk.END, "開始轉換...\n")
            self.root.update()
            
            # 建立輸出資料夾
            os.makedirs(output_dir, exist_ok=True)
            
            # 使用導入的函數進行 PDF 轉圖片
            converted_files = pdf_to_images(pdf_path, output_dir)
            
            for file_path in converted_files:
                self.pdf_result.insert(tk.END, f"已儲存: {file_path}\n")
                self.root.update()
            
            self.pdf_result.insert(tk.END, f"\n轉換完成！共 {len(converted_files)} 頁")
            messagebox.showinfo("完成", f"PDF 轉換完成！共 {len(converted_files)} 頁")
            
        except Exception as e:
            messagebox.showerror("錯誤", f"轉換失敗: {str(e)}")
    
    def cut_pdf(self):
        input_pdf = self.input_pdf_var.get()
        output_pdf = self.output_pdf_var.get()
        pages_string = self.pages_var.get()
        
        if not input_pdf:
            messagebox.showerror("錯誤", "請選擇輸入 PDF 檔案")
            return
        
        if not os.path.exists(input_pdf):
            messagebox.showerror("錯誤", "輸入 PDF 檔案不存在")
            return
        
        if not output_pdf:
            messagebox.showerror("錯誤", "請設定輸出 PDF 檔案路徑")
            return
        
        try:
            self.cut_result.delete(1.0, tk.END)
            self.cut_result.insert(tk.END, "開始裁切 PDF...\n")
            self.root.update()
            
            # 解析頁碼
            page_numbers = parse_page_range(pages_string)
            if not page_numbers:
                messagebox.showerror("錯誤", "頁碼格式不正確")
                return
            
            self.cut_result.insert(tk.END, f"要提取的頁碼: {page_numbers}\n")
            self.root.update()
            
            # 執行 PDF 裁切
            count, extracted_pages = extract_pdf_pages(input_pdf, output_pdf, page_numbers)
            
            self.cut_result.insert(tk.END, f"成功提取 {count} 頁\n")
            self.cut_result.insert(tk.END, f"實際提取的頁碼: {extracted_pages}\n")
            self.cut_result.insert(tk.END, f"輸出檔案: {output_pdf}\n")
            
            messagebox.showinfo("完成", f"PDF 裁切完成！\n成功提取 {count} 頁")
            
        except Exception as e:
            messagebox.showerror("錯誤", f"裁切失敗: {str(e)}")
    
    def rename_images_gui(self):
        folder = self.folder_var.get()
        prefix = self.prefix_var.get()
        
        try:
            start = int(self.start_var.get())
            digits = int(self.digits_var.get())
        except ValueError:
            messagebox.showerror("錯誤", "起始編號和編號位數必須是數字")
            return
        
        if not folder:
            messagebox.showerror("錯誤", "請選擇圖片資料夾")
            return
        
        if not os.path.exists(folder):
            messagebox.showerror("錯誤", "資料夾不存在")
            return
        
        try:
            self.rename_result.delete(1.0, tk.END)
            self.rename_result.insert(tk.END, "開始重命名...\n")
            self.root.update()
            
            # 使用導入的函數進行圖片重命名
            count, renamed_files = rename_images(folder, prefix, start, digits)
            
            if count == 0:
                messagebox.showwarning("警告", "資料夾中沒有找到圖片檔案")
                return
            
            for filename in renamed_files:
                self.rename_result.insert(tk.END, f"重命名為: {filename}\n")
                self.root.update()
            
            self.rename_result.insert(tk.END, f"\n重命名完成！共處理 {count} 個檔案")
            messagebox.showinfo("完成", f"重命名完成！共處理 {count} 個檔案")
            
        except Exception as e:
            messagebox.showerror("錯誤", f"重命名失敗: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageToolsGUI(root)
    root.mainloop()