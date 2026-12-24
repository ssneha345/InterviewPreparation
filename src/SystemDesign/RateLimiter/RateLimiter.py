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

    def allowrequests (self , userid : str) -> bool:
        currenttime = time.monotonic()

        with self.lock: # acquires the lock and releases it automatically.
            timestamps = self.requests[userid]

            # remove expired requests 
            while timestamps and (currenttime - timestamps[0] >= self.windowSeconds):
                timestamps.popleft()

            #check rate limit 
            if len(timestamps)>= self.maxrequest:
                return False

            #record request 
            timestamps.append(currenttime)

            return True


if __name__== "__main__" :
    Limiter = RateLimiter(4,5)

    for user in range (20):
        userid = "user1" #+ str(user)
        allowed = Limiter.allowrequests(userid)
        print (f"Request id {userid} has got status {allowed}")

        userid = "user2" #+ str(user)
        allowed = Limiter.allowrequests(userid)
        print (f"Request id {userid} has got status {allowed}")

        time.sleep(1)





