def key_to_str(key):
    try:
        # 记录按下的按键str
        key: str = key.char
        return key
    except AttributeError:
        # 如果是特殊按键直接返回
        return False