# LED 点灯_PWM 呼吸灯

## 学习目标
* 理解 PWM（脉冲宽度调制）的基本原理。
* 掌握使用 `machine.PWM` 模块控制 LED 亮度。
* 学习"占空比"对 LED 亮度的影响。
* 实现 LED 呼吸灯效果（渐亮渐灭）。

## 痛点分析：从"闪烁"到"呼吸"

在之前的 **软延迟** 和 **定时器** 方案中，LED 的状态只有两种：**完全亮**（HIGH）和 **完全灭**（LOW）。
这种切换是"硬切"的，无法实现亮度的平滑过渡。

如果我们想要实现"呼吸灯"效果（像呼吸一样，灯光由暗变亮，再由亮变暗），我们需要控制 LED 的 **平均电压**，而不仅仅是开关。

### 对比：普通闪烁 vs 呼吸灯
```python
# 普通闪烁（只有 0 和 1）
led.value(1)  # 最亮
led.value(0)  # 最灭

# 呼吸灯（亮度在 0 到 1023 之间变化）
pwm.duty(0)    # 最灭
pwm.duty(512)  # 半亮
pwm.duty(1023) # 最亮
```

## 核心原理：PWM（脉冲宽度调制）

PWM 是一种通过控制 **高电平** 在一个周期内所占的时间比例，来模拟模拟信号输出的技术。

*   **频率 (Frequency)**：脉冲重复的速度。LED 控制通常在 1kHz 左右。
*   **占空比 (Duty Cycle)**：高电平时间占整个周期的百分比。
    *   占空比 0%：一直低电平（灯灭）。
    *   占空比 50%：一半时间高电平（半亮）。
    *   占空比 100%：一直高电平（最亮）。

### PWM 原理示意
我们可以用 Mermaid 流程图来展示占空比如何影响亮度感知。

```mermaid
flowchart TD
    A[LED 亮度] --> B{占空比控制}
    B -->|占空比 20%| C[暗]
    B -->|占空比 50%| D[中]
    B -->|占空比 100%| E[亮]
    
    style C fill:#ccc,stroke:#333
    style D fill:#999,stroke:#333
    style E fill:#333,stroke:#333,color:#fff
```

## 代码示例

使用 `machine.PWM` 实现呼吸灯。

```python
import time
from machine import Pin, PWM

# 1. 配置 LED 引脚
led = Pin(2, Pin.OUT)

# 2. 创建 PWM 对象
# 将 PWM 绑定到 LED 引脚
pwm = PWM(led)

# 3. 设置 PWM 频率
# 1000Hz (1kHz) 是 LED 调光的常用频率，人眼看不出闪烁
pwm.freq(1000)

# 4. 呼吸灯逻辑
while True:
    # 渐亮：占空比从 0 增加到 1023
    for duty in range(0, 1024):
        pwm.duty(duty)
        time.sleep_ms(2)  # 控制变化速度
        
    # 渐灭：占空比从 1023 减少到 0
    for duty in range(1023, -1, -1):
        pwm.duty(duty)
        time.sleep_ms(2)
```

## 代码解析

| 代码片段 | 解释 |
| :--- | :--- |
| `from machine import PWM` | 导入 PWM 模块 |
| `pwm = PWM(led)` | 初始化 PWM 对象，绑定到 GPIO2 |
| `pwm.freq(1000)` | 设置频率为 1000Hz。频率太低会闪烁，太高可能超出硬件限制 |
| `pwm.duty(duty)` | 设置占空比。ESP32 默认范围是 **0 - 1023** (10-bit) |
| `range(0, 1024)` | 生成 0 到 1023 的序列，实现平滑过渡 |
| `time.sleep_ms(2)` | 每次改变占空比后延时 2ms，控制呼吸节奏 |

## 核心概念：占空比 (Duty Cycle)

占空比是 PWM 的核心。
*   **定义**：在一个脉冲周期内，高电平持续时间与周期总时间的比值。
*   **公式**：$Duty = \frac{T_{on}}{T_{total}} \times 100\%$
*   **ESP32 实现**：MicroPython 将 0-100% 映射为整数 **0-1023**。
    *   `0` = 0% (灭)
    *   `512` ≈ 50% (半亮)
    *   `1023` = 100% (最亮)

## 动手实验

1.  **修改频率**：将 `pwm.freq(1000)` 改为 `pwm.freq(100)`，观察 LED 是否有闪烁感？
2.  **修改亮度范围**：将 `range(0, 1024)` 改为 `range(0, 512)`，观察 LED 是否只能达到半亮？
3.  **修改呼吸速度**：将 `time.sleep_ms(2)` 改为 `time.sleep_ms(10)`，观察呼吸变慢还是变快？

## 相关资源

*   [MicroPython PWM 官方文档](https://docs.micropython.org/en/latest/library/machine.PWM.html)
*   [PWM 原理详解 - 维基百科](https://zh.wikipedia.org/wiki/%E8%84%89%E5%AE%BD%E8%B0%83%E5%88%B6)

---

## 🎮 交互式 PWM 仿真器

想直观理解 PWM 占空比是如何控制 LED 亮度的吗？

👉 **[点击打开 PWM 仿真器](其他资源/pwm_demo.html)**

在仿真器中你可以：
*   🖱️ 拖动滑块手动控制亮度
*   ▶️ 点击 **Auto** 键自动演示呼吸灯效果
*   ⏹️ 点击 **Stop** 键停止并恢复手动控制
*    实时观察占空比变化曲线

> 💡 **提示**：仿真器可以帮助你理解占空比与亮度的关系，实际效果以 ESP32 硬件为准。
