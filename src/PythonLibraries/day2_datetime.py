# Mastering datetime and timedelta

from datetime import datetime , timedelta

now = datetime.now()

print(now)
print(now.date())
print(now.time())
print(now.year)
print(now.day)
print(now.month)

# create sprcific date

# Split using delimtiter

logs = [
    "2026-12-21 10:15:30 INFO Application started",
    "2026-12-21 10:16:45 ERROR Database connection failed",
    "2026-12-21 10:17:20 INFO Connection restored"
]

for log in logs :
    parts = log.split(" ")
    print( parts)

#Time Calculations Using timedelta

future = now + timedelta(days=7)
print(future)

expiry = datetime(2027,1,23)
timeleft = expiry - now

print(timeleft)

