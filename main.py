import time

reminder = input("What should I remind you about? ")
delay = int(input("Remind you in how many seconds? "))

print("Okay, I'll remind you soon...")
time.sleep(delay)
print(f"🔔 Reminder: {reminder}")
