class TimeMap:

    def __init__(self):
        self.dd0 = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.dd0.keys():
            self.dd0[key][timestamp] = value
        else:
            self.dd0[key] = {timestamp: value}


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dd0.keys(): return ""
        currTs = self.dd0[key]
        if len(currTs.keys()) == 0:
            return ""
        else:
            if timestamp in currTs.keys():
                return currTs[timestamp]
            else:
                sortT = sorted(currTs.items(), key=lambda x : currTs.keys())
                currR = ""
                for i in range(len(sortT)):
                    if timestamp >= sortT[i][0]:
                        currR = sortT[i][1]
                    else:
                        break
                return currR