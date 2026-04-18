# LED 点灯_定时器

## 学习目标
* 理解软延迟（`time.sleep`）的阻塞特性及其缺点。
* 掌握使用硬件定时器（`machine.Timer`）实现非阻塞 LED 闪烁。
* 深入理解回调函数（Callback）在异步编程中的作用。

## 痛点分析：软延迟的阻塞

在基础的 **软延迟** 方案中，我们使用 `time.sleep()` 来控制 LED 的闪烁频率。
虽然代码简单直观，但它有一个致命的缺点：**CPU 阻塞**。

### 软延迟代码回顾
```python
import time
from machine import Pin

led = Pin(2, Pin.OUT)

while True:
    led.value(1)      # LED 亮
    time.sleep(1)     # 🔴 CPU 挂起，无法执行其他任务
    led.value(0)      # LED 灭
    time.sleep(1)     # 🔴 CPU 继续挂起
```

### 阻塞流程图
当 CPU 执行到 `time.sleep` 时，它会完全停下来等待时间结束。在此期间，它无法读取传感器、响应网络请求或处理用户输入。

```mermaid
flowchart TD
    A[执行 LED 亮] --> B[time.sleep 1 ]
    B --> C[CPU 挂起等待...]
    C --> D[执行 LED 灭]
    D --> E[time.sleep 1 ]
    E --> C
    
    style B fill:#f96,stroke:#333
    style C fill:#f96,stroke:#333
    style E fill:#f96,stroke:#333
```

## 解决方案：硬件定时器

ESP32 内置了高精度的硬件定时器，它可以**独立于 CPU 主程序运行**。
我们可以配置一个定时器，让它每隔一定时间触发一次“中断”，从而自动执行特定的函数（如切换 LED 状态）。
这样，主程序（CPU）就可以解放出来，继续执行其他任务，实现真正的“多任务”效果。

### 定时器工作原理
定时器在后台独立倒计时，时间一到就“通知” CPU 执行预设的回调函数。

```mermaid
flowchart TD
    A[主程序 CPU] --> B[执行其他任务]
    B --> C[读取传感器]
    
    E[硬件定时器] -.-> |独立运行 | F[倒计时]
    F --> G[时间到!]
    G --> H[触发中断]
    H --> I[执行回调函数]
    I --> J[切换 LED 状态]
    
    style E fill:#bfb,stroke:#333
    style F fill:#bfb,stroke:#333
    style G fill:#bfb,stroke:#333
```

## 代码示例

使用 `machine.Timer` 实现非阻塞闪烁。

```python
from machine import Pin, Timer

# 1. 配置 LED 引脚
led = Pin(2, Pin.OUT)

# 2. 定义回调函数
# 注意：回调函数必须接受一个参数 timer
def blink(timer):
    led.value(not led.value())  # 切换 LED 状态 (亮变灭，灭变亮)

# 3. 初始化定时器
# Timer(0): 使用定时器 0
# period=500: 周期 500ms (0.5 秒)
# mode=Timer.PERIODIC: 周期性重复
# callback=blink: 时间到了执行 blink 函数
tim = Timer(0)
tim.init(period=500, mode=Timer.PERIODIC, callback=blink)

# 4. 主程序可以继续做其他事情
# 这里只是一个死循环，实际应用中可以处理传感器、网络等
while True:
    pass 
    # print("CPU is free to do other things!")
```

## 代码解析

| 代码片段 | 解释 |
| :--- | :--- |
| `from machine import Timer` | 导入定时器模块 |
| `def blink(timer):` | 定义回调函数。**必须**包含 `timer` 参数，这是 MicroPython 的要求 |
| `led.value(not led.value())` | 读取当前电平并取反，实现闪烁逻辑 |
| `Timer(0)` | 创建定时器对象，`0` 代表定时器编号（ESP32 有多个硬件定时器） |
| `period=500` | 设置时间间隔为 500 毫秒 |
| `mode=Timer.PERIODIC` | 设置为周期性模式。若改为 `Timer.ONE_SHOT` 则只执行一次 |
| `callback=blink` | 绑定回调函数，告诉定时器“时间到了去执行这个函数” |

## 核心概念：回调函数 (Callback)

在定时器编程中，**回调函数** 是一个核心概念。
*   **普通函数**：由你在代码中主动调用 (`blink()`)。
*   **回调函数**：由你“注册”给系统（这里是定时器），系统在特定事件发生时（这里是时间到）**主动调用**它。

就像你定了一个闹钟（定时器），闹钟响了之后会自动叫你起床（执行回调函数），而你在此期间可以去睡觉、看书或工作（主程序继续运行），互不干扰。

## 动手实验

1.  **修改频率**：将 `period=500` 改为 `period=100`，观察 LED 闪烁速度是否变快。
2.  **修改模式**：将 `mode=Timer.PERIODIC` 改为 `mode=Timer.ONE_SHOT`，观察 LED 是否只闪烁一次后停止。
3.  **多任务模拟**：在 `while True:` 循环中加入 `print("Running...")`，观察控制台输出是否与 LED 闪烁同步（应该是异步的，LED 闪烁不影响打印输出）。

## 相关资源

*   [MicroPython Timer 官方文档](https://docs.micropython.org/en/latest/library/machine.Timer.html)
*   [ESP32 技术参考手册 - 定时器章节](https://www.espressif.com/sites/default/files/documentation/esp32_technical_reference_manual_cn.pdf)
