class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # 1. get each car's position & speed
        # 2. calculate time to arrive at the target & sort with position (後面的車不能超過前車)
        # 3. put time into stack, keep popping out to compare


        cars = list(zip(position, speed))
        cars.sort(reverse=True) # 從最靠近終點的車開始處理

        stack = []

        for pos, speed in cars:
            time = (target - pos) / speed

            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)

