Markdown
# MetaForge 2026 · Windows File Attribute & Metadata Studio

A modern, dark-themed bilingual (**繁體中文 / English**) desktop utility for Windows built with Python and Win32 APIs. Easily batch-modify file creation/modification/access timestamps, Windows system flags, and embedded document/media metadata via drag-and-drop.

一個現代化深色介面的雙語（**繁體中文 / English**）Windows 桌面工具，透過 Python 與底層 Win32 API，支援拖放批次修改檔案時間戳記、系統屬性旗標，以及文件與圖片的中繼資料（Metadata）。
[操作介面(中文)
](https://github.com/blues32767/win-file-meta-editor/blob/main/ZHTW-MetaForge_win-file-meta-editor-2026.png)
[操作介面(English)
](https://github.com/blues32767/win-file-meta-editor/blob/main/EN-MetaForge_win-file-meta-editor-2026.png)

windows exe免安裝執行檔下載：https://github.com/blues32767/win-file-meta-editor/releases/download/v1/MetaForge_win-file-meta-editor-2026.exe
---

## ✨ Key Features | 核心特色

* **Modern 2026 UI & Bilingual Switch:** Fluent-inspired Slate & Indigo dark theme with native Windows DWM dark title bar and instant **繁中 / EN** switching.
* **Drag & Drop Batch Processing:** Drag multiple files directly from Windows File Explorer to inspect or apply unified changes in bulk.
* **Low-Level Win32 Timestamps:** Precisely modify **Creation Time**, **Last Write (Modified) Time**, and **Last Access Time** via `kernel32.SetFileTime` (automatically bypasses and restores Read-Only locks).
* **Windows File Attributes:** Toggle `Read-Only`, `Hidden`, `System`, and `Archive` flags in one click.
* **Metadata Editor & Privacy Scrub:** Edit or strip Title, Author, Subject, Tags, and Comments for **Word (`.docx`)**, **Excel (`.xlsx`)**, **PDF (`.pdf`)**, and **JPEG (`.jpg`/`.jpeg`)** without altering your target modification timestamp.

---

## 🚀 Installation & Usage | 安裝與執行

### 1. Run from Source (從原始碼執行)
```bash
git clone [https://github.com/YOUR_USERNAME/metaforge-win.git](https://github.com/YOUR_USERNAME/metaforge-win.git)
cd metaforge-win
pip install tkinterdnd2 python-docx openpyxl pypdf pillow
python MetaForge_2026_GUI-v2.py
2. Standalone Executable (免安裝執行檔)
Download the latest MetaForge_2026.exe from the [suspicious link removed] page and double-click to run—no Python installation required.

🛠️ Tech Stack | 技術架構
GUI Framework: Python tkinter / ttk + tkinterdnd2

System Integration: ctypes (kernel32.dll & dwmapi.dll)

Metadata Parsers: python-docx, openpyxl, pypdf, Pillow

📄 License
MIT License


---

### 三、如何匯出為獨立 `.exe` 執行檔（PyInstaller）

由於您的程式碼使用了 `tkinterdnd2`（包含底層 Tcl/Tk 動態連結庫 `.dll`），打包時必須加上 `--collect-all tkinterdnd2` 參數，否則匯出後的 `.exe` 在開啟拖放功能時會找不到套件資源。

#### 1. 安裝 PyInstaller
在您的專案終端機（`C:\Users\CAJH-209\Desktop\edit-file-data`）中執行：
```bash
uv pip install pyinstaller
(若使用一般環境則執行 pip install pyinstaller)
