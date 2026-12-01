class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        sorted_int = sorted(intervals, key=lambda x: x[0])
        merged = [sorted_int[0]]

        for interval in sorted_int:
            if interval[0] <= merged[-1][1]:
                merged[-1][1] = max(interval[1], merged[-1][1])
            else:
                merged.append(interval)
            
        
        return merged
