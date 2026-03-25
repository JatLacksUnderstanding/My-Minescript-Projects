import math
import random
import time

from system.lib import minescript
from system.lib.minescript import EventQueue, EventType


def randomDelay(lo, hi):
    if hi <= lo:
        return lo

    roll = random.random()

    if roll < 0.15:
        return lo
    elif roll < 0.25:
        return hi + 1 + random.randint(1, max(1, (hi - lo) * 2))
    else:
        u1 = max(1e-10, abs(random.random()))
        u2 = max(1e-10, abs(random.random()))
        gaussian = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
        mid = (lo + hi) / 2
        sigma = (hi - lo) / 3
        result = int(round(mid + gaussian * sigma))
        return max(lo, min(hi, result))


toggle = False
with EventQueue() as event_queue:
    event_queue.register_mouse_listener()

    while True:
        try:

            event = event_queue.get(block=False)
            if event.type == EventType.MOUSE:
                if event.button == 1:
                    if event.action == 1:
                        toggle = True
                    if event.action == 0:
                        toggle = False

        except:
            pass

            main_hand = minescript.player_hand_items().main_hand

        if toggle == True:
            if main_hand and 'minecraft:experience_bottle' == main_hand['item']:
                minescript.player_press_use(True)
                time.sleep(randomDelay(1, 3) * 0.001)
                minescript.player_press_use(False)
                time.sleep(randomDelay(5, 8) * 0.01)
