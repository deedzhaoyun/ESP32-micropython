import time
from machine import Pin, PWM

# 初始化 LED 引脚 (GPIO2)
led = Pin(2, Pin.OUT)

# 创建 PWM 对象并绑定到 LED 引脚
pwm = PWM(led)

# 设置 PWM 频率为 1000Hz (1kHz)
pwm.freq(1000)

# 呼吸灯主循环
while True:
    # 渐亮阶段：占空比从 0 增加到 1023
    for duty in range(0, 1024):
        pwm.duty(duty)
        time.sleep_ms(2)  # 控制亮度变化速度
        
    # 渐灭阶段：占空比从 1023 减少到 0
    for duty in range(1023, -1, -1):
        pwm.duty(duty)
        time.sleep_ms(2)
