import fitz
import os

def pdf_to_images(pdf_path, output_dir):
    """將 PDF 轉換為圖片"""
    doc = fitz.open(pdf_path)
    basename = os.path.splitext(os.path.basename(pdf_path))[0]
    pages_converted = []
    
    for page_index in range(len(doc)):
        page = doc.load_page(page_index)
        pix = page.get_pixmap(alpha=False)
        output_path = os.path.join(
            output_dir, f"{basename}_page_{page_index+1}.png"
        )
        pix.save(output_path)
        pages_converted.append(output_path)
    
    doc.close()
    return pages_converted

if __name__ == "__main__":
    # 直接在這裡設定輸入 PDF 路徑和輸出資料夾
    pdf_path = r"C:\\Users\\user\Downloads\\github-Ran3078-receipt-2025-09-02.pdf"
    output_dir = r"output_folder"

    os.makedirs(output_dir, exist_ok=True)
    converted_files = pdf_to_images(pdf_path, output_dir)
    for file_path in converted_files:
        print(f"Saved {file_path}")