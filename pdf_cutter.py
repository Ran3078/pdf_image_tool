import fitz
import os

def extract_pdf_pages(input_pdf, output_pdf, page_numbers):
    """
    從 PDF 中提取特定頁碼並儲存為新的 PDF
    
    Args:
        input_pdf (str): 輸入 PDF 檔案路徑
        output_pdf (str): 輸出 PDF 檔案路徑
        page_numbers (list): 要提取的頁碼列表 (從1開始)
    
    Returns:
        tuple: (成功提取的頁數, 提取的頁碼列表)
    """
    try:
        # 開啟輸入 PDF
        doc = fitz.open(input_pdf)
        total_pages = len(doc)
        
        # 建立新的 PDF 文件
        new_doc = fitz.open()
        
        extracted_pages = []
        
        # 處理頁碼 (轉換為 0-based index)
        for page_num in page_numbers:
            if 1 <= page_num <= total_pages:
                # 載入頁面
                page = doc.load_page(page_num - 1)  # 轉換為 0-based
                # 插入到新文件
                new_doc.insert_pdf(doc, from_page=page_num - 1, to_page=page_num - 1)
                extracted_pages.append(page_num)
        
        # 儲存新的 PDF
        if extracted_pages:
            new_doc.save(output_pdf)
        
        # 關閉文件
        doc.close()
        new_doc.close()
        
        return len(extracted_pages), extracted_pages
        
    except Exception as e:
        raise Exception(f"PDF 裁切失敗: {str(e)}")

def parse_page_range(page_string):
    """
    解析頁碼字串，支援多種格式
    例如: "1,3,5-8,10" -> [1,3,5,6,7,8,10]
    
    Args:
        page_string (str): 頁碼字串
    
    Returns:
        list: 頁碼列表
    """
    pages = []
    parts = page_string.replace(" ", "").split(",")
    
    for part in parts:
        if "-" in part:
            # 處理範圍 (例如: 5-8)
            start, end = part.split("-", 1)
            try:
                start_page = int(start)
                end_page = int(end)
                pages.extend(range(start_page, end_page + 1))
            except ValueError:
                continue
        else:
            # 處理單一頁碼
            try:
                pages.append(int(part))
            except ValueError:
                continue
    
    # 去除重複並排序
    return sorted(list(set(pages)))

if __name__ == "__main__":
    # 測試用範例
    input_pdf = r"input.pdf"
    output_pdf = r"extracted_pages.pdf"
    page_numbers = [1, 3, 5]  # 要提取的頁碼
    
    try:
        count, extracted = extract_pdf_pages(input_pdf, output_pdf, page_numbers)
        print(f"成功提取 {count} 頁")
        print(f"提取的頁碼: {extracted}")
    except Exception as e:
        print(f"錯誤: {e}")