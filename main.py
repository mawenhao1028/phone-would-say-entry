#!/usr/bin/env python3
"""make.fun bounty: The Funniest Thing Your Phone Would Say"""

import os

line = (
    "You ask me 'what's the weather' while staring straight at the sky, "
    "you screenshot our chats to show your friends, and you've named "
    "my Bluetooth 'Free Candy Van' — I deserve a better therapist."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
