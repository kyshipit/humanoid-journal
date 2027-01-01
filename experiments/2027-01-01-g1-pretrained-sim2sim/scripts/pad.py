#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""虚拟手柄时间线：LT+十字上 -> RT+A -> 推前进，然后回中退出。

对应 unitree_rl_mjlab 的 g1 FSM：
  Passive  --(LT + up.on_pressed)-->  FixStand
  FixStand --(RT + A.on_pressed) -->  Velocity
  前进 = 左摇杆 Y 取负（桥接里是 -get_axis(LY)）

用法：
  sudo python3 pad.py --t0 60 --t1 10 --t2 10 --fwd 24000 --hold 20
"""

import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from evdev import ecodes as e
from vpad import make_pad


def press_lt_up(pad, hold=1.0):
    pad.write(e.EV_ABS, e.ABS_Z, 255)
    pad.write(e.EV_ABS, e.ABS_HAT0Y, -1)
    pad.syn()
    time.sleep(hold)
    pad.write(e.EV_ABS, e.ABS_Z, 0)
    pad.write(e.EV_ABS, e.ABS_HAT0Y, 0)
    pad.syn()


def press_rt_a(pad, hold=1.0):
    pad.write(e.EV_ABS, e.ABS_RZ, 255)
    pad.write(e.EV_KEY, e.BTN_A, 1)
    pad.syn()
    time.sleep(hold)
    pad.write(e.EV_ABS, e.ABS_RZ, 0)
    pad.write(e.EV_KEY, e.BTN_A, 0)
    pad.syn()


def push_forward(pad, amount, hold):
    pad.write(e.EV_ABS, e.ABS_Y, -int(amount))
    pad.syn()
    time.sleep(hold)
    pad.write(e.EV_ABS, e.ABS_Y, 0)
    pad.syn()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t0", type=float, default=30)
    ap.add_argument("--t1", type=float, default=5)
    ap.add_argument("--t2", type=float, default=5)
    ap.add_argument("--fwd", type=int, default=24000)
    ap.add_argument("--hold", type=float, default=15)
    args = ap.parse_args()

    pad = make_pad()
    print(f'pad: device {pad.device}, name "Microsoft X-Box 360 pad (virtual)", '
          f'phys "py-evdev-uinput"')
    try:
        print(f"等待 {args.t0:g} 秒，留给 sim 与 g1_ctrl 启动 ...", flush=True)
        time.sleep(args.t0)

        print(">>> LT + Up  (Passive -> FixStand)", flush=True)
        press_lt_up(pad, hold=1.0)

        time.sleep(args.t1)

        print(">>> RT + A  (FixStand -> Velocity)", flush=True)
        press_rt_a(pad, hold=1.0)

        time.sleep(args.t2)

        print(f">>> 前进 ABS_Y = -{args.fwd}", flush=True)
        push_forward(pad, args.fwd, args.hold)

        print(">>> 回中并退出", flush=True)
    finally:
        pad.close()


if __name__ == "__main__":
    main()