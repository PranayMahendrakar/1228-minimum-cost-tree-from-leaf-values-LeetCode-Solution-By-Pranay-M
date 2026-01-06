class Solution:
    def mctFromLeafValues(self, arr: List[int]) -> int:
        # Greedy approach with monotonic stack
        # We want to combine smaller values first
        stack = [float('inf')]
        result = 0
        
        for num in arr:
            while stack[-1] <= num:
                mid = stack.pop()
                result += mid * min(stack[-1], num)
            stack.append(num)
        
        # Combine remaining elements in stack
        while len(stack) > 2:
            result += stack.pop() * stack[-1]
        
        return result