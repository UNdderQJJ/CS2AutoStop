import threading
from pynput.keyboard import Controller
from pynput import keyboard
import time
from config import Config
from utils import key_to_str


class AutoStop:
    def __init__(self):
        self.config = Config()
        print("inited config")

        self.thread_events: dict = {}
        print("inited thread_events")

        self.press_timer: dict = {}
        print("inited press_timer")

        self.space_flag: dict = False
        print("inited space_flag")

        self.forward_flag: dict = False
        print("inited forward_flag")

        self.keyboard_controller = Controller()
        print("inited keyboard controller")

        print("init successful")

        print("starting listener")
        self.run()

    def on_press(self, key):
        # 如果是空中事件 直接清空并不触发
        if key == self.config.jump_key:
            # 已有事件还原
            self.thread_events['space'] = threading.Event()
            threading.Thread(target=self.trigger_space).start()
            return

        if self.space_flag:
            return

        # 先记录按下时间
        press_time = time.time()

        # 获取字符d
        key = key_to_str(key)

        # 判断是否在监听的范围内，同时对立按键也不能被监听
        if key in self.config.keyboard.keys():
            if key == 'w':
                self.forward_flag = True
            if key in self.press_timer.keys() or self.config.keyboard[key] in self.press_timer.keys():
                # 如果有记录则不记录时间
                pass
            else:
                # 记录首次按下时间
                print("listen press to:", key, "time:", press_time)
                self.press_timer[key] = press_time

    def on_release(self, key):
        # 先记录抬起时间
        release_time = time.time()

        # 获取字符
        key = key_to_str(key)

        # 判断是否在监听的范围内
        if key in self.config.keyboard.keys() and (not self.forward_flag or key == 'w'):
            # 必须是计时记录的参数
            if key in self.press_timer.keys():
                # 计算总按下时间
                pressed_time: int = release_time - self.press_timer[key]

                print("listened release to:", key, "time:", release_time)
                print(f"============ hold time: {pressed_time} ============")

                # 触发急停
                if key == 'w':
                    self.forward_flag = False
                self.thread_events[key] = threading.Event()
                threading.Thread(target=self.trigger_stop, args=(key, pressed_time)).start()

    def trigger_stop(self, key, pressed_time):

        if pressed_time > self.config.min_trigger:
            print("触发触发")
            self.keyboard_controller.press(self.config.keyboard[key])  # 模拟按下 2 键
            time.sleep(self.config.min_trigger)
            self.keyboard_controller.release(self.config.keyboard[key])  # 模拟松开 2 键

        # 清除按下记录
        del self.press_timer[key]

        # 清理线程
        self.thread_events[key].set()

    def trigger_space(self):
        self.press_timer = {}
        self.space_flag = True
        time.sleep(self.config.space_timer)
        self.space_flag = False
        # 清理线程
        self.thread_events['space'].set()

    def run(self):
        with keyboard.Listener(on_press=self.on_press, on_release=self.on_release) as listener:
            listener.join()  # 启动监听器，保持程序运行
            print("start listener successful")

    def stop(self):
        pass
