import sys
import time

import pygame

pygame.init()
pygame.joystick.init()
n = pygame.joystick.get_count()
print("count =", n)
if n == 0:
    sys.exit("no pad")

js = pygame.joystick.Joystick(0)
js.init()
print("name:", js.get_name(),
      "| axes:", js.get_numaxes(),
      "| buttons:", js.get_numbuttons(),
      "| hats:", js.get_numhats())

t0 = time.time()
while time.time() - t0 < 25:
    pygame.event.get()
    print(f"LT(a2)={js.get_axis(2):+.2f} "
          f"RT(a5)={js.get_axis(5):+.2f} "
          f"A(b0)={js.get_button(0)} "
          f"hat={js.get_hat(0)} "
          f"LY(a1)={js.get_axis(1):+.2f}", flush=True)
    time.sleep(0.5)