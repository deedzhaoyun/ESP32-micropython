# MicroPython 和 Thonny IDE

## 单元概述

本单元将带你了解 MicroPython 开发的最佳伙伴——**Thonny IDE**。作为专为 Python 学习设计的集成开发环境，Thonny 对初学者非常友好，并且内置了固件烧录工具，让你无需复杂的命令行即可完成开发板配置。

## 学习目标

- ✅ 了解 Thonny IDE 的特点和优势
- ✅ 掌握 Thonny 的安装与配置
- ✅ **学会为 ESP32 烧录 MicroPython 固件**
- ✅ 学会连接 ESP32 开发板
- ✅ 熟悉基本的代码上传流程

---

## 什么是 Thonny？

**Thonny** 是一款专为 Python 初学者设计的轻量级 IDE（集成开发环境），由爱沙尼亚塔尔图大学开发。

### 主要特点

| 特点 | 说明 |
| :--- | :--- |
| 🎨 简洁界面 | 无复杂配置，开箱即用 |
| 🔌 内置 MicroPython 支持 | 原生支持 ESP32/ESP8266 |
| 📝 实时调试 | 可逐行执行，查看变量值 |
|  文件管理 | 直接管理开发板上的文件 |
| 💾 **一键烧录固件** | 无需使用命令行工具即可刷入系统 |
|  完全免费 | 开源软件，跨平台 |

---

## 安装 Thonny

### 下载

访问官网下载最新版本：[https://thonny.org](https://thonny.org)

### 安装步骤

1. **Windows 用户**：下载 `.exe` 安装包，双击运行
2. **macOS 用户**：下载 `.dmg` 文件，拖拽到应用程序文件夹
3. **Linux 用户**：使用包管理器或下载 `.deb`/`.rpm` 包

```bash
# Linux Ubuntu/Debian 安装命令
sudo apt install thonny
```

---

## 烧录 MicroPython 固件

ESP32 开发板出厂时通常不带 MicroPython 系统，或者版本较旧。我们需要先给它“刷入”最新的 MicroPython 固件，才能运行 Python 代码。

> ⚠️ **注意**：此操作会**清除**开发板上的所有现有数据和程序。如果是新板子或想恢复出厂设置，请执行此步骤。

### 第一步：打开烧录界面

1. 打开 Thonny。
2. 点击菜单栏 **工具 (Tools)** → **选项 (Options)**。
3. 选择 **解释器 (Interpreter)** 标签页。
4. 在解释器下拉菜单中选择 **MicroPython (ESP32)**。
5. 点击右侧的 **安装或更新固件 (Install or update firmware)** 链接。

### 第二步：配置烧录参数

在弹出的烧录窗口中，请按照以下说明进行设置：

![Thonny 固件烧录界面](其他资源/固件烧录界面.png)

1. **Target port (目标端口)**：选择你的 ESP32 对应的 COM 端口（如 COM3）。
   > 💡 如果看不到端口，请检查 USB 线是否插好，或安装 CH340/CP2102 驱动。
2. **MicroPython family**：选择 `ESP32`。
3. **variant (变体)**：选择 `Espressif • ESP32 / WROOM`（这是最常见的 ESP32 型号）。
4. **Erase all flash before installing**：**建议勾选**。这会清空旧数据，避免兼容性问题。
5. 点击 **安装 (Install)** 按钮。

等待进度条完成，提示安装成功后，点击关闭。

### 备用方案：手动下载固件

如果 Thonny 自动下载失败，你可以手动下载固件文件：
1. 访问 MicroPython 官方下载页：[https://micropython.org/download/ESP32_GENERIC/](https://micropython.org/download/ESP32_GENERIC/)
2. 下载最新的 `.bin` 文件（例如 `esp32-20260406-v1.28.0.bin`）。
3. 在烧录界面点击 **Browse (浏览)** 选择你下载的文件，然后点击安装。

---

## 配置 Thonny 连接 ESP32

固件烧录完成后，我们需要配置 Thonny 以便日常开发。

### 第一步：切换到简体中文界面（可选）

> 💡 **建议**：首次使用建议先将界面语言切换为中文，操作更直观。

1. 打开 Thonny
2. 点击菜单栏 **Tools** → **Options**
3. 在 **General** 标签页，找到 **Language**
4. 选择 **简体中文**
5. 点击 **OK**，重启 Thonny

![Thonny 界面语言设置](其他资源/language_settings.png)

> ⚠️ **注意**：修改语言后需要重启 Thonny 才能生效！

---

### 第二步：选择解释器

1. 打开 Thonny
2. 点击菜单栏 **工具 (Tools)** → **选项 (Options)**
3. 选择 **解释器 (Interpreter)** 标签页

### 第三步：配置 MicroPython

| 设置项 | 选择值 |
| :--- | :--- |
| 解释器 | `MicroPython (ESP32)` |
| 端口 | 选择 ESP32 对应的 COM 端口 |

![Thonny 解释器配置](其他资源/interpreter_settings.png)

> ⚠️ **重要**：请根据你的实际 COM 端口号选择，图中显示的是 COM3，你的可能是 COM4、COM5 等。

---

## 界面介绍

### Thonny 主界面

![Thonny 主界面](其他资源/thonny_main_interface.png)

> 💡 **提示**：上图展示了运行 blink.py 后的完整界面，包括代码编辑区和 Shell 输出结果。

### 主要功能区

| 区域 | 功能 |
| :--- | :--- |
| 🛠️ 工具栏 | 新建、打开、保存、运行、调试 |
| 📝 代码编辑区 | 编写 Python 代码 |
| 🔹 Shell 窗口 | 查看运行结果和交互命令 |
| 📂 文件浏览器 | 管理开发板和电脑上的文件 |

---

## 快速测试

连接 ESP32 后，在 Shell 窗口输入以下命令测试：

```python
>>> import machine
>>> machine.freq()
160000000
>>> 
```

如果显示 CPU 频率（如 160000000），说明连接成功！

---

## 常见问题

### Q1: 无法识别 COM 端口？

**解决方案：**
1. 检查 USB 线是否为数据线（有些线只能充电）
2. 安装 USB 转串口驱动
3. 尝试更换 USB 端口

### Q2: 烧录固件时失败？

**解决方案：**
1. 确保开发板已进入下载模式（部分板子需要按住 BOOT 键再按 RESET 键）。
2. 尝试降低波特率（在烧录界面的高级选项中）。
3. 检查是否被其他软件（如串口助手）占用了端口。

### Q3: 代码无法运行？

**解决方案：**
1. 确保代码语法正确
2. 检查是否选择了正确的解释器
3. 尝试重启 Thonny

---

## 单元小结

本单元我们学习了：

- ✅ Thonny IDE 的特点和优势
- ✅ Thonny 的下载与安装方法
- ✅ **为 ESP32 烧录 MicroPython 固件的方法**
- ✅ 配置 Thonny 连接 ESP32
- ✅ 界面功能区的认识
- ✅ 基本测试方法

---

## 附录：工程代码

本单元相关代码文件：

| 文件 | 说明 |
| :--- | :--- |
| [blink.py](工程代码/blink.py) | LED 闪烁示例 |