# LED 点灯_软延迟

本单元我们将学习如何通过 GPIO 控制板载 LED 闪烁，并使用 `time.sleep()` 实现简单的延时控制。

---

##  学习目标

| 目标 | 说明 |
| :--- | :--- |
| **理解 GPIO** | 掌握通用输入输出口的概念 |
| **控制 LED** | 学会使用 `machine.Pin` 控制高低电平 |
| **软延迟** | 学会使用 `time.sleep()` 实现延时 |
| **循环结构** | 掌握 `while True` 无限循环 |

---

## 🔌 电路原理

板载 LED 连接在 **GPIO2** 引脚上，电路如下图所示：

![GPIO2 LED 电路图](其他资源/GPIO2.png)

### 工作原理

```mermaid
flowchart TD
    A[GPIO2 输出 HIGH] --> B[电流流经 1KΩ 电阻]
    B --> C[LED 正向导通]
    C --> D[GND 接地]
    B -.-> E[电流约 3.3mA]
    C -.-> F[LED 点亮]
```

### 电平状态对照

| GPIO2 输出 | LED 状态 | 说明 |
| :--- | :--- | :--- |
| HIGH (3.3V) | ✅ 亮 | 电流从 GPIO2 → 电阻 → LED → GND |
| LOW (0V) | ❌ 灭 | 无电压差，LED 不导通 |

---

## 💻 代码示例

在 Thonny 中创建 `blink.py` 并保存：

```python
# blink.py
from machine import Pin
import time

# 配置 GPIO2 为输出模式
led = Pin(2, Pin.OUT)

print("=== 点灯测试开始 ===")

# 无限循环
while True:
    # 点亮 LED
    led.value(1)
    print("LED 亮")
    
    # 延时 0.5 秒
    time.sleep(0.5)
    
    # 熄灭 LED
    led.value(0)
    print("LED 灭")
    
    # 延时 0.5 秒
    time.sleep(0.5)
```

---

## 📖 代码解析

### 1. 导入模块

```python
from machine import Pin
import time
```

| 模块 | 用途 |
| :--- | :--- |
| `machine.Pin` | 控制 GPIO 引脚 |
| `time` | 提供延时函数 |

### 2. 配置引脚

```python
led = Pin(2, Pin.OUT)
```

| 参数 | 说明 |
| :--- | :--- |
| `2` | GPIO 引脚编号 |
| `Pin.OUT` | 设置为输出模式 |

### 3. 控制电平

```python
led.value(1)  # 输出高电平 (3.3V) → LED 亮
led.value(0)  # 输出低电平 (0V)   → LED 灭
```

### 4. 延时函数

```python
time.sleep(0.5)  # 程序暂停 0.5 秒
```

---

## 🧪 动手实验

### 实验 1：改变闪烁速度

修改 `time.sleep()` 的参数，观察闪烁频率变化：

```python
# 快速闪烁
time.sleep(0.1)

# 慢速闪烁
time.sleep(1.0)
```

### 实验 2：改变亮灭比例

尝试让 LED 亮的时间长，灭的时间短：

```python
led.value(1)
time.sleep(0.8)  # 亮 0.8 秒

led.value(0)
time.sleep(0.2)  # 灭 0.2 秒
```

### 实验 3：有限次数闪烁

使用 `for` 循环控制闪烁次数：

```python
for i in range(5):
    led.value(1)
    time.sleep(0.5)
    led.value(0)
    time.sleep(0.5)
    print(f"闪烁 {i+1}/5")

print("测试完成")
```

---

## ⚠️ 软延迟的缺点

使用 `time.sleep()` 的缺点是 **阻塞式延时**：

```mermaid
flowchart LR
    A[执行代码] --> B[开始 time.sleep]
    B --> C[CPU 挂起等待]
    C --> D[延时结束]
    D --> E[继续执行]
    
    style B fill:#f96,stroke:#333
    style C fill:#f96,stroke:#333
```

| 问题 | 说明 |
| :--- | :--- |
| **CPU 阻塞** | 延时期间 CPU 无法处理其他任务 |
| **无法响应** | 按键、传感器等输入会被忽略 |
| **多任务冲突** | 无法同时控制多个设备 |

**下一单元**我们将学习使用 **硬件定时器** 来解决这个问题！

---

## 📚 相关资源

### 硬件资料

- [ ESP32 DevKit 32E 原理图 (PDF)](../unit_02/其他资源/ESP32%20DevKit%2032E_原理图.pdf)
- [🔗 emakefun ESP32 官方文档](https://emakefun.github.io/emakefun-docsify/#/zh-cn/esp32/esp32_devkit_32e/esp32_devkit_32e)

### 代码文件

本单元代码已在文中完整展示，可直接复制使用。