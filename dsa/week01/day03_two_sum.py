"""Day 3: Two Sum. Time O(n), memory O(n)."""


def two_sum(nums, target):
    seen = {}                       # number -> position
    for i, n in enumerate(nums):
        need = target - n           # the number that completes the pair
        if need in seen:
            return [seen[need], i]
        seen[n] = i


if __name__ == "__main__":
    print(two_sum([3, 8, 5, 2], 10))   # [1, 3]
    print(two_sum([3, 3], 6))          # [0, 1]