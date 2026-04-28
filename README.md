# Image Tools

一個整合 PDF 轉圖片、PDF 頁面裁切、圖片批次重命名的 GUI 工具，基於 Python + Tkinter 開發。

## 功能

- **PDF 轉圖片**：將 PDF 每頁轉存為 PNG 圖片
- **PDF 裁切**：依指定頁碼（支援範圍與組合格式）提取頁面並輸出新 PDF
- **圖片重命名**：批次將資料夾內圖片依序重命名為統一前綴 + 編號格式

## 環境需求

- Python 3.11 以上
- 依賴套件見 `requirements.txt`

## 安裝

```bash
pip install -r requirements.txt
```

> `tkinter` 為 Python 標準函式庫，通常已內建。若執行時提示找不到，請參考各平台安裝說明（Linux 需額外安裝 `python3-tk`）。

## 使用方式

### GUI 模式（建議）

```bash
python image_tools_gui.py
```

開啟後透過分頁切換各功能：

| 分頁 | 功能 |
|------|------|
| PDF 轉圖片 | 選擇 PDF 及輸出資料夾後點「開始轉換」 |
| PDF 裁切 | 選擇輸入／輸出 PDF，輸入頁碼後點「開始裁切」 |
| 圖片重命名 | 選擇資料夾，設定前綴與起始編號後點「開始重命名」 |

### 命令列模式

**PDF 轉圖片**

```bash
python pdf2img.py
```

（直接修改 `pdf2img.py` 內的 `pdf_path` 與 `output_dir` 變數後執行）

**圖片重命名**

```bash
python rename.py [資料夾路徑]
```

省略路徑時預設使用當前目錄。

**PDF 裁切**

`pdf_cutter.py` 提供 `extract_pdf_pages` 與 `parse_page_range` 函式，可直接在程式中引用。

### 頁碼格式說明（PDF 裁切）

| 格式 | 範例 | 說明 |
|------|------|------|
| 單頁 | `1,3,5` | 第 1、3、5 頁 |
| 範圍 | `1-5` | 第 1 到第 5 頁 |
| 組合 | `1,3,5-8,10` | 以上格式混合使用 |

## 專案結構

```
.
├── image_tools_gui.py  # GUI 主程式
├── pdf2img.py          # PDF 轉圖片邏輯
├── pdf_cutter.py       # PDF 頁面裁切邏輯
├── rename.py           # 圖片批次重命名邏輯
├── requirements.txt    # 依賴套件
└── LICENSE             # 授權聲明
```

## 依賴套件

| 套件 | 用途 |
|------|------|
| [PyMuPDF](https://pymupdf.readthedocs.io/) | PDF 讀取、頁面轉圖、頁面提取 |

## 授權

本專案採用 [MIT License](LICENSE) 授權。

## 依賴套件

| 套件 | 用途 |
|------|------|
| [PyMuPDF](https://pymupdf.readthedocs.io/) | PDF 讀取、頁面轉圖、頁面提取 |
