# OBJECTIVE : Add remaining requests and retry-after
# Remaining Requests = Maximum Allowed Requests − Active Requests
# DRY principle = (do not repeat youself)
# RetryAfter

import time
import threading
from collections import defaultdict , deque

class RateLimiter :

    def __init__(self , maxrequest : int , windowSeconds :int ):
        if maxrequest <= 0 or windowSeconds <=0 :
            raise ValueError("Limits must be positive")
        self.maxrequest = maxrequest
        self.windowSeconds = windowSeconds
        self.requests = defaultdict(deque)
        self.lock = threading.Lock()

    def removeExpireRequest(self , timestamps , currenttime):
        while timestamps and (currenttime - timestamps[0] >= self.windowSeconds):
                        timestamps.popleft()

    def allowrequests (self , userid : str) -> bool:
        currenttime = time.monotonic()

        with self.lock: # acquires the lock and releases it automatically.
            timestamps = self.requests[userid]

            # remove expired requests 
            # self.removeExpireRequest(timestamps,currenttime)

            while timestamps and (currenttime - timestamps[0] >= self.windowSeconds):
                timestamps.popleft()

            #check rate limit 
            if len(timestamps)>= self.maxrequest:
                return False

            #record request 
            timestamps.append(currenttime)

            return True

    def remainingrequest(self, userid :str):
        currenttime = time.monotonic()

        while self.lock:
            timestamps = self.requests[userid]

            # Remove expired Request
            while timestamps and (currenttime - timestamps[0] >= self.windowSeconds):
                timestamps.popleft()

            # calculate remaining requests 

            remaining = self.maxrequest - len( timestamps)

            return remaining


    def retryAfter(self, userid: str) -> float:

        currenttime = time.monotonic()

        with self.lock:

            timestamps = self.requests[userid]

            # Remove expired timestamps
            while timestamps and (
                currenttime - timestamps[0] >= self.windowSeconds
            ):
                timestamps.popleft()

            # User can make another request immediately
            if len(timestamps) < self.maxrequest:
                return 0.0

            # Calculate time until oldest request expires
            difference = (
                timestamps[0] + self.windowSeconds
            ) - currenttime

            return max(0.0, difference)
         
            



if __name__== "__main__" :
    Limiter = RateLimiter(4,7)

    for user in range (20):
        userid = "user1" #+ str(user)
        allowed = Limiter.allowrequests(userid)
        remaining = Limiter.remainingrequest(userid)
        retryafter = Limiter.retryAfter("user1")
        print (f"Request id {userid} -allowed- {allowed} - remaining {remaining} -retryafter {retryafter}")

        userid = "user2" #+ str(user)
        allowed = Limiter.allowrequests(userid)
        remaining = Limiter.remainingrequest(userid)
        retryafter = Limiter.retryAfter("user2")

        print (f"Request id {userid} -allowed- {allowed} - remaining {remaining} -retryafter {retryafter}")

        time.sleep(1)








