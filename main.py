"""Pyton application for move the mouse so I appear connected at work"""

import time
import pyautogui


def move_mouse():
    """Move the mouse every 10 seconds"""
    while True:
        pyautogui.moveRel(0, 10)
        time.sleep(10)


if __name__ == "__main__":
    move_mouse()
