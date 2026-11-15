class TimeMap:

    def __init__(self):
        self.store={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key  not in self.store:
            self.store[key]={}
        if timestamp not in self.store:
            self.store[key][timestamp] =[]
            self.store[key][timestamp].append(value)

        

    def get(self, key: str, timestamp: int) -> str:
        #base case
        if key not in self.store:
            return ""
        seen = -1

        for time in self.store[key]:
            if time <= timestamp:
                seen=max(seen, time)
        return "" if seen == -1 else self.store[key][-1]
