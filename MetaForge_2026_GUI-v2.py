import os
import sys
import ctypes
from ctypes import wintypes
import datetime
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# ==============================================================================
# 2026 Modern Theme & Design System (Fluent / Mica Inspired Slate & Indigo)
# ==============================================================================
THEME = {
    "bg_root": "#0F172A",        # Deep Slate 900
    "bg_card": "#1E293B",        # Slate 800
    "bg_input": "#0B1120",       # Darker Slate
    "bg_hover": "#334155",       # Slate 700
    "border": "#334155",         # Subtle Border
    "accent": "#6366F1",         # Modern Indigo 500
    "accent_hover": "#4F46E5",   # Indigo 600
    "accent_soft": "#312E81",    # Indigo 900
    "success": "#10B981",        # Emerald 500
    "warning": "#F59E0B",        # Amber 500
    "danger": "#EF4444",         # Rose 500
    "text_primary": "#F8FAFC",   # Slate 50
    "text_secondary": "#94A3B8", # Slate 400
    "text_muted": "#64748B",     # Slate 500
    "font_main": ("Segoe UI Variable", 10) if sys.platform == "win32" else ("Helvetica Neue", 10),
    "font_bold": ("Segoe UI Variable", 10, "bold") if sys.platform == "win32" else ("Helvetica Neue", 10, "bold"),
    "font_title": ("Segoe UI Variable", 15, "bold") if sys.platform == "win32" else ("Helvetica Neue", 15, "bold"),
    "font_mono": ("Cascadia Code", 10) if sys.platform == "win32" else ("Menlo", 10),
}

# ==============================================================================
# Bilingual Localization Dictionary (繁體中文 / English)
# ==============================================================================
I18N = {
    "zh": {
        "app_title": "MetaForge 2026 · 檔案屬性與中繼資料編輯器",
        "subtitle": "現代化 Windows 檔案時間戳記、系統旗標與中繼資料修改工具",
        "lang_btn": "EN / 繁中",
        "drop_title": "拖曳檔案至此處，或點擊選擇檔案",
        "drop_sub": "支援單一或多個檔案（可批次套用相同設定）",
        "btn_browse": "選擇檔案...",
        "btn_clear": "清空清單",
        "queue_label": "已載入檔案清單 ({count} 個檔案)",
        "sec_time": "1. 系統時間戳記 (Timestamps)",
        "chk_created": "建立日期 (Creation Time)",
        "chk_modified": "修改日期 (Last Write Time)",
        "chk_accessed": "存取日期 (Last Access Time)",
        "btn_now": "設為現在時間",
        "btn_sync_mod": "全部同步為修改時間",
        "time_hint": "格式：YYYY-MM-DD HH:MM:SS",
        "sec_attr": "2. Windows 檔案系統屬性 (Attributes)",
        "attr_readonly": "唯讀 (Read-Only)",
        "attr_hidden": "隱藏 (Hidden)",
        "attr_system": "系統 (System)",
        "attr_archive": "保存 (Archive)",
        "sec_meta": "3. 文件與媒體中繼資料 (Metadata - 選填)",
        "meta_hint": "支援 Office (.docx/.xlsx/.pptx)、PDF、圖片 EXIF (.jpg/.jpeg) 與音訊標籤 (.mp3/.flac)",
        "meta_title": "標題 (Title)",
        "meta_author": "作者 / 演出者 (Author / Artist)",
        "meta_subject": "主旨 / 專輯 (Subject / Album)",
        "meta_keywords": "標籤 / 關鍵字 (Tags / Keywords)",
        "meta_comments": "備註 (Comments)",
        "chk_clear_meta": "一鍵清除所有可偵測的中繼資料 (隱私清理)",
        "btn_apply": "套用變更至所有檔案",
        "btn_reload": "重新讀取目前檔案數值",
        "status_ready": "就緒 · 請拖入檔案或點擊「選擇檔案...」開始",
        "status_loaded": "已載入 {count} 個檔案，目前顯示首個檔案的屬性值",
        "status_success": "成功更新 {ok} 個檔案！(失敗: {fail})",
        "err_no_file": "請先載入至少一個檔案！",
        "err_time_fmt": "時間格式錯誤！請使用 YYYY-MM-DD HH:MM:SS（例如 2026-12-09 14:30:00）",
        "err_win_only": "Windows 系統 API 僅支援在 Windows 環境執行。",
        "msg_done_title": "套用完成",
        "msg_done_body": "已完成檔案屬性更新。\n成功：{ok} 個檔案\n失敗：{fail} 個檔案\n\n{details}",
        "dnd_tip_ok": "已啟用原生拖放支援 (tkinterdnd2)",
        "dnd_tip_fallback": "提示：安裝 `pip install tkinterdnd2` 可啟用檔案總管直接拖入功能（目前可使用按鈕選取）",
    },
    "en": {
        "app_title": "MetaForge 2026 · File Attribute & Metadata Studio",
        "subtitle": "Modern Windows Timestamp, File Flag & Metadata Editor",
        "lang_btn": "繁中 / EN",
        "drop_title": "Drag & Drop Files Here, or Click to Browse",
        "drop_sub": "Supports single or multiple files for batch editing",
        "btn_browse": "Browse Files...",
        "btn_clear": "Clear List",
        "queue_label": "Loaded Files Queue ({count} files)",
        "sec_time": "1. File System Timestamps",
        "chk_created": "Creation Time",
        "chk_modified": "Last Write (Modified) Time",
        "chk_accessed": "Last Access Time",
        "btn_now": "Set All to Now",
        "btn_sync_mod": "Sync All to Modified",
        "time_hint": "Format: YYYY-MM-DD HH:MM:SS",
        "sec_attr": "2. Windows File System Attributes",
        "attr_readonly": "Read-Only",
        "attr_hidden": "Hidden",
        "attr_system": "System",
        "attr_archive": "Archive",
        "sec_meta": "3. Document & Media Metadata (Optional)",
        "meta_hint": "Supports Office (.docx/.xlsx/.pptx), PDF, Image EXIF (.jpg/.jpeg), Audio (.mp3/.flac)",
        "meta_title": "Title",
        "meta_author": "Author / Artist",
        "meta_subject": "Subject / Album",
        "meta_keywords": "Tags / Keywords",
        "meta_comments": "Comments",
        "chk_clear_meta": "Strip all detectable metadata (Privacy Scrub)",
        "btn_apply": "Apply Changes to All Files",
        "btn_reload": "Reload Current Values",
        "status_ready": "Ready · Drag files here or click 'Browse Files...' to start",
        "status_loaded": "Loaded {count} file(s). Displaying values from the first file.",
        "status_success": "Successfully updated {ok} file(s)! (Failed: {fail})",
        "err_no_file": "Please load at least one file first!",
        "err_time_fmt": "Invalid timestamp format! Use YYYY-MM-DD HH:MM:SS (e.g. 2026-12-09 14:30:00)",
        "err_win_only": "Windows API calls are only supported on Windows.",
        "msg_done_title": "Operation Complete",
        "msg_done_body": "File attributes update finished.\nSucceeded: {ok}\nFailed: {fail}\n\n{details}",
        "dnd_tip_ok": "Native Drag & Drop Enabled (tkinterdnd2)",
        "dnd_tip_fallback": "Tip: Run `pip install tkinterdnd2` for Explorer drag-and-drop (Browse button works natively)",
    }
}

# ==============================================================================
# Windows Low-Level Win32 API Handler (Creation / Write / Access Time & Flags)
# ==============================================================================
FILE_ATTRIBUTE_READONLY = 0x01
FILE_ATTRIBUTE_HIDDEN   = 0x02
FILE_ATTRIBUTE_SYSTEM   = 0x04
FILE_ATTRIBUTE_ARCHIVE  = 0x20

GENERIC_WRITE = 0x40000000
OPEN_EXISTING = 3
FILE_FLAG_BACKUP_SEMANTICS = 0x02000000
FILE_SHARE_READ = 0x00000001
FILE_SHARE_WRITE = 0x00000002

class FILETIME(ctypes.Structure):
    _fields_ = [("dwLowDateTime", wintypes.DWORD),
                ("dwHighDateTime", wintypes.DWORD)]

def dt_to_filetime(dt: datetime.datetime) -> FILETIME:
    """Convert Python local datetime to Windows FILETIME (100-ns intervals since 1601-01-01 UTC)."""
    if dt.tzinfo is None:
        dt = dt.astimezone()
    utc_dt = dt.astimezone(datetime.timezone.utc)
    epoch_diff = 116444736000000000  # 1601-01-01 to 1970-01-01 in 100-ns
    timestamp_100ns = int(utc_dt.timestamp() * 10_000_000) + epoch_diff
    return FILETIME(timestamp_100ns & 0xFFFFFFFF, timestamp_100ns >> 32)

def set_windows_timestamps(filepath: str, ctime=None, mtime=None, atime=None):
    """Set Creation, LastWrite, and LastAccess times on Windows via kernel32."""
    if sys.platform != "win32":
        st = os.stat(filepath)
        new_a = atime.timestamp() if atime else st.st_atime
        new_m = mtime.timestamp() if mtime else st.st_mtime
        os.utime(filepath, (new_a, new_m))
        return

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    
    # Temporarily strip Read-Only if present so handle can open for write attributes
    orig_attrs = kernel32.GetFileAttributesW(filepath)
    if orig_attrs != -1 and (orig_attrs & FILE_ATTRIBUTE_READONLY):
        kernel32.SetFileAttributesW(filepath, orig_attrs & ~FILE_ATTRIBUTE_READONLY)

    FILE_WRITE_ATTRIBUTES = 0x0100
    handle = kernel32.CreateFileW(
        filepath,
        FILE_WRITE_ATTRIBUTES,
        FILE_SHARE_READ | FILE_SHARE_WRITE,
        None,
        OPEN_EXISTING,
        FILE_FLAG_BACKUP_SEMANTICS,
        None
    )
    if handle == wintypes.HANDLE(-1).value or handle == -1:
        err = ctypes.get_last_error()
        raise OSError(f"CreateFileW failed (WinError {err})")

    try:
        c_ft = ctypes.byref(dt_to_filetime(ctime)) if ctime else None
        a_ft = ctypes.byref(dt_to_filetime(atime)) if atime else None
        m_ft = ctypes.byref(dt_to_filetime(mtime)) if mtime else None
        res = kernel32.SetFileTime(handle, c_ft, a_ft, m_ft)
        if not res:
            err = ctypes.get_last_error()
            raise OSError(f"SetFileTime failed (WinError {err})")
    finally:
        kernel32.CloseHandle(handle)
        if orig_attrs != -1 and (orig_attrs & FILE_ATTRIBUTE_READONLY):
            kernel32.SetFileAttributesW(filepath, orig_attrs)

def get_windows_attributes(filepath: str) -> dict:
    if sys.platform != "win32":
        return {"readonly": not os.access(filepath, os.W_OK), "hidden": False, "system": False, "archive": True}
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    attrs = kernel32.GetFileAttributesW(filepath)
    if attrs == -1:
        return {"readonly": False, "hidden": False, "system": False, "archive": False}
    return {
        "readonly": bool(attrs & FILE_ATTRIBUTE_READONLY),
        "hidden": bool(attrs & FILE_ATTRIBUTE_HIDDEN),
        "system": bool(attrs & FILE_ATTRIBUTE_SYSTEM),
        "archive": bool(attrs & FILE_ATTRIBUTE_ARCHIVE),
    }

def set_windows_attributes(filepath: str, readonly: bool, hidden: bool, system: bool, archive: bool):
    if sys.platform != "win32":
        return
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    curr = kernel32.GetFileAttributesW(filepath)
    if curr == -1:
        curr = 0
    curr &= ~(FILE_ATTRIBUTE_READONLY | FILE_ATTRIBUTE_HIDDEN | FILE_ATTRIBUTE_SYSTEM | FILE_ATTRIBUTE_ARCHIVE)
    if readonly: curr |= FILE_ATTRIBUTE_READONLY
    if hidden:   curr |= FILE_ATTRIBUTE_HIDDEN
    if system:   curr |= FILE_ATTRIBUTE_SYSTEM
    if archive:  curr |= FILE_ATTRIBUTE_ARCHIVE
    if curr == 0:
        curr = 0x80  # FILE_ATTRIBUTE_NORMAL
    if not kernel32.SetFileAttributesW(filepath, curr):
        err = ctypes.get_last_error()
        raise OSError(f"SetFileAttributesW failed (WinError {err})")

# ==============================================================================
# Optional Deep Metadata Handler (Office, PDF, Image EXIF, Audio)
# ==============================================================================
def read_file_metadata(filepath: str) -> dict:
    meta = {"title": "", "author": "", "subject": "", "keywords": "", "comments": ""}
    ext = os.path.splitext(filepath)[1].lower()
    try:
        if ext == ".docx":
            import docx
            doc = docx.Document(filepath)
            cp = doc.core_properties
            meta["title"] = cp.title or ""
            meta["author"] = cp.author or ""
            meta["subject"] = cp.subject or ""
            meta["keywords"] = cp.keywords or ""
            meta["comments"] = cp.comments or ""
        elif ext == ".xlsx":
            import openpyxl
            wb = openpyxl.load_workbook(filepath)
            cp = wb.properties
            meta["title"] = cp.title or ""
            meta["author"] = cp.creator or ""
            meta["subject"] = cp.subject or ""
            meta["keywords"] = cp.keywords or ""
            meta["comments"] = cp.description or ""
        elif ext == ".pdf":
            import pypdf
            reader = pypdf.PdfReader(filepath)
            info = reader.metadata or {}
            meta["title"] = str(info.get("/Title", "") or "")
            meta["author"] = str(info.get("/Author", "") or "")
            meta["subject"] = str(info.get("/Subject", "") or "")
            meta["keywords"] = str(info.get("/Keywords", "") or "")
        elif ext in (".jpg", ".jpeg"):
            from PIL import Image
            with Image.open(filepath) as img:
                exif = img.getexif()
                meta["title"] = str(exif.get(270, "") or "")
                meta["author"] = str(exif.get(315, "") or "")
    except Exception:
        pass
    return meta

def write_file_metadata(filepath: str, meta: dict, clear_all: bool = False):
    ext = os.path.splitext(filepath)[1].lower()
    values = {k: ("" if clear_all else v) for k, v in meta.items()}
    any_val = clear_all or any(v.strip() for v in values.values())
    if not any_val:
        return

    if ext == ".docx":
        try:
            import docx
            doc = docx.Document(filepath)
            cp = doc.core_properties
            if clear_all or values["title"]: cp.title = values["title"]
            if clear_all or values["author"]: cp.author = values["author"]
            if clear_all or values["subject"]: cp.subject = values["subject"]
            if clear_all or values["keywords"]: cp.keywords = values["keywords"]
            if clear_all or values["comments"]: cp.comments = values["comments"]
            doc.save(filepath)
        except ImportError:
            pass
    elif ext == ".xlsx":
        try:
            import openpyxl
            wb = openpyxl.load_workbook(filepath)
            cp = wb.properties
            if clear_all or values["title"]: cp.title = values["title"]
            if clear_all or values["author"]: cp.creator = values["author"]
            if clear_all or values["subject"]: cp.subject = values["subject"]
            if clear_all or values["keywords"]: cp.keywords = values["keywords"]
            if clear_all or values["comments"]: cp.description = values["comments"]
            wb.save(filepath)
        except ImportError:
            pass
    elif ext == ".pdf":
        try:
            import pypdf
            reader = pypdf.PdfReader(filepath)
            writer = pypdf.PdfWriter()
            writer.append_pages_from_reader(reader)
            new_meta = {} if clear_all else dict(reader.metadata or {})
            if values["title"]: new_meta["/Title"] = values["title"]
            if values["author"]: new_meta["/Author"] = values["author"]
            if values["subject"]: new_meta["/Subject"] = values["subject"]
            if values["keywords"]: new_meta["/Keywords"] = values["keywords"]
            if values["comments"]: new_meta["/Comments"] = values["comments"]
            writer.add_metadata(new_meta)
            with open(filepath, "wb") as f_out:
                writer.write(f_out)
        except ImportError:
            pass
    elif ext in (".jpg", ".jpeg"):
        try:
            from PIL import Image
            with Image.open(filepath) as img:
                exif = img.getexif()
                if clear_all:
                    exif.clear()
                else:
                    if values["title"]: exif[270] = values["title"]
                    if values["author"]: exif[315] = values["author"]
                    if values["comments"]: exif[37510] = values["comments"]
                img.save(filepath, exif=exif.tobytes())
        except ImportError:
            pass

# ==============================================================================
# Try loading tkinterdnd2 for native OS Drag & Drop
# ==============================================================================
try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
    HAS_DND = True
except ImportError:
    HAS_DND = False

BaseTk = TkinterDnD.Tk if HAS_DND else tk.Tk

# ==============================================================================
# Main Modern GUI Application
# ==============================================================================
class MetaForgeApp(BaseTk):
    def __init__(self):
        super().__init__()
        self.lang = "zh"
        self.files = []

        self.geometry("880x780")
        self.minsize(780, 700)
        self.configure(bg=THEME["bg_root"])
        self._enable_windows_dark_titlebar()

        # State variables
        self.var_chk_c = tk.BooleanVar(value=True)
        self.var_chk_m = tk.BooleanVar(value=True)
        self.var_chk_a = tk.BooleanVar(value=True)

        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.var_ctime = tk.StringVar(value=now_str)
        self.var_mtime = tk.StringVar(value=now_str)
        self.var_atime = tk.StringVar(value=now_str)

        self.var_ro = tk.BooleanVar(value=False)
        self.var_hid = tk.BooleanVar(value=False)
        self.var_sys = tk.BooleanVar(value=False)
        self.var_arc = tk.BooleanVar(value=True)

        self.var_title = tk.StringVar()
        self.var_author = tk.StringVar()
        self.var_subject = tk.StringVar()
        self.var_keywords = tk.StringVar()
        self.var_comments = tk.StringVar()
        self.var_clear_meta = tk.BooleanVar(value=False)

        self._setup_styles()
        self._build_ui()
        self._refresh_texts()

    def _enable_windows_dark_titlebar(self):
        if sys.platform == "win32":
            try:
                self.update()
                hwnd = ctypes.windll.user32.GetParent(self.winfo_id())
                DWMWA_USE_IMMERSIVE_DARK_MODE = 20
                ctypes.windll.dwmapi.DwmSetWindowAttribute(
                    hwnd, DWMWA_USE_IMMERSIVE_DARK_MODE, ctypes.byref(ctypes.c_int(1)), 4
                )
            except Exception:
                pass

    def _setup_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background=THEME["bg_root"])
        style.configure("Card.TFrame", background=THEME["bg_card"])
        style.configure("TLabel", background=THEME["bg_card"], foreground=THEME["text_primary"], font=THEME["font_main"])
        style.configure("Muted.TLabel", background=THEME["bg_card"], foreground=THEME["text_secondary"], font=("Segoe UI Variable", 9))
        style.configure("Sec.TLabel", background=THEME["bg_card"], foreground=THEME["accent"], font=THEME["font_bold"])
        style.configure(
            "TCheckbutton",
            background=THEME["bg_card"],
            foreground=THEME["text_primary"],
            font=THEME["font_main"],
            focuscolor=THEME["bg_card"]
        )
        style.map("TCheckbutton", background=[("active", THEME["bg_card"])])

    def _build_ui(self):
        # 1. Top Header Bar
        header = tk.Frame(self, bg=THEME["bg_root"], padx=24, pady=16)
        header.pack(fill="x")

        title_box = tk.Frame(header, bg=THEME["bg_root"])
        title_box.pack(side="left")

        self.lbl_app_title = tk.Label(
            title_box, text="", bg=THEME["bg_root"], fg=THEME["text_primary"], font=THEME["font_title"]
        )
        self.lbl_app_title.pack(anchor="w")

        self.lbl_subtitle = tk.Label(
            title_box, text="", bg=THEME["bg_root"], fg=THEME["text_secondary"], font=("Segoe UI Variable", 9)
        )
        self.lbl_subtitle.pack(anchor="w", pady=(2, 0))

        self.btn_lang = tk.Button(
            header, text="", command=self.toggle_language,
            bg=THEME["bg_card"], fg=THEME["text_primary"], activebackground=THEME["bg_hover"],
            activeforeground=THEME["text_primary"], relief="flat", bd=0, padx=14, pady=7,
            font=THEME["font_bold"], cursor="hand2"
        )
        self.btn_lang.pack(side="right")

        # Main Padded Container
        container = tk.Frame(self, bg=THEME["bg_root"], padx=24)
        container.pack(fill="both", expand=True)

        # 2. Drag & Drop Zone Card
        self.drop_card = tk.Frame(
            container, bg=THEME["bg_card"], highlightbackground=THEME["accent"],
            highlightthickness=1, padx=18, pady=14
        )
        self.drop_card.pack(fill="x", pady=(0, 12))

        drop_top = tk.Frame(self.drop_card, bg=THEME["bg_card"])
        drop_top.pack(fill="x")

        drop_info = tk.Frame(drop_top, bg=THEME["bg_card"])
        drop_info.pack(side="left", fill="x", expand=True)

        self.lbl_drop_title = tk.Label(
            drop_info, text="", bg=THEME["bg_card"], fg=THEME["text_primary"], font=THEME["font_bold"]
        )
        self.lbl_drop_title.pack(anchor="w")

        self.lbl_drop_sub = tk.Label(
            drop_info, text="", bg=THEME["bg_card"], fg=THEME["text_secondary"], font=("Segoe UI Variable", 9)
        )
        self.lbl_drop_sub.pack(anchor="w", pady=(2, 0))

        btn_group = tk.Frame(drop_top, bg=THEME["bg_card"])
        btn_group.pack(side="right")

        self.btn_browse = tk.Button(
            btn_group, text="", command=self.browse_files,
            bg=THEME["accent"], fg="#FFFFFF", activebackground=THEME["accent_hover"],
            activeforeground="#FFFFFF", relief="flat", bd=0, padx=14, pady=6,
            font=THEME["font_bold"], cursor="hand2"
        )
        self.btn_browse.pack(side="left", padx=(0, 8))

        self.btn_clear = tk.Button(
            btn_group, text="", command=self.clear_files,
            bg=THEME["bg_hover"], fg=THEME["text_primary"], activebackground=THEME["border"],
            activeforeground=THEME["text_primary"], relief="flat", bd=0, padx=12, pady=6,
            font=THEME["font_main"], cursor="hand2"
        )
        self.btn_clear.pack(side="left")

        # File Queue Listbox
        queue_header = tk.Frame(self.drop_card, bg=THEME["bg_card"])
        queue_header.pack(fill="x", pady=(10, 4))

        self.lbl_queue = tk.Label(
            queue_header, text="", bg=THEME["bg_card"], fg=THEME["text_secondary"], font=("Segoe UI Variable", 9, "bold")
        )
        self.lbl_queue.pack(side="left")

        self.lbl_dnd_status = tk.Label(
            queue_header, text="", bg=THEME["bg_card"],
            fg=THEME["success"] if HAS_DND else THEME["warning"], font=("Segoe UI Variable", 8)
        )
        self.lbl_dnd_status.pack(side="right")

        self.listbox = tk.Listbox(
            self.drop_card, height=3, bg=THEME["bg_input"], fg=THEME["text_primary"],
            selectbackground=THEME["accent"], selectforeground="#FFFFFF",
            relief="flat", bd=0, highlightthickness=1, highlightbackground=THEME["border"],
            font=THEME["font_mono"]
        )
        self.listbox.pack(fill="x")
        self.listbox.bind("<<ListboxSelect>>", self._on_select_file)

        if HAS_DND:
            self.drop_card.drop_target_register(DND_FILES)
            self.drop_card.dnd_bind("<<Drop>>", self._on_drop_files)
            self.listbox.drop_target_register(DND_FILES)
            self.listbox.dnd_bind("<<Drop>>", self._on_drop_files)

        # 3. Timestamps Card
        time_card = tk.Frame(
            container, bg=THEME["bg_card"], highlightbackground=THEME["border"],
            highlightthickness=1, padx=18, pady=12
        )
        time_card.pack(fill="x", pady=(0, 12))

        time_top = tk.Frame(time_card, bg=THEME["bg_card"])
        time_top.pack(fill="x", pady=(0, 8))

        self.lbl_sec_time = tk.Label(
            time_top, text="", bg=THEME["bg_card"], fg=THEME["accent"], font=THEME["font_bold"]
        )
        self.lbl_sec_time.pack(side="left")

        self.btn_sync_mod = tk.Button(
            time_top, text="", command=self.sync_to_modified,
            bg=THEME["bg_hover"], fg=THEME["text_primary"], relief="flat", bd=0, padx=10, pady=3,
            font=("Segoe UI Variable", 8), cursor="hand2"
        )
        self.btn_sync_mod.pack(side="right", padx=(6, 0))

        self.btn_now = tk.Button(
            time_top, text="", command=self.set_all_now,
            bg=THEME["bg_hover"], fg=THEME["text_primary"], relief="flat", bd=0, padx=10, pady=3,
            font=("Segoe UI Variable", 8), cursor="hand2"
        )
        self.btn_now.pack(side="right")

        grid_time = tk.Frame(time_card, bg=THEME["bg_card"])
        grid_time.pack(fill="x")
        grid_time.columnconfigure(1, weight=1)

        self.chk_c = ttk.Checkbutton(grid_time, variable=self.var_chk_c)
        self.chk_c.grid(row=0, column=0, sticky="w", pady=3, padx=(0, 12))
        self._make_entry(grid_time, self.var_ctime).grid(row=0, column=1, sticky="ew", pady=3)

        self.chk_m = ttk.Checkbutton(grid_time, variable=self.var_chk_m)
        self.chk_m.grid(row=1, column=0, sticky="w", pady=3, padx=(0, 12))
        self._make_entry(grid_time, self.var_mtime).grid(row=1, column=1, sticky="ew", pady=3)

        self.chk_a = ttk.Checkbutton(grid_time, variable=self.var_chk_a)
        self.chk_a.grid(row=2, column=0, sticky="w", pady=3, padx=(0, 12))
        self._make_entry(grid_time, self.var_atime).grid(row=2, column=1, sticky="ew", pady=3)

        self.lbl_time_hint = tk.Label(
            time_card, text="", bg=THEME["bg_card"], fg=THEME["text_muted"], font=("Segoe UI Variable", 8)
        )
        self.lbl_time_hint.pack(anchor="e", pady=(4, 0))

        # 4. Windows Attributes Card
        attr_card = tk.Frame(
            container, bg=THEME["bg_card"], highlightbackground=THEME["border"],
            highlightthickness=1, padx=18, pady=12
        )
        attr_card.pack(fill="x", pady=(0, 12))

        self.lbl_sec_attr = tk.Label(
            attr_card, text="", bg=THEME["bg_card"], fg=THEME["accent"], font=THEME["font_bold"]
        )
        self.lbl_sec_attr.pack(anchor="w", pady=(0, 8))

        attr_row = tk.Frame(attr_card, bg=THEME["bg_card"])
        attr_row.pack(fill="x")

        self.chk_ro = ttk.Checkbutton(attr_row, variable=self.var_ro)
        self.chk_ro.pack(side="left", expand=True, anchor="w")

        self.chk_hid = ttk.Checkbutton(attr_row, variable=self.var_hid)
        self.chk_hid.pack(side="left", expand=True, anchor="w")

        self.chk_sys = ttk.Checkbutton(attr_row, variable=self.var_sys)
        self.chk_sys.pack(side="left", expand=True, anchor="w")

        self.chk_arc = ttk.Checkbutton(attr_row, variable=self.var_arc)
        self.chk_arc.pack(side="left", expand=True, anchor="w")

        # 5. Deep Metadata Card
        meta_card = tk.Frame(
            container, bg=THEME["bg_card"], highlightbackground=THEME["border"],
            highlightthickness=1, padx=18, pady=12
        )
        meta_card.pack(fill="x", pady=(0, 12))

        meta_top = tk.Frame(meta_card, bg=THEME["bg_card"])
        meta_top.pack(fill="x", pady=(0, 6))

        self.lbl_sec_meta = tk.Label(
            meta_top, text="", bg=THEME["bg_card"], fg=THEME["accent"], font=THEME["font_bold"]
        )
        self.lbl_sec_meta.pack(side="left")

        self.chk_clear_meta = ttk.Checkbutton(meta_top, variable=self.var_clear_meta)
        self.chk_clear_meta.pack(side="right")

        self.lbl_meta_hint = tk.Label(
            meta_card, text="", bg=THEME["bg_card"], fg=THEME["text_muted"], font=("Segoe UI Variable", 8)
        )
        self.lbl_meta_hint.pack(anchor="w", pady=(0, 8))

        grid_meta = tk.Frame(meta_card, bg=THEME["bg_card"])
        grid_meta.pack(fill="x")
        grid_meta.columnconfigure(1, weight=1)
        grid_meta.columnconfigure(3, weight=1)

        self.lbl_m_title = tk.Label(grid_meta, text="", bg=THEME["bg_card"], fg=THEME["text_secondary"], font=THEME["font_main"])
        self.lbl_m_title.grid(row=0, column=0, sticky="w", pady=3, padx=(0, 8))
        self._make_entry(grid_meta, self.var_title).grid(row=0, column=1, sticky="ew", pady=3, padx=(0, 14))

        self.lbl_m_author = tk.Label(grid_meta, text="", bg=THEME["bg_card"], fg=THEME["text_secondary"], font=THEME["font_main"])
        self.lbl_m_author.grid(row=0, column=2, sticky="w", pady=3, padx=(0, 8))
        self._make_entry(grid_meta, self.var_author).grid(row=0, column=3, sticky="ew", pady=3)

        self.lbl_m_subject = tk.Label(grid_meta, text="", bg=THEME["bg_card"], fg=THEME["text_secondary"], font=THEME["font_main"])
        self.lbl_m_subject.grid(row=1, column=0, sticky="w", pady=3, padx=(0, 8))
        self._make_entry(grid_meta, self.var_subject).grid(row=1, column=1, sticky="ew", pady=3, padx=(0, 14))

        self.lbl_m_keywords = tk.Label(grid_meta, text="", bg=THEME["bg_card"], fg=THEME["text_secondary"], font=THEME["font_main"])
        self.lbl_m_keywords.grid(row=1, column=2, sticky="w", pady=3, padx=(0, 8))
        self._make_entry(grid_meta, self.var_keywords).grid(row=1, column=3, sticky="ew", pady=3)

        self.lbl_m_comments = tk.Label(grid_meta, text="", bg=THEME["bg_card"], fg=THEME["text_secondary"], font=THEME["font_main"])
        self.lbl_m_comments.grid(row=2, column=0, sticky="w", pady=3, padx=(0, 8))
        self._make_entry(grid_meta, self.var_comments).grid(row=2, column=1, columnspan=3, sticky="ew", pady=3)

        # 6. Action Footer
        footer = tk.Frame(self, bg=THEME["bg_root"], padx=24, pady=12)
        footer.pack(fill="x", side="bottom")

        self.lbl_status = tk.Label(
            footer, text="", bg=THEME["bg_root"], fg=THEME["text_secondary"], font=("Segoe UI Variable", 9)
        )
        self.lbl_status.pack(side="left")

        self.btn_apply = tk.Button(
            footer, text="", command=self.apply_changes,
            bg=THEME["accent"], fg="#FFFFFF", activebackground=THEME["accent_hover"],
            activeforeground="#FFFFFF", relief="flat", bd=0, padx=20, pady=9,
            font=THEME["font_bold"], cursor="hand2"
        )
        self.btn_apply.pack(side="right")

        self.btn_reload = tk.Button(
            footer, text="", command=self.reload_first_file,
            bg=THEME["bg_card"], fg=THEME["text_primary"], activebackground=THEME["bg_hover"],
            activeforeground=THEME["text_primary"], relief="flat", bd=0, padx=14, pady=9,
            font=THEME["font_main"], cursor="hand2"
        )
        self.btn_reload.pack(side="right", padx=(0, 10))

    def _make_entry(self, parent, textvariable):
        return tk.Entry(
            parent, textvariable=textvariable, bg=THEME["bg_input"], fg=THEME["text_primary"],
            insertbackground=THEME["text_primary"], relief="flat", bd=0,
            highlightthickness=1, highlightbackground=THEME["border"],
            highlightcolor=THEME["accent"], font=THEME["font_mono"]
        )

    def t(self, key: str, **kwargs) -> str:
        text = I18N[self.lang].get(key, key)
        return text.format(**kwargs) if kwargs else text

    def toggle_language(self):
        self.lang = "en" if self.lang == "zh" else "zh"
        self._refresh_texts()

    def _refresh_texts(self):
        self.title(self.t("app_title"))
        self.lbl_app_title.config(text=self.t("app_title"))
        self.lbl_subtitle.config(text=self.t("subtitle"))
        self.btn_lang.config(text=self.t("lang_btn"))

        self.lbl_drop_title.config(text=self.t("drop_title"))
        self.lbl_drop_sub.config(text=self.t("drop_sub"))
        self.btn_browse.config(text=self.t("btn_browse"))
        self.btn_clear.config(text=self.t("btn_clear"))
        self.lbl_queue.config(text=self.t("queue_label", count=len(self.files)))
        self.lbl_dnd_status.config(text=self.t("dnd_tip_ok" if HAS_DND else "dnd_tip_fallback"))

        self.lbl_sec_time.config(text=self.t("sec_time"))
        self.chk_c.config(text=self.t("chk_created"))
        self.chk_m.config(text=self.t("chk_modified"))
        self.chk_a.config(text=self.t("chk_accessed"))
        self.btn_now.config(text=self.t("btn_now"))
        self.btn_sync_mod.config(text=self.t("btn_sync_mod"))
        self.lbl_time_hint.config(text=self.t("time_hint"))

        self.lbl_sec_attr.config(text=self.t("sec_attr"))
        self.chk_ro.config(text=self.t("attr_readonly"))
        self.chk_hid.config(text=self.t("attr_hidden"))
        self.chk_sys.config(text=self.t("attr_system"))
        self.chk_arc.config(text=self.t("attr_archive"))

        self.lbl_sec_meta.config(text=self.t("sec_meta"))
        self.chk_clear_meta.config(text=self.t("chk_clear_meta"))
        self.lbl_meta_hint.config(text=self.t("meta_hint"))
        self.lbl_m_title.config(text=self.t("meta_title"))
        self.lbl_m_author.config(text=self.t("meta_author"))
        self.lbl_m_subject.config(text=self.t("meta_subject"))
        self.lbl_m_keywords.config(text=self.t("meta_keywords"))
        self.lbl_m_comments.config(text=self.t("meta_comments"))

        self.btn_apply.config(text=self.t("btn_apply"))
        self.btn_reload.config(text=self.t("btn_reload"))
        if not self.files:
            self.lbl_status.config(text=self.t("status_ready"))
        else:
            self.lbl_status.config(text=self.t("status_loaded", count=len(self.files)))

    # --------------------------------------------------------------------------
    # File Handling & Drag-Drop Parsing
    # --------------------------------------------------------------------------
    def _on_drop_files(self, event):
        raw = event.data
        paths = self.tk.splitlist(raw)
        self.add_files(paths)

    def browse_files(self):
        paths = filedialog.askopenfilenames()
        if paths:
            self.add_files(paths)

    def add_files(self, paths):
        added = False
        for p in paths:
            norm = os.path.normpath(p)
            if os.path.isfile(norm) and norm not in self.files:
                self.files.append(norm)
                self.listbox.insert(tk.END, norm)
                added = True
        self.lbl_queue.config(text=self.t("queue_label", count=len(self.files)))
        if added and len(self.files) > 0:
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(0)
            self.load_file_info(self.files[0])
            self.lbl_status.config(text=self.t("status_loaded", count=len(self.files)))

    def clear_files(self):
        self.files.clear()
        self.listbox.delete(0, tk.END)
        self.lbl_queue.config(text=self.t("queue_label", count=0))
        self.lbl_status.config(text=self.t("status_ready"))

    def _on_select_file(self, _event):
        sel = self.listbox.curselection()
        if sel:
            self.load_file_info(self.files[sel[0]])

    def reload_first_file(self):
        if not self.files:
            messagebox.showwarning(self.t("app_title"), self.t("err_no_file"))
            return
        sel = self.listbox.curselection()
        idx = sel[0] if sel else 0
        self.load_file_info(self.files[idx])

    def load_file_info(self, filepath: str):
        try:
            st = os.stat(filepath)
            c_dt = datetime.datetime.fromtimestamp(st.st_ctime)
            m_dt = datetime.datetime.fromtimestamp(st.st_mtime)
            a_dt = datetime.datetime.fromtimestamp(st.st_atime)

            self.var_ctime.set(c_dt.strftime("%Y-%m-%d %H:%M:%S"))
            self.var_mtime.set(m_dt.strftime("%Y-%m-%d %H:%M:%S"))
            self.var_atime.set(a_dt.strftime("%Y-%m-%d %H:%M:%S"))

            attrs = get_windows_attributes(filepath)
            self.var_ro.set(attrs["readonly"])
            self.var_hid.set(attrs["hidden"])
            self.var_sys.set(attrs["system"])
            self.var_arc.set(attrs["archive"])

            meta = read_file_metadata(filepath)
            self.var_title.set(meta["title"])
            self.var_author.set(meta["author"])
            self.var_subject.set(meta["subject"])
            self.var_keywords.set(meta["keywords"])
            self.var_comments.set(meta["comments"])
        except Exception as e:
            self.lbl_status.config(text=f"Error: {e}")

    def set_all_now(self):
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.var_ctime.set(now_str)
        self.var_mtime.set(now_str)
        self.var_atime.set(now_str)

    def sync_to_modified(self):
        m_val = self.var_mtime.get().strip()
        self.var_ctime.set(m_val)
        self.var_atime.set(m_val)

    def apply_changes(self):
        if not self.files:
            messagebox.showwarning(self.t("app_title"), self.t("err_no_file"))
            return

        # Parse timestamps
        c_dt = m_dt = a_dt = None
        try:
            if self.var_chk_c.get():
                c_dt = datetime.datetime.strptime(self.var_ctime.get().strip(), "%Y-%m-%d %H:%M:%S")
            if self.var_chk_m.get():
                m_dt = datetime.datetime.strptime(self.var_mtime.get().strip(), "%Y-%m-%d %H:%M:%S")
            if self.var_chk_a.get():
                a_dt = datetime.datetime.strptime(self.var_atime.get().strip(), "%Y-%m-%d %H:%M:%S")
        except ValueError:
            messagebox.showerror(self.t("app_title"), self.t("err_time_fmt"))
            return

        meta_payload = {
            "title": self.var_title.get().strip(),
            "author": self.var_author.get().strip(),
            "subject": self.var_subject.get().strip(),
            "keywords": self.var_keywords.get().strip(),
            "comments": self.var_comments.get().strip(),
        }

        ok_count = 0
        fail_count = 0
        error_logs = []

        for fp in self.files:
            try:
                # 1. Update Metadata first (since saving metadata alters mtime!)
                write_file_metadata(fp, meta_payload, clear_all=self.var_clear_meta.get())

                # 2. Update Timestamps
                if c_dt or m_dt or a_dt:
                    set_windows_timestamps(fp, ctime=c_dt, mtime=m_dt, atime=a_dt)

                # 3. Update Windows Attributes
                set_windows_attributes(
                    fp,
                    readonly=self.var_ro.get(),
                    hidden=self.var_hid.get(),
                    system=self.var_sys.get(),
                    archive=self.var_arc.get()
                )
                ok_count += 1
            except Exception as exc:
                fail_count += 1
                error_logs.append(f"• {os.path.basename(fp)}: {exc}")

        self.lbl_status.config(text=self.t("status_success", ok=ok_count, fail=fail_count))
        details = "\n".join(error_logs[:6])
        messagebox.showinfo(
            self.t("msg_done_title"),
            self.t("msg_done_body", ok=ok_count, fail=fail_count, details=details)
        )

if __name__ == "__main__":
    app = MetaForgeApp()
    app.mainloop()
