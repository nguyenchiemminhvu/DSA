class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)

        if hamsters.count('H') == 0:
            return 0
        if n == 1:
            return -1
        for i in range(1, n):
            if hamsters[i] == 'H' and hamsters[i - 1] == 'H':
                if i - 2 < 0 or hamsters[i - 2] == 'H':
                    return -1
                if i + 1 >= n or hamsters[i + 1] == 'H':
                    return -1
        
        last_drop = -1
        count = 0
        for i in range(n):
            if hamsters[i] == 'H':
                if last_drop >= 0 and last_drop == i - 1:
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    count += 1
                    last_drop = i + 1
                    continue
                elif i + 1 < n and hamsters[i + 1] == 'H':
                    count += 1
                    last_drop = i - 1
                elif i + 1 >= n:
                    count += 1
                    last_drop = i - 1
        return count