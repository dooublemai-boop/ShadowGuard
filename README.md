<div align="center">

<img src="icon.ico" alt="ShadowGuard Pro Logo" width="120" height="120">

# ShadowGuard Pro

**桌面窗口隐私遮罩工具**

[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release](https://img.shields.io/badge/Version-V1.1-blue.svg)](https://github.com/dooublemai-boop/ShadowGuard/releases)

[English](#-english) · **简体中文** · [繁體中文](#-繁體中文)

---

</div>

## 📖 项目简介

ShadowGuard Pro 是一款专为 Windows 平台设计的**窗口级隐私保护工具**。它可以在任何应用程序窗口上叠加自定义的遮罩层，有效防止在办公室、咖啡厅等公共场合被他人窥视屏幕内容。

### ✨ 核心亮点

| 🎯 **精准定位** | 🎨 **多样遮罩** | 🔐 **安全防护** | 🌐 **多语言支持** |
|:---:|:---:|:---:|:---:|
| 自动追踪目标窗口<br>位置、大小、状态 | 磨砂玻璃 / 纯色 / 自定义图片<br>透明度可调 10%-100% | 退出需密码验证<br>防止恶意关闭 | 内置 9 种语言界面<br>一键切换 |

---

## 🖥️ 功能展示

<table>
  <tr>
    <td align="center"><b>主控制面板</b></td>
    <td align="center"><b>磨砂玻璃效果</b></td>
    <td align="center"><b>自定义颜色遮罩</b></td>
  </tr>
  <tr>
    <td><img src="check.svg" alt="控制面板" width="280"></td>
    <td><img src="https://via.placeholder.com/280x160/1e1e2e/89b4fa?text=Frosted+Glass" alt="磨砂玻璃" width="280"></td>
    <td><img src="https://via.placeholder.com/280x160/89b4fa/1e1e2e?text=Custom+Color" alt="自定义颜色" width="280"></td>
  </tr>
</table>

---

## 🚀 快速开始

### 📋 系统要求

- **操作系统**: Windows 10 / 11
- **Python**: 3.10 或更高版本
- **依赖**: PySide6, pynput, pywin32

### ⚙️ 安装步骤

#### 方式一：直接运行源码

```bash
# 1. 克隆仓库
git clone https://github.com/dooublemai-boop/ShadowGuard.git
cd ShadowGuard

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行程序
python main.py

# 静默启动（最小化到托盘）
python main.py --silent
```

#### 方式二：打包为 EXE

```bash
# 安装打包工具
pip install pyinstaller

# 打包（单文件，无控制台窗口）
pyinstaller -w -F --name "ShadowGuard" --icon="icon.ico" --add-data "icon.ico;." main.py

# 生成的 EXE 位于 dist/ShadowGuard.exe
```

---

## 📚 使用指南

### 🔧 基本操作

<table>
<tr>
<th width="20%">步骤</th>
<th width="80%">操作说明</th>
</tr>
<tr>
<td align="center"><b>1️⃣ 选择窗口</b></td>
<td>从下拉列表中选择需要保护的目标窗口，点击「绑定并开启保护」</td>
</tr>
<tr>
<td align="center"><b>2️⃣ 调整遮罩</b></td>
<td>选择遮罩样式：磨砂玻璃 / 自定义颜色 / 自定义图片，拖动滑块调整透明度</td>
</tr>
<tr>
<td align="center"><b>3️⃣ 临时解锁</b></td>
<td>按住 <kbd>Alt</kbd> 键，在任务栏区域快速双击鼠标左键，遮罩暂时消失</td>
</tr>
<tr>
<td align="center"><b>4️⃣ 自动重置</b></td>
<td>最小化目标窗口后再次打开，遮罩会自动恢复</td>
</tr>
<tr>
<td align="center"><b>5️⃣ 安全退出</b></td>
<td>右键托盘图标 → 退出，输入管理员密码（默认：<code>123</code>）</td>
</tr>
</table>

### ⚙️ 高级设置

在「软件设置」面板中可以：

- ✅ 启用开机自启动（静默隐藏到托盘）
- 🔒 修改退出密码
- 🌐 切换界面语言（9 种）

---

## 🗺️ 支持的语言

| 语言 | Language | 状态 |
|------|----------|------|
| 🇨🇳 简体中文 | zh_CN | ✅ 完整支持 |
| 🇹🇼 繁體中文 | zh_TW | ✅ 完整支持 |
| 🇺🇸 English | en_US | ✅ 完整支持 |
| 🇯🇵 日本語 | ja_JP | ✅ 完整支持 |
| 🇰🇷 한국어 | ko_KR | ✅ 完整支持 |
| 🇪🇸 Español | es_ES | ✅ 完整支持 |
| 🇫🇷 Français | fr_FR | ✅ 完整支持 |
| 🇩🇪 Deutsch | de_DE | ✅ 完整支持 |
| 🇷🇺 Русский | ru_RU | ✅ 完整支持 |

---

## 🏗️ 技术架构

### 技术栈

| 层级 | 技术 |
|------|------|
| **GUI 框架** | PySide6 (Qt for Python) |
| **窗口追踪** | pywin32 (`win32gui`, `win32con`) |
| **输入监听** | pynput (键盘 + 鼠标钩子) |
| **视觉特效** | ctypes → Windows DWM API |
| **打包工具** | PyInstaller |

### 项目结构

```
ShadowGuard/
├── main.py              # 主程序入口（单文件架构）
├── icon.ico             # 应用图标
├── check.svg            # UI 预览图
├── requirements.txt     # 依赖清单
├── .gitignore           # Git 忽略规则
└── README.md            # 项目文档
```

---

## 🛠️ 开发路线

- [x] 窗口精准绑定与追踪
- [x] 磨砂玻璃视觉效果
- [x] 自定义颜色/图片遮罩
- [x] Alt+双击任务栏解锁手势
- [x] 退出密码验证
- [x] 系统托盘集成
- [x] 开机自启动
- [x] 多语言支持（9 种）
- [ ] 图形化安装向导
- [ ] 多窗口同时保护
- [ ] 快捷键自定义

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

---

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

## 📮 联系方式

- 📧 Email: Dooublemai@gmail.com
- 💬 反馈入口：软件内「意见反馈」按钮

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star ⭐**

Made with ❤️ by ShadowGuard Team

</div>

---

## 🇺🇸 English

ShadowGuard Pro is a **window-level privacy protection tool** for Windows. It overlays a customizable mask on any application window, preventing visual hacking in public spaces.

### Quick Start

```bash
git clone https://github.com/dooublemai-boop/ShadowGuard.git
cd ShadowGuard
pip install -r requirements.txt
python main.py
```

### Key Features

- 🎯 **Precise Window Binding** — Auto-track target window position, size, and state
- 🎨 **Multiple Mask Styles** — Frosted glass, custom color, or custom image with adjustable opacity
- 🔐 **Exit Password Lock** — Prevent unauthorized termination
- 🌐 **9 Languages** — Switch UI language instantly
- 🔓 **Secret Unlock Gesture** — Hold `Alt` + double-click taskbar to temporarily reveal

---

## 🇹🇼 繁體中文

ShadowGuard Pro 是一款專為 Windows 平台設計的**視窗級隱私保護工具**。它可以在任何應用程式視窗上疊加自訂的遮罩層，有效防止在公共場合被他人窺視螢幕內容。

### 快速開始

```bash
git clone https://github.com/dooublemai-boop/ShadowGuard.git
cd ShadowGuard
pip install -r requirements.txt
python main.py
```
