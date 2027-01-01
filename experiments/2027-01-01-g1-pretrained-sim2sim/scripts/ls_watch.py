import os
import struct
import sys
import time

sys.path.insert(0, os.path.expanduser("~/dds0102"))

from unitree_sdk2py.core.channel import ChannelFactoryInitialize, ChannelSubscriber
from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowState_

count = 0
last = None


def cb(msg):
    global count, last
    count += 1
    b = bytes(msg.wireless_remote)
    ly = struct.unpack("<f", b[20:24])[0]
    cur = (b[2], b[3], round(ly, 3))
    if cur != last:
        last = cur
        print(
            f"[{time.strftime('%H:%M:%S')}] count={count} "
            f"byte2=0x{b[2]:02x} {b[2]:08b} | "
            f"byte3=0x{b[3]:02x} {b[3]:08b} | "
            f"L2={b[2] >> 5 & 1} R2={b[2] >> 4 & 1} "
            f"A={b[3] & 1} up={b[3] >> 4 & 1} | ly={ly:+.3f}",
            flush=True,
        )
    elif count % 200 == 0:
        print(
            f"[{time.strftime('%H:%M:%S')}] count={count} heartbeat "
            f"byte2=0x{b[2]:02x} byte3=0x{b[3]:02x} ly={ly:+.3f}",
            flush=True,
        )


ChannelFactoryInitialize(0, "eth2")
sub = ChannelSubscriber("rt/lowstate", LowState_)
sub.Init(cb, 10)
print("subscribed rt/lowstate, 120s ...", flush=True)
time.sleep(120)