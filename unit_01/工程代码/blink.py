# blink.py
from machine import Pin
import time

led = Pin(2, Pin.OUT)

print("=== 点灯测试开始 ===")

# 改成有限循环，只闪 5 次
for i in range(5):
    led.value(1)
    time.sleep(0.5)
    led.value(0)
    time.sleep(0.5)
    print(f"闪烁 {i+1}/5")

print("=== 测试完成 ===")
