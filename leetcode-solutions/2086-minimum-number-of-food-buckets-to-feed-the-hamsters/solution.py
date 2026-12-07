class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        arr = list(hamsters)
        buckets = 0

        for i in range(n):
            if arr[i] == 'H':
                # Already fed by a bucket placed at i - 1
                if i > 0 and arr[i - 1] == 'B':
                    continue

                # Prefer placing bucket to the right so it can help i + 2
                if i + 1 < n and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    buckets += 1
                # Otherwise place bucket to the left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    buckets += 1
                else:
                    return -1

        return buckets
