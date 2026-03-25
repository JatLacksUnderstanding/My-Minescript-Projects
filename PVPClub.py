import time

from minescript_plus import Gui
from system.lib import minescript
from system.lib.minescript import EventQueue, EventType

invite_queue = set()
last_inv_timer = 0
client_name = minescript.player_name()

with (EventQueue() as event_queue):
    event_queue.register_chat_listener()
    while True:

        Gui.set_actionbar("Auto Invite ON")
        try:
            event = event_queue.get()
            if event.type == EventType.CHAT:
                if not event.message.lower().startswith("(party)") and not event.message.startswith(
                        "+"):  # + exclude debug messages
                    if "»" in event.message:
                        message_parts = event.message.split("»")
                    else:
                        message_parts = event.message.split()

                    if not message_parts[0][:-1].strip() == client_name:
                        username = message_parts[0][:-1].strip()
                        text = message_parts[1].strip().lower()

                    if "321" in text.lower():
                        invite_queue.add(username)
        except:
            pass

        timer = time.time()

        if len(invite_queue) and (timer - last_inv_timer) > 1:
            minescript.execute(f"/party invite {invite_queue.pop()}")
            last_inv_timer = timer
            timer = 0
