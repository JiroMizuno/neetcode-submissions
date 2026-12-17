class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.recent = [] 
        self.cap = capacity

    def get(self, key: int) -> int:
        if key in self.cache.keys():
            # renew element in recency array
            self.recent.remove(key)
            self.recent = [key] + self.recent
            return self.cache[key]
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        # re-put if key exists
        if key in self.recent: self.recent.remove(key)
        self.recent = [key] + self.recent
        self.cache[key] = value

        # remove the least used
        while len(self.recent) > self.cap:
            curr = self.recent.pop()
            self.cache.pop(curr)
