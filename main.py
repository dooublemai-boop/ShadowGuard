import sys
import os
import time
import ctypes
import urllib.parse
import webbrowser
import win32gui
import win32con
import win32api
import winreg

from PySide6.QtCore import Qt, QThread, Signal, QPropertyAnimation, QEasingCurve, QSettings
from PySide6.QtGui import QPainter, QColor, QBrush, QPixmap, QPainterPath, QAction, QIcon
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                               QPushButton, QLabel, QComboBox, QFileDialog, 
                               QGroupBox, QSlider, QColorDialog, QDialog, QTextEdit,
                               QSystemTrayIcon, QMenu, QInputDialog, QMessageBox, QLineEdit,
                               QStyle, QCheckBox, QFormLayout)

from pynput import keyboard, mouse

APP_VERSION = "V1.1"

def resource_path(relative_path):
    """
    获取资源的绝对路径，兼容开发环境和PyInstaller打包后的环境。
    """
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def set_autostart_registry(enable=True):
    """设置或取消 Windows 开机自启动"""
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    app_name = "ShadowGuardPro"
    exec_path = f'"{sys.executable}" --silent' 
    
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_ALL_ACCESS)
        if enable:
            winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, exec_path)
        else:
            try:
                winreg.DeleteValue(key, app_name)
            except FileNotFoundError:
                pass
        winreg.CloseKey(key)
    except Exception as e:
        print(f"Failed to set autostart: {e}")

# ==========================================
# 国际化语言包 (i18n)
# ==========================================
I18N = {
    "zh_CN": {
        "group1": "1. 目标窗口选择",
        "refresh": "↻ 刷新列表",
        "bind": "🛡️ 绑定并开启保护",
        "protected": "✅ 已开启保护",
        "group2": "2. 遮罩视觉调节",
        "btn_white": "⬜ 磨砂玻璃 (默认)",
        "btn_color": "🎨 自定义色块",
        "btn_image": "🖼️ 选择自定义背景图片",
        "opacity": "遮罩浓度:",
        "lang": "🌐 语言:",
        "feedback": "✉️ 意见反馈",
        "settings": "⚙️ 软件设置",
        "tips": "💡 <b>解锁暗号说明：</b><br>"
                "1. 按住键盘上的 <span style='color:#89b4fa'><b>Alt</b></span> 键不放。<br>"
                "2. 鼠标移动到屏幕最底部的<span style='color:#89b4fa'><b>任务栏</b></span>区域。<br>"
                "3. 快速<span style='color:#89b4fa'><b>双击</b></span>鼠标左键。<br>"
                "<span style='color:#6c7086; font-size:12px'>※ 目标软件最小化后再打开，遮罩将自动重置。</span><br><br>"
                "🔒 <b>安全密码说明：</b><br>"
                "退出软件时需输入密码进行验证，防止保护被他人强制关闭。<span style='color:#6c7086; font-size:12px'>（默认密码：123）</span>",
        "fb_title": "意见反馈",
        "fb_desc": "请描述您遇到的问题或建议：",
        "fb_send": "发送邮件",
        "protecting": "保护中: ",
        "select_target_prompt": "--- 点击这里选择目标窗口 ---",
        "fb_email_provider": "选择发件邮箱:",
        "st_title": "软件设置",
        "st_autostart": "开机自动运行 (静默隐藏到托盘)",
        "st_pwd_group": "修改退出密码",
        "st_pwd_default": "(初始默认密码: 123)",
        "st_pwd_old": "旧密码:",
        "st_pwd_new": "新密码:",
        "st_pwd_confirm": "确认新密码:",
        "st_pwd_save": "保存新密码",
        "st_pwd_err_old": "旧密码错误！",
        "st_pwd_err_match": "两次输入的新密码不一致！",
        "st_pwd_success": "密码修改成功！",
    },
    "zh_TW": {
        "group1": "1. 目標視窗選擇",
        "refresh": "↻ 刷新列表",
        "bind": "🛡️ 綁定並開啟保護",
        "protected": "✅ 已開啟保護",
        "group2": "2. 遮罩視覺調節",
        "btn_white": "⬜ 毛玻璃 (預設)",
        "btn_color": "🎨 自訂色塊",
        "btn_image": "🖼️ 選擇自訂背景圖片",
        "opacity": "遮罩濃度:",
        "lang": "🌐 語言:",
        "feedback": "✉️ 意見回饋",
        "settings": "⚙️ 軟體設置",
        "tips": "💡 <b>解鎖暗號說明：</b><br>"
                "1. 按住鍵盤上的 <span style='color:#89b4fa'><b>Alt</b></span> 鍵不放。<br>"
                "2. 滑鼠移動到螢幕最底部的<span style='color:#89b4fa'><b>工作列</b></span>區域。<br>"
                "3. 快速<span style='color:#89b4fa'><b>雙擊</b></span>滑鼠左鍵。<br>"
                "<span style='color:#6c7086; font-size:12px'>※ 目標軟體最小化後再打開，遮罩將自動重置。</span><br><br>"
                "🔒 <b>安全密碼說明：</b><br>"
                "退出軟體時需輸入密碼進行驗證，防止保護被他人強制關閉。<span style='color:#6c7086; font-size:12px'>（預設密碼：123）</span>",
        "fb_title": "意見回饋",
        "fb_desc": "請描述您遇到的問題或建議：",
        "fb_send": "發送郵件",
        "protecting": "保護中: ",
        "select_target_prompt": "--- 點擊這裡選擇目標視窗 ---",
        "fb_email_provider": "選擇發件信箱:",
        "st_title": "軟體設置",
        "st_autostart": "開機自動運行 (靜默隱藏到托盤)",
        "st_pwd_group": "修改退出密碼",
        "st_pwd_default": "(初始預設密碼: 123)",
        "st_pwd_old": "舊密碼:",
        "st_pwd_new": "新密碼:",
        "st_pwd_confirm": "確認新密碼:",
        "st_pwd_save": "保存新密碼",
        "st_pwd_err_old": "舊密碼錯誤！",
        "st_pwd_err_match": "兩次輸入的新密碼不一致！",
        "st_pwd_success": "密碼修改成功！",
    },
    "en_US": {
        "group1": "1. Target Window Selection",
        "refresh": "↻ Refresh List",
        "bind": "🛡️ Bind & Protect",
        "protected": "✅ Protection Active",
        "group2": "2. Visual Settings",
        "btn_white": "⬜ Frosted Glass (Default)",
        "btn_color": "🎨 Custom Color",
        "btn_image": "🖼️ Custom Background Image",
        "opacity": "Mask Density:",
        "lang": "🌐 Language:",
        "feedback": "✉️ Feedback",
        "settings": "⚙️ Settings",
        "tips": "💡 <b>Unlock Instructions:</b><br>"
                "1. Hold the <span style='color:#89b4fa'><b>Alt</b></span> key.<br>"
                "2. Move cursor to the <span style='color:#89b4fa'><b>Taskbar</b></span> at the bottom.<br>"
                "3. <span style='color:#89b4fa'><b>Double-click</b></span> the left mouse button.<br>"
                "<span style='color:#6c7086; font-size:12px'>※ Mask auto-resets when target is minimized.</span><br><br>"
                "🔒 <b>Security Password:</b><br>"
                "A password is required to exit the software to prevent unauthorized closure. <span style='color:#6c7086; font-size:12px'>(Default: 123)</span>",
        "fb_title": "Submit Feedback",
        "fb_desc": "Please describe your issue or suggestion:",
        "fb_send": "Send Email",
        "protecting": "Protecting: ",
        "select_target_prompt": "--- Click here to select target window ---",
        "fb_email_provider": "Email Provider:",
        "st_title": "Settings",
        "st_autostart": "Auto-start on boot (Silent in tray)",
        "st_pwd_group": "Change Exit Password",
        "st_pwd_default": "(Initial default password: 123)",
        "st_pwd_old": "Old Password:",
        "st_pwd_new": "New Password:",
        "st_pwd_confirm": "Confirm Password:",
        "st_pwd_save": "Save Password",
        "st_pwd_err_old": "Incorrect old password!",
        "st_pwd_err_match": "New passwords do not match!",
        "st_pwd_success": "Password changed successfully!",
    },
    "ja_JP": {
        "group1": "1. ターゲットウィンドウ",
        "refresh": "↻ リストを更新",
        "bind": "🛡️ 保護を有効にする",
        "protected": "✅ 保護が有効です",
        "group2": "2. 視覚設定",
        "btn_white": "⬜ すりガラス",
        "btn_color": "🎨 カスタムカラー",
        "btn_image": "🖼️ 背景画像",
        "opacity": "不透明度:",
        "lang": "🌐 言語:",
        "feedback": "✉️ フィードバック",
        "settings": "⚙️ 設定",
        "tips": "💡 <b>ロック解除手順:</b><br>1. <span style='color:#89b4fa'><b>Alt</b></span> キーを押す。<br>2. <span style='color:#89b4fa'><b>タスクバー</b></span>に移動。<br>3. <span style='color:#89b4fa'><b>ダブルクリック</b></span>。<br><br>🔒 <b>セキュリティパスワード:</b><br>不正な終了を防ぐため、終了時にパスワードが必要です。（デフォルト: 123）",
        "fb_title": "フィードバック",
        "fb_desc": "問題を入力してください:",
        "fb_send": "送信",
        "protecting": "保護中: ",
        "select_target_prompt": "--- 選択 ---",
        "fb_email_provider": "メールプロバイダ:",
        "st_title": "設定",
        "st_autostart": "スタートアップに登録",
        "st_pwd_group": "パスワードの変更",
        "st_pwd_default": "(デフォルト: 123)",
        "st_pwd_old": "現在の:",
        "st_pwd_new": "新しい:",
        "st_pwd_confirm": "確認:",
        "st_pwd_save": "保存",
        "st_pwd_err_old": "パスワードが間違っています",
        "st_pwd_err_match": "一致しません",
        "st_pwd_success": "変更されました",
    },
    "ko_KR": {"settings": "⚙️ 설정", "group1": "1. 대상 창 선택", "refresh": "↻ 새로고침", "bind": "🛡️ 보호 활성화", "protected": "✅ 보호됨", "group2": "2. 시각 설정", "btn_white": "⬜ 불투명 유리", "btn_color": "🎨 색상", "btn_image": "🖼️ 이미지", "opacity": "농도:", "lang": "🌐 언어:", "feedback": "✉️ 피드백", "tips": "💡 잠금 해제 방법: Alt + 작업 표시줄 더블클릭<br><br>🔒 종료 시 무단 종료를 방지하기 위해 비밀번호가 필요합니다. (기본값: 123)", "fb_title": "피드백", "fb_desc": "문제 설명:", "fb_send": "전송", "protecting": "보호 중: ", "select_target_prompt": "--- 선택 ---", "fb_email_provider": "이메일:", "st_title": "설정", "st_autostart": "자동 시작", "st_pwd_group": "비밀번호 변경", "st_pwd_default": "(기본값: 123)", "st_pwd_old": "이전:", "st_pwd_new": "새:", "st_pwd_confirm": "확인:", "st_pwd_save": "저장", "st_pwd_err_old": "오류", "st_pwd_err_match": "불일치", "st_pwd_success": "성공"},
    "es_ES": {"settings": "⚙️ Ajustes", "group1": "1. Ventana", "refresh": "↻ Actualizar", "bind": "🛡️ Proteger", "protected": "✅ Protegido", "group2": "2. Visual", "btn_white": "⬜ Vidrio", "btn_color": "🎨 Color", "btn_image": "🖼️ Imagen", "opacity": "Opacidad:", "lang": "🌐 Idioma:", "feedback": "✉️ Feedback", "tips": "💡 Alt + Doble clic en barra de tareas<br><br>🔒 Se requiere contraseña al salir para evitar el cierre no autorizado (Por defecto: 123)", "fb_title": "Feedback", "fb_desc": "Desc:", "fb_send": "Enviar", "protecting": "Proteger: ", "select_target_prompt": "--- Seleccionar ---", "fb_email_provider": "Email:", "st_title": "Ajustes", "st_autostart": "Inicio automático", "st_pwd_group": "Cambiar contraseña", "st_pwd_default": "(Por defecto: 123)", "st_pwd_old": "Antigua:", "st_pwd_new": "Nueva:", "st_pwd_confirm": "Confirmar:", "st_pwd_save": "Guardar", "st_pwd_err_old": "Error", "st_pwd_err_match": "No coincide", "st_pwd_success": "Éxito"},
    "fr_FR": {"settings": "⚙️ Paramètres", "group1": "1. Fenêtre", "refresh": "↻ Actualiser", "bind": "🛡️ Protéger", "protected": "✅ Protégé", "group2": "2. Visuel", "btn_white": "⬜ Verre", "btn_color": "🎨 Couleur", "btn_image": "🖼️ Image", "opacity": "Opacité:", "lang": "🌐 Langue:", "feedback": "✉️ Feedback", "tips": "💡 Alt + Double clic barre des tâches<br><br>🔒 Un mot de passe est requis pour quitter (Défaut : 123)", "fb_title": "Feedback", "fb_desc": "Desc:", "fb_send": "Envoyer", "protecting": "Protégé: ", "select_target_prompt": "--- Sélectionner ---", "fb_email_provider": "Email:", "st_title": "Paramètres", "st_autostart": "Démarrage automatique", "st_pwd_group": "Mot de passe", "st_pwd_default": "(Défaut : 123)", "st_pwd_old": "Ancien:", "st_pwd_new": "Nouveau:", "st_pwd_confirm": "Confirmer:", "st_pwd_save": "Sauvegarder", "st_pwd_err_old": "Erreur", "st_pwd_err_match": "Ne correspond pas", "st_pwd_success": "Succès"},
    "de_DE": {"settings": "⚙️ Einstellungen", "group1": "1. Fenster", "refresh": "↻ Aktualisieren", "bind": "🛡️ Schützen", "protected": "✅ Geschützt", "group2": "2. Visuell", "btn_white": "⬜ Glas", "btn_color": "🎨 Farbe", "btn_image": "🖼️ Bild", "opacity": "Deckkraft:", "lang": "🌐 Sprache:", "feedback": "✉️ Feedback", "tips": "💡 Alt + Doppelklick Taskleiste<br><br>🔒 Ein Passwort ist zum Beenden erforderlich (Standard: 123)", "fb_title": "Feedback", "fb_desc": "Desc:", "fb_send": "Senden", "protecting": "Schutz: ", "select_target_prompt": "--- Wählen ---", "fb_email_provider": "Email:", "st_title": "Einstellungen", "st_autostart": "Autostart", "st_pwd_group": "Passwort ändern", "st_pwd_default": "(Standard: 123)", "st_pwd_old": "Alt:", "st_pwd_new": "Neu:", "st_pwd_confirm": "Bestätigen:", "st_pwd_save": "Speichern", "st_pwd_err_old": "Fehler", "st_pwd_err_match": "Stimmt nicht überein", "st_pwd_success": "Erfolg"},
    "ru_RU": {"settings": "⚙️ Настройки", "group1": "1. Окно", "refresh": "↻ Обновить", "bind": "🛡️ Защитить", "protected": "✅ Защищено", "group2": "2. Визуал", "btn_white": "⬜ Стекло", "btn_color": "🎨 Цвет", "btn_image": "🖼️ Изображение", "opacity": "Плотность:", "lang": "🌐 Язык:", "feedback": "✉️ Отзыв", "tips": "💡 Alt + Двойной клик по панели задач<br><br>🔒 Для выхода требуется пароль (По умолчанию: 123)", "fb_title": "Отзыв", "fb_desc": "Опис:", "fb_send": "Отправить", "protecting": "Защита: ", "select_target_prompt": "--- Выбрать ---", "fb_email_provider": "Email:", "st_title": "Настройки", "st_autostart": "Автозагрузка", "st_pwd_group": "Пароль", "st_pwd_default": "(По умолчанию: 123)", "st_pwd_old": "Старый:", "st_pwd_new": "Новый:", "st_pwd_confirm": "Подтвердить:", "st_pwd_save": "Сохранить", "st_pwd_err_old": "Ошибка", "st_pwd_err_match": "Не совпадает", "st_pwd_success": "Успешно"}
}

LANG_OPTIONS = [
    ("zh_CN", "中文 (简体)"), ("zh_TW", "繁體中文"), ("en_US", "English"),
    ("ja_JP", "日本語"), ("ko_KR", "한국어"), ("es_ES", "Español"),
    ("fr_FR", "Français"), ("de_DE", "Deutsch"), ("ru_RU", "Русский")
]

CURRENT_LANG = "zh_CN"

MODERN_STYLE = """
QWidget { background-color: #1e1e2e; color: #cdd6f4; font-family: 'Microsoft YaHei', 'Segoe UI', sans-serif; font-size: 13px; }
QGroupBox { border: 1px solid #45475a; border-radius: 8px; margin-top: 22px; padding-top: 15px; background-color: #181825; }
QGroupBox::title { subcontrol-origin: margin; subcontrol-position: top left; padding: 0 10px; color: #a6adc8; font-weight: bold; top: 0px; left: 10px; }
QPushButton { background-color: #313244; border: 1px solid #45475a; border-radius: 6px; padding: 8px 12px; color: #cdd6f4; }
QPushButton:hover { background-color: #45475a; }
QPushButton:pressed { background-color: #585b70; }
QPushButton#primary_btn { background-color: #89b4fa; color: #11111b; font-weight: bold; font-size: 14px; padding: 10px; }
QPushButton#primary_btn:hover { background-color: #b4befe; }
QComboBox { background-color: #313244; border: 1px solid #45475a; border-radius: 6px; padding: 6px 10px; min-height: 20px; }
QComboBox::drop-down { border: none; }
QSlider::groove:horizontal { border: 1px solid #45475a; height: 6px; background: #313244; margin: 2px 0; border-radius: 3px; }
QSlider::handle:horizontal { background: #89b4fa; border: 2px solid #1e1e2e; width: 16px; height: 16px; margin: -6px 0; border-radius: 8px; }
QSlider::handle:horizontal:hover { background: #b4befe; }
QLabel#tip_text { color: #a6adc8; line-height: 1.5; }
QTextEdit, QLineEdit { background-color: #313244; border: 1px solid #45475a; border-radius: 6px; padding: 8px; }
QCheckBox { spacing: 8px; }
QCheckBox::indicator { width: 18px; height: 18px; border-radius: 4px; border: 1px solid #45475a; background-color: #313244; }
QCheckBox::indicator:checked { 
    background-color: #89b4fa; 
    border: 1px solid #89b4fa; 
    image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2311111b' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'><polyline points='20 6 9 17 4 12'/></svg>");
}
"""

# ============================
# 设置面板 对话框
# ============================
class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings_cfg = QSettings("ShadowGuard", "Config")
        self.setStyleSheet(MODERN_STYLE)
        self.resize(420, 520)
        self.init_ui()

    def init_ui(self):
        t = I18N[CURRENT_LANG]
        self.setWindowTitle(t["st_title"])
        layout = QVBoxLayout(self)

        # 自启动设置
        self.cb_autostart = QCheckBox(t["st_autostart"])
        is_auto = self.settings_cfg.value("auto_start", False, type=bool)
        self.cb_autostart.setChecked(is_auto)
        self.cb_autostart.toggled.connect(self.on_autostart_changed)
        layout.addWidget(self.cb_autostart)

        # 密码修改区域
        pwd_group = QGroupBox(t["st_pwd_group"])
        pwd_layout = QFormLayout()
        
        # 添加默认密码提示
        lbl_pwd_hint = QLabel(t.get("st_pwd_default", "(初始默认密码: 123)"))
        lbl_pwd_hint.setStyleSheet("color: #a6adc8; font-size: 12px; margin-bottom: 5px;")
        pwd_layout.addRow(lbl_pwd_hint)
        
        self.edit_old = QLineEdit()
        self.edit_old.setEchoMode(QLineEdit.Password)
        self.edit_new = QLineEdit()
        self.edit_new.setEchoMode(QLineEdit.Password)
        self.edit_confirm = QLineEdit()
        self.edit_confirm.setEchoMode(QLineEdit.Password)

        pwd_layout.addRow(t["st_pwd_old"], self.edit_old)
        pwd_layout.addRow(t["st_pwd_new"], self.edit_new)
        pwd_layout.addRow(t["st_pwd_confirm"], self.edit_confirm)

        self.btn_save_pwd = QPushButton(t["st_pwd_save"])
        self.btn_save_pwd.setObjectName("primary_btn")
        self.btn_save_pwd.clicked.connect(self.save_password)
        pwd_layout.addRow(self.btn_save_pwd)
        
        pwd_group.setLayout(pwd_layout)
        layout.addWidget(pwd_group)

        # 提示区域
        tips_group = QGroupBox("说明与帮助 (Help)")
        tips_layout = QVBoxLayout()
        self.lbl_tips = QLabel(t["tips"])
        self.lbl_tips.setObjectName("tip_text")
        self.lbl_tips.setWordWrap(True)
        tips_layout.addWidget(self.lbl_tips)
        tips_group.setLayout(tips_layout)
        layout.addWidget(tips_group)

        layout.addStretch()

    def on_autostart_changed(self, checked):
        self.settings_cfg.setValue("auto_start", checked)
        set_autostart_registry(checked)

    def save_password(self):
        t = I18N[CURRENT_LANG]
        current_pwd = self.settings_cfg.value("password", "123", type=str)
        
        if self.edit_old.text() != current_pwd:
            QMessageBox.warning(self, "Warning", t["st_pwd_err_old"])
            return
            
        if self.edit_new.text() != self.edit_confirm.text():
            QMessageBox.warning(self, "Warning", t["st_pwd_err_match"])
            return
            
        self.settings_cfg.setValue("password", self.edit_new.text())
        QMessageBox.information(self, "Success", t["st_pwd_success"])
        self.edit_old.clear()
        self.edit_new.clear()
        self.edit_confirm.clear()

def apply_frosted_glass(hwnd):
    try:
        DWMWA_SYSTEMBACKDROP_TYPE = 38
        DWMSBT_TRANSIENTWINDOW = 3
        value = ctypes.c_int(DWMSBT_TRANSIENTWINDOW)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(int(hwnd), DWMWA_SYSTEMBACKDROP_TYPE, ctypes.byref(value), ctypes.sizeof(value))
    except Exception:
        pass
    try:
        class ACCENT_POLICY(ctypes.Structure):
            _fields_ = [("AccentState", ctypes.c_int), ("AccentFlags", ctypes.c_int), ("GradientColor", ctypes.c_int), ("AnimationId", ctypes.c_int)]
        class WINDOWCOMPOSITIONATTRIBDATA(ctypes.Structure):
            _fields_ = [("Attribute", ctypes.c_int), ("Data", ctypes.POINTER(ACCENT_POLICY)), ("SizeOfData", ctypes.c_size_t)]
        accent = ACCENT_POLICY()
        accent.AccentState = 3
        data = WINDOWCOMPOSITIONATTRIBDATA()
        data.Attribute = 19
        data.Data = ctypes.pointer(accent)
        data.SizeOfData = ctypes.sizeof(accent)
        ctypes.windll.user32.SetWindowCompositionAttribute(int(hwnd), ctypes.pointer(data))
    except Exception:
        pass

class FeedbackDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(I18N[CURRENT_LANG]["fb_title"])
        self.resize(450, 350)
        self.setStyleSheet(MODERN_STYLE)
        
        layout = QVBoxLayout()
        self.lbl_desc = QLabel(I18N[CURRENT_LANG]["fb_desc"])
        layout.addWidget(self.lbl_desc)
        
        provider_layout = QHBoxLayout()
        self.lbl_provider = QLabel(I18N[CURRENT_LANG]["fb_email_provider"])
        self.combo_provider = QComboBox()
        self.combo_provider.addItems(["系统默认客户端 / Foxmail 等", "Gmail (网页版)", "Outlook (网页版)", "Yahoo (网页版)"])
        provider_layout.addWidget(self.lbl_provider)
        provider_layout.addWidget(self.combo_provider)
        provider_layout.addStretch()
        layout.addLayout(provider_layout)
        
        self.text_edit = QTextEdit()
        layout.addWidget(self.text_edit)
        
        self.btn_send = QPushButton(I18N[CURRENT_LANG]["fb_send"])
        self.btn_send.setObjectName("primary_btn")
        self.btn_send.clicked.connect(self.send_email)
        layout.addWidget(self.btn_send)
        self.setLayout(layout)

    def send_email(self):
        target = "Dooublemai@gmail.com"
        subject = urllib.parse.quote("ShadowGuard Pro - Feedback")
        body = urllib.parse.quote(self.text_edit.toPlainText())
        idx = self.combo_provider.currentIndex()
        if idx == 1:
            url = f"https://mail.google.com/mail/?view=cm&fs=1&to={target}&su={subject}&body={body}"
        elif idx == 2:
            url = f"https://outlook.live.com/mail/0/deeplink/compose?to={target}&subject={subject}&body={body}"
        elif idx == 3:
            url = f"https://compose.mail.yahoo.com/?to={target}&subj={subject}&body={body}"
        else:
            url = f"mailto:{target}?subject={subject}&body={body}"
        webbrowser.open(url)
        self.accept()

class WindowTrackerThread(QThread):
    geometry_changed = Signal(int, int, int, int)
    state_changed = Signal(bool)
    
    def __init__(self, target_hwnd):
        super().__init__()
        self.target_hwnd = target_hwnd
        self.running = True
        self.last_rect = None
        self.last_state = None
        
    def run(self):
        while self.running:
            if self.target_hwnd and win32gui.IsWindow(self.target_hwnd):
                placement = win32gui.GetWindowPlacement(self.target_hwnd)
                is_minimized = placement[1] == win32con.SW_SHOWMINIMIZED
                is_visible = win32gui.IsWindowVisible(self.target_hwnd)
                current_state = is_visible and not is_minimized
                
                if current_state != self.last_state:
                    self.state_changed.emit(current_state)
                    self.last_state = current_state
                    
                if current_state:
                    rect = win32gui.GetWindowRect(self.target_hwnd)
                    x, y, right, bottom = rect
                    if (x, y, right-x, bottom-y) != self.last_rect:
                        self.geometry_changed.emit(x, y, right-x, bottom-y)
                        self.last_rect = (x, y, right-x, bottom-y)
            else:
                if self.last_state is not False:
                    self.state_changed.emit(False)
                    self.last_state = False
            time.sleep(0.016)
            
    def stop(self):
        self.running = False

class GlobalHookThread(QThread):
    unlock_triggered = Signal()
    
    def __init__(self):
        super().__init__()
        self.alt_pressed = False
        self.last_click = 0
        self.running = True
        self.hotzone_y = win32api.GetSystemMetrics(1) - 50
        
    def on_press(self, key):
        if key in (keyboard.Key.alt_l, keyboard.Key.alt_r):
            self.alt_pressed = True
            
    def on_release(self, key):
        if key in (keyboard.Key.alt_l, keyboard.Key.alt_r):
            self.alt_pressed = False
            
    def on_click(self, x, y, button, pressed):
        if not self.running: return False
        if pressed and button == mouse.Button.left and y >= self.hotzone_y:
            t = time.time()
            if t - self.last_click < 0.4 and self.alt_pressed:
                self.unlock_triggered.emit()
                self.last_click = 0 
            else:
                self.last_click = t
                
    def run(self):
        self.kl = keyboard.Listener(on_press=self.on_press, on_release=self.on_release)
        self.ml = mouse.Listener(on_click=self.on_click)
        self.kl.start()
        self.ml.start()
        while self.running:
            time.sleep(0.1)
            
    def stop(self):
        self.running = False
        self.kl.stop()
        self.ml.stop()

class PrivacyMask(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground) 
        self.is_unlocked = False     
        self.target_visible = False  
        self.style_mode = 'blur' 
        self.mask_density = 0.85 
        self.bg_color = QColor(255, 255, 255) 
        self.bg_image = None
        self.opacity_anim = QPropertyAnimation(self, b"windowOpacity")
        self.opacity_anim.setDuration(350)
        self.opacity_anim.setEasingCurve(QEasingCurve.InOutQuad)
        self.setWindowOpacity(0.0)
        apply_frosted_glass(int(self.winId()))
        self.hide()

    def set_density(self, value):
        self.mask_density = value / 100.0
        self.update() 
        
    def set_blur_style(self):
        self.style_mode = 'blur'
        self.bg_color = QColor(255, 255, 255)
        self.update()
        
    def set_color_style(self, color=None):
        self.style_mode = 'color'
        if color:
            self.bg_color = color
        self.update()
        
    def set_image_style(self, path):
        self.style_mode = 'image'
        self.bg_image = QPixmap(path)
        self.update()
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        rect = self.rect()
        path = QPainterPath()
        path.addRoundedRect(rect, 12, 12)
        painter.setClipPath(path)
        
        if self.style_mode == 'image' and self.bg_image and not self.bg_image.isNull():
            si = self.bg_image.scaled(rect.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.setOpacity(self.mask_density) 
            painter.drawPixmap(0, 0, si, (si.width() - rect.width()) // 2, (si.height() - rect.height()) // 2, rect.width(), rect.height())
        else:
            c = QColor(self.bg_color)
            c.setAlphaF(self.mask_density)
            painter.fillPath(path, QBrush(c))
            
    def update_geometry(self, x, y, w, h):
        self.setGeometry(x, y, w, h)
        
    def on_target_state_changed(self, is_visible):
        self.target_visible = is_visible
        if is_visible:
            self.is_unlocked = False
            self.show()
            self.fade_in()
        else:
            self.fade_out(hide_after=True)
            
    def on_unlock_triggered(self):
        if self.target_visible and not self.is_unlocked:
            self.is_unlocked = True
            self.fade_out(hide_after=False)
            
    def fade_in(self):
        if self.is_unlocked: return
        self.opacity_anim.stop()
        self.opacity_anim.setStartValue(self.windowOpacity())
        self.opacity_anim.setEndValue(1.0)
        self.opacity_anim.start()
        
    def fade_out(self, hide_after=False):
        self.opacity_anim.stop()
        self.opacity_anim.setStartValue(self.windowOpacity())
        self.opacity_anim.setEndValue(0.0)
        if hide_after:
            self.opacity_anim.finished.connect(self._hide)
        else:
            try:
                self.opacity_anim.finished.disconnect() 
            except:
                pass
        self.opacity_anim.start()
        
    def _hide(self):
        self.hide()
        try:
            self.opacity_anim.finished.disconnect(self._hide)
        except:
            pass

class SettingsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.settings_cfg = QSettings("ShadowGuard", "Config")
        self.setWindowTitle(f"ShadowGuard Pro {APP_VERSION}")
        self.resize(380, 520)
        self.setStyleSheet(MODERN_STYLE)
        self.setWindowIcon(QIcon(resource_path("icon.ico")))
        
        self.mask_window = PrivacyMask()
        self.tracker_thread = None
        self.hook_thread = GlobalHookThread()
        self.hook_thread.unlock_triggered.connect(self.mask_window.on_unlock_triggered)
        self.hook_thread.start()

        self.init_ui()
        self.setup_tray()  
        self.update_texts()

    def setup_tray(self):
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon(resource_path("icon.ico")))
        tray_menu = QMenu()
        tray_menu.setStyleSheet("QMenu { background-color: #313244; color: #cdd6f4; border: 1px solid #45475a; } QMenu::item { padding: 8px 25px; } QMenu::item:selected { background-color: #45475a; }")
        
        show_action = QAction("⚙️ 显示控制面板", self)
        show_action.triggered.connect(self.showNormal)
        tray_menu.addAction(show_action)
        tray_menu.addSeparator()
        
        quit_action = QAction("🔒 退出 ShadowGuard", self)
        quit_action.triggered.connect(self.check_password_and_exit)
        tray_menu.addAction(quit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
        self.tray_icon.activated.connect(self.on_tray_icon_activated)

    def on_tray_icon_activated(self, reason):
        if reason == QSystemTrayIcon.DoubleClick:
            self.showNormal()
            self.activateWindow()

    def check_password_and_exit(self):
        correct_pwd = self.settings_cfg.value("password", "123", type=str)
        password, ok = QInputDialog.getText(self, "安全验证", "请输入管理员密码以退出程序：", QLineEdit.Password)
        if ok:
            if password == correct_pwd:
                self.tray_icon.hide()
                if self.tracker_thread:
                    self.tracker_thread.stop()
                    self.tracker_thread.wait()
                self.hook_thread.stop()
                self.hook_thread.wait()
                QApplication.quit()
            else:
                QMessageBox.warning(self, "验证失败", "密码不正确，无法退出保护模式！")

    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)

        self.group_target = QGroupBox()
        layout_target = QVBoxLayout()
        self.window_combo = QComboBox()
        self.refresh_windows()
        layout_target.addWidget(self.window_combo)
        
        self.btn_refresh = QPushButton()
        self.btn_refresh.clicked.connect(self.refresh_windows)
        layout_target.addWidget(self.btn_refresh)
        
        self.btn_bind = QPushButton()
        self.btn_bind.setObjectName("primary_btn")
        self.btn_bind.clicked.connect(self.bind_target)
        layout_target.addWidget(self.btn_bind)
        self.group_target.setLayout(layout_target)
        main_layout.addWidget(self.group_target)

        self.group_visual = QGroupBox()
        layout_visual = QVBoxLayout()
        layout_visual.setSpacing(12)
        layout_style_btns = QHBoxLayout()
        
        self.btn_white = QPushButton()
        self.btn_white.clicked.connect(self.mask_window.set_blur_style)
        layout_style_btns.addWidget(self.btn_white)

        self.btn_color = QPushButton()
        self.btn_color.clicked.connect(self.choose_custom_color)
        layout_style_btns.addWidget(self.btn_color)
        layout_visual.addLayout(layout_style_btns)

        self.btn_image = QPushButton()
        self.btn_image.clicked.connect(self.select_image)
        layout_visual.addWidget(self.btn_image)

        layout_slider = QHBoxLayout()
        self.lbl_opacity = QLabel()
        layout_slider.addWidget(self.lbl_opacity)
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(10, 100)
        self.slider.setValue(85) 
        self.slider.valueChanged.connect(self.on_slider_changed)
        layout_slider.addWidget(self.slider)
        self.lbl_opacity_val = QLabel("85%")
        self.lbl_opacity_val.setFixedWidth(35)
        layout_slider.addWidget(self.lbl_opacity_val)
        
        layout_visual.addLayout(layout_slider)
        self.group_visual.setLayout(layout_visual)
        main_layout.addWidget(self.group_visual)

        main_layout.addStretch()
        
        bottom_tools_layout = QHBoxLayout()
        
        self.lbl_lang = QLabel()
        bottom_tools_layout.addWidget(self.lbl_lang)
        
        self.lang_combo = QComboBox()
        self.lang_combo.addItems([name for code, name in LANG_OPTIONS])
        current_idx = next((i for i, (code, name) in enumerate(LANG_OPTIONS) if code == CURRENT_LANG), 0)
        self.lang_combo.setCurrentIndex(current_idx)
        self.lang_combo.currentIndexChanged.connect(self.change_language)
        bottom_tools_layout.addWidget(self.lang_combo)
        
        bottom_tools_layout.addStretch()
        
        self.btn_settings = QPushButton()
        self.btn_settings.clicked.connect(self.open_settings)
        bottom_tools_layout.addWidget(self.btn_settings)

        self.btn_feedback = QPushButton()
        self.btn_feedback.clicked.connect(self.open_feedback)
        bottom_tools_layout.addWidget(self.btn_feedback)
        
        main_layout.addLayout(bottom_tools_layout)
        self.setLayout(main_layout)

    def update_texts(self):
        t = I18N[CURRENT_LANG]
        self.group_target.setTitle(t["group1"])
        self.btn_refresh.setText(t["refresh"])
        
        if self.window_combo.count() > 0:
            prompt = t.get("select_target_prompt", "--- 点击这里选择目标窗口 ---")
            self.window_combo.setItemText(0, prompt)
        
        if self.tracker_thread and self.tracker_thread.running:
            title = self.window_combo.currentText()
            self.setWindowTitle(t["protecting"] + title[:12] + "...")
            self.btn_bind.setText(t["protected"])
        else:
            self.btn_bind.setText(t["bind"])
            self.setWindowTitle(f"ShadowGuard Pro {APP_VERSION}")

        self.group_visual.setTitle(t["group2"])
        self.btn_white.setText(t["btn_white"])
        self.btn_color.setText(t["btn_color"])
        self.btn_image.setText(t["btn_image"])
        self.lbl_opacity.setText(t["opacity"])
        self.lbl_lang.setText(t["lang"])
        
        self.btn_settings.setText(t["settings"])
        self.btn_feedback.setText(t["feedback"])

    def change_language(self, index):
        global CURRENT_LANG
        CURRENT_LANG = LANG_OPTIONS[index][0]
        self.update_texts()

    def open_feedback(self):
        FeedbackDialog(self).exec()
    
    def open_settings(self): 
        SettingsDialog(self).exec()

    def on_slider_changed(self, value):
        self.lbl_opacity_val.setText(f"{value}%")
        self.mask_window.set_density(value)

    def choose_custom_color(self):
        color = QColorDialog.getColor(self.mask_window.bg_color, self, "选择遮罩颜色")
        if color.isValid():
            self.mask_window.set_color_style(color)

    def refresh_windows(self):
        self.window_combo.clear()
        self.hwnds = {}
        self.window_combo.addItem(I18N[CURRENT_LANG].get("select_target_prompt", "--- 点击这里选择目标窗口 ---"))
        
        def enum_windows_proc(hwnd, lParam):
            if win32gui.IsWindowVisible(hwnd) and win32gui.GetWindowText(hwnd):
                title = win32gui.GetWindowText(hwnd)
                if title not in ["Program Manager", "Settings"] and "ShadowGuard" not in title:
                    self.hwnds[title] = hwnd
            return True
            
        win32gui.EnumWindows(enum_windows_proc, None)
        self.window_combo.addItems(self.hwnds.keys())

    def bind_target(self):
        if self.window_combo.currentIndex() == 0: return
        title = self.window_combo.currentText()
        hwnd = self.hwnds.get(title)
        if not hwnd: return

        if self.tracker_thread:
            self.tracker_thread.stop()
            self.tracker_thread.wait()
            
        self.tracker_thread = WindowTrackerThread(hwnd)
        self.tracker_thread.geometry_changed.connect(self.mask_window.update_geometry)
        self.tracker_thread.state_changed.connect(self.mask_window.on_target_state_changed)
        self.tracker_thread.start()
        
        t = I18N[CURRENT_LANG]
        self.setWindowTitle(t["protecting"] + title[:12] + "...")
        self.btn_bind.setText(t["protected"])
        self.btn_bind.setStyleSheet("background-color: #a6e3a1; color: #11111b;")

    def select_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "选择遮罩图片", "", "Images (*.png *.jpg *.jpeg *.bmp)")
        if path:
            self.mask_window.set_image_style(path)

    def closeEvent(self, event):
        event.ignore()
        self.hide()
        self.tray_icon.showMessage("ShadowGuard Pro", "已隐藏至系统托盘，保护在后台继续运行。\n右键图标可退出。", QSystemTrayIcon.MessageIcon.Information, 3000)

if __name__ == "__main__":
    QApplication.setQuitOnLastWindowClosed(False)
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication(sys.argv)
    
    main_win = SettingsWindow()
    if "--silent" not in sys.argv:
        main_win.show()
    
    sys.exit(app.exec())