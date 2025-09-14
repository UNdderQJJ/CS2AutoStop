from pynput import keyboard


class Config:
    def __init__(self):
        # wasd 按键自行替换
        self.keyboard: dict = { # 键盘监听反馈
            "w": "s",
            "s": "w",
            "a": "d",
            "d": "a",
        }

        # 跳跃按键 (暂时不支持鼠标)
        self.jump_key = keyboard.Key.space

        # 空中不触发急停时间
        self.space_timer: float = .85

        # 开启监听
        self.start_key = keyboard.Key.f9

        # 关闭监听
        self.stop_key = keyboard.Key.f10

        # 急停最低触发时间 (满足条件才会触发急停，防止peek时来回拉扯)
        self.min_trigger: float = .075
