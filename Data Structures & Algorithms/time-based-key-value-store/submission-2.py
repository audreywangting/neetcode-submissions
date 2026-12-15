from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        values = self.store.get(key, [])

        left = 0
        right = len(values) - 1
        result = ""

        while left <= right:
            mid = (left+right) // 2
            curr_time, curr_val = values[mid]
            if curr_time <= timestamp:
                result = curr_val
                left = mid + 1 # 	合法，但我想找更大的
            else:
                right = mid - 1

        return result
        
