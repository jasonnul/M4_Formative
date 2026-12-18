"""Greeting module to allow custom message based on the time zone.

Called by main.py and used to define the time of day: morning, afternoon, or evening
"""

from datetime import datetime as dt

user_hour = dt.now().hour

def greeting_message():
    """Returns a greeting based on the hour integer for the local time zone"""
    if user_hour <12:
        greeting = "Good morning"
    elif user_hour <17:
        greeting = "Good afteroon"
    else:
        greeting = "Good evening"
    return greeting