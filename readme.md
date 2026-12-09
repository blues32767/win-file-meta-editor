# MetaForge 2026 · 檔案日期與詳細資訊修改工具
# MetaForge 2026 · File Date & Details Editor

這是一款專為 Windows 設計的免費小工具，讓你不用懂任何程式指令，只要「把檔案拖進去」，就能輕鬆修改檔案的**建立日期、修改日期、作者名稱**，或是**一鍵清除檔案裡的個人隱私資訊**。

A simple, user-friendly Windows desktop tool with a modern dark interface. No coding or command-line skills required—just **drag and drop your files** to easily change their **creation date, modified date, author info**, or **wipe personal metadata** in one click.

---

## 📸 軟體介面預覽 | Interface Preview

![MetaForge 2026 軟體介面截圖](screenshot.png)

> 💡 **小提醒 (Note)：** 請將軟體截圖命名為 `screenshot.png` 並上傳到與本說明檔相同的 GitHub 資料夾中，圖片就會自動顯示在這裡囉！  
> *(Upload a screenshot named `screenshot.png` to the root of this repository to display the preview image above.)*

---

## 📥 立即下載（免安裝） | Download (No Installation Required)

一般使用者不需要安裝 Python，直接下載下方執行檔，點兩下就能使用：  
Regular users do not need to install Python. Just download the `.exe` file below and double-click to run:

👉 **[點此下載 Windows 免安裝版 (MetaForge_win-file-meta-editor-2026.exe)](https://github.com/blues32767/win-file-meta-editor/releases/download/v1/MetaForge_win-file-meta-editor-2026.exe)**

---

## ✨ 這個工具可以幫你做什麼？ | What Can It Do?

1. **隨心修改檔案日期 (Change File Dates)**
   * 自由修改檔案的「建立日期」、「修改日期」與「存取日期」（例如把舊照片或報告的日期改回正確時間）。
   * Freely edit **Creation Time**, **Modified Time**, and **Last Access Time** (e.g., fixing wrong dates on photos or documents).
2. **拖曳就能批次處理 (Drag & Drop Batch Editing)**
   * 一次把幾十個檔案拉進視窗裡，按一下就能全部套用相同的日期或作者設定，省去一個個慢慢改的麻煩。
   * Drag dozens of files into the window at once and apply the same dates or author details to all of them in a single click.
3. **修改或清除作者與個資 (Edit or Wipe Author & Privacy Info)**
   * 支援 **Word (`.docx`)**、**Excel (`.xlsx`)**、**PDF (`.pdf`)** 與 **JPG 照片**，可修改標題、作者、標籤，或勾選「一鍵清除」把隱藏的個人資訊通通刪掉。
   * Supports **Word**, **Excel**, **PDF**, and **JPEG** files. Edit Title, Author, and Tags, or check **"Privacy Scrub"** to strip all hidden personal info before sharing files.
4. **快速設定唯讀與隱藏 (Quick Read-Only & Hidden Flags)**
   * 直接勾選就能將檔案設為「唯讀（防止誤刪修改）」或「隱藏」。
   * Easily toggle **Read-Only** (to prevent accidental edits) or **Hidden** attributes with checkboxes.
5. **中英文介面一鍵切換 (Instant Bilingual Switch)**
   * 點擊右上角按鈕即可隨時在「繁體中文」與「English」之間切換。
   * Click the top-right button anytime to switch between **Traditional Chinese** and **English**.

---

## 📖 三步驟簡單教學 | How to Use (3 Easy Steps)

1. **放入檔案 (Add Files)：** 開啟程式後，直接從資料夾把要修改的檔案「拖進」上方虛線框框內（或按「選擇檔案...」）。
2. **修改內容 (Edit Details)：** 在下方輸入你要的日期時間、勾選屬性，或填寫新的作者／標題（若想清空個資，直接勾選右側「一鍵清除」即可）。
3. **套用完成 (Apply)：** 點擊右下角藍紫色的 **「套用變更至所有檔案」**，看到完成提示就大功告成！

---

## 💻 給開發者：從原始碼執行 | For Developers (Run from Source)

如果你想自行修改程式碼或從 Python 啟動，請先安裝相關套件：  
If you want to run or modify the Python source code directly, install the required packages first:

```bash
git clone https://github.com/blues32767/win-file-meta-editor.git
cd win-file-meta-editor
pip install tkinterdnd2 python-docx openpyxl pypdf pillow
python MetaForge_2026_GUI-v2.py
```

---

## 📄 授權條款 | License
本專案採用 [MIT License](LICENSE) 開放原始碼授權，歡迎自由使用與分享。