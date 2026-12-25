class TimeMap:
    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.hashmap:
            self.hashmap[key].append([value, timestamp])
        else:
            self.hashmap[key] = [[value, timestamp]]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""

        left = 0
        right = len(self.hashmap[key]) - 1

        while left <= right:
            middle = (left + right) // 2

            if self.hashmap[key][middle][1] == timestamp:
                return self.hashmap[key][middle][0]

            elif self.hashmap[key][middle][1] > timestamp:
                right = middle - 1

            else:
                left = middle + 1

        if right < 0:
            return ""

        return self.hashmap[key][right][0]