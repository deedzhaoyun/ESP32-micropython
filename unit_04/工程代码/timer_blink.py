from machine import Pin, Timer
import time

# 1. 配置 GPIO2 为输出模式
led = Pin(2, Pin.OUT)

# 2. 定义回调函数 (Callback Function)
# 这个函数会在定时器时间到时被自动调用
def blink(timer):
    # 读取当前 LED 状态并取反 (1->0, 0->1)
    current_state = led.value()
    led.value(not current_state)
    # 可选：打印状态，但在快速闪烁时打印太多会影响性能
    # print(f"LED 状态切换：{led.value()}")

# 3. 初始化定时器
# Timer(0) 使用定时器 0
timer = Timer(0)

# 4. 配置定时器参数
# period=500: 周期 500ms (0.5 秒)
# mode=Timer.PERIODIC: 周期性重复执行
# callback=blink: 时间到时调用 blink 函数
timer.init(period=500, mode=Timer.PERIODIC, callback=blink)

print("定时器已启动！LED 开始闪烁。")
print("CPU 现在是空闲的，可以执行其他任务。")

# 5. 主循环 (模拟 CPU 在做其他事情)
# 即使这里有 sleep，也不会影响 LED 的闪烁节奏
counter = 0
while True:
    counter += 1
    print(f"主循环运行中... 计数：{counter}")
    time.sleep(1) 
