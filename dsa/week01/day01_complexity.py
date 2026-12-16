import time
from collections import deque

def timeit(label, fn):
    s = time.perf_counter(); fn()
    print(f"{label:<22} {time.perf_counter() - s:.4f} s")

N = 100_000
def list_front():
    lst = []
    for i in range(N): lst.insert(0, i)
def deque_front():
    dq = deque()
    for i in range(N): dq.appendleft(i)
timeit("list.insert(0, x)", list_front)
timeit("deque.appendleft(x)", deque_front)

big_list = list(range(1_000_000)); big_set = set(big_list)
targets = range(999_000, 1_000_000)
timeit("x in list", lambda: [t in big_list for t in targets])
timeit("x in set", lambda: [t in big_set for t in targets])


# list.insert(0, x) is slow - O(n) because lists  store its items in one continuous block of memory in order so to put a new item in the front all other items have to shift by position to the right and therefor the total work grows very fast.
# deque.appendleft(x) is fast — O(1) because both ends of the deque are open so the first item is attached without moving anything.
# x in set is fast — O(1) on average because a set is a hash table and all of its x are turned into a number (its hash) which tells it exactly which slot x would be in so instead of scanning it just checks that slot
# x in list is O(n) because because python checks items one by one until it finds x