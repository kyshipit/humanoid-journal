#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""uinput 虚拟 Xbox 360 手柄。

用途：在没有实体手柄的 WSL2 上造一个 /dev/input/eventN，
让走 pygame/SDL 的程序（如 unitree_mujoco simulate_python）能枚举到它。

关键点：
- ABS_Z / ABS_RZ 范围取 0..255，按下写 255。SDL 会把它归一化成
  静止 -1.00、按下 +1.00，与桥接里的 get_axis(...) > 0 判定一致。
- 十字键用 ABS_HAT0X / ABS_HAT0Y，范围 -1..1。SDL 的 hat 与之相反：
  ABS_HAT0Y=-1 表示"上"，SDL 读到 (0, +1)。
- 左摇杆 X/Y 用 -32768..32767。前进是 ABS_Y 取负值。
- 按键顺序按 SDL 的 Xbox 映射：A=0 B=1 X=2 Y=3 LB=4 RB=5 SELECT=6 START=7
"""

import os
import time

from evdev import UInput, AbsInfo, ecodes as e

PAD_NAME = "Microsoft X-Box 360 pad (virtual)"
VENDOR = 0x045E
PRODUCT = 0x028E


def make_pad():
    """创建虚拟手柄，返回 evdev 的 UInput 对象。设备权限会被放开到 666。"""
    cap = {
        e.EV_KEY: [
            e.BTN_A, e.BTN_B, e.BTN_X, e.BTN_Y,
            e.BTN_TL, e.BTN_TR,
            e.BTN_SELECT, e.BTN_START,
            e.BTN_MODE, e.BTN_THUMBL, e.BTN_THUMBR,
        ],
        e.EV_ABS: [
            (e.ABS_X, AbsInfo(0, -32768, 32767, 16, 128, 0)),
            (e.ABS_Y, AbsInfo(0, -32768, 32767, 16, 128, 0)),
            (e.ABS_Z, AbsInfo(0, 0, 255, 0, 0, 0)),
            (e.ABS_RX, AbsInfo(0, -32768, 32767, 16, 128, 0)),
            (e.ABS_RY, AbsInfo(0, -32768, 32767, 16, 128, 0)),
            (e.ABS_RZ, AbsInfo(0, 0, 255, 0, 0, 0)),
            (e.ABS_HAT0X, AbsInfo(0, -1, 1, 0, 0, 0)),
            (e.ABS_HAT0Y, AbsInfo(0, -1, 1, 0, 0, 0)),
        ],
    }
    pad = UInput(
        cap,
        name=PAD_NAME,
        vendor=VENDOR,
        product=PRODUCT,
        version=0x0800,
        bustype=e.BUS_USB,
    )
    time.sleep(0.2)
    try:
        os.chmod(pad.device, 0o666)
    except OSError:
        pass
    return pad


def probe(seconds=20):
    """只读探针：按桥接同样的索引打印，确认按键是否被 pygame 正确读到。"""
    import pygame

    pygame.init()
    pygame.joystick.init()
    n = pygame.joystick.get_count()
    print("count =", n)
    if n == 0:
        return
    js = pygame.joystick.Joystick(0)
    js.init()
    print("name:", js.get_name(),
          "| axes:", js.get_numaxes(),
          "| buttons:", js.get_numbuttons(),
          "| hats:", js.get_numhats())
    t0 = time.time()
    while time.time() - t0 < seconds:
        pygame.event.get()
        print(f"LT(a2)={js.get_axis(2):+.2f} "
              f"RT(a5)={js.get_axis(5):+.2f} "
              f"A(b0)={js.get_button(0)} "
              f"hat={js.get_hat(0)} "
              f"LY(a1)={js.get_axis(1):+.2f}", flush=True)
        time.sleep(0.5)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", action="store_true", help="建手柄并做 20 秒只读探针")
    args = ap.parse_args()

    pad = make_pad()
    print(f'pad: device {pad.device}, name "{PAD_NAME}", phys "py-evdev-uinput"')
    try:
        if args.probe:
            probe()
        else:
            print("设备已创建，Ctrl-C 退出（退出后设备消失）")
            while True:
                time.sleep(1)
    finally:
        pad.close()