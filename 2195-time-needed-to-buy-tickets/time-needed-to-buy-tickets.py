class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        n = len(tickets)
        # queuw with all persons
        q = deque(range(n))
        #Logic
        time = 0
        while tickets[k] > 0:
            tickets[q[0]] -= 1
            time += 1
            x = q.popleft()
            if tickets[x] > 0:
                q.append(x)
        return time

