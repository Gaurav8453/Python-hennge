import sys

def build_cases(data, index, remaining):
    # Stop if no more test cases
    if remaining == 0:
        return []

    # If input incomplete, handle safely
    if index >= len(data):
        return [(0, [])] + build_cases(data, index + 2, remaining - 1)

    x = int(data[index])

    # If numbers line missing
    if index + 1 >= len(data):
        return [(x, [])] + build_cases(data, index + 2, remaining - 1)

    nums = list(map(int, data[index + 1].split()))

    return [(x, nums)] + build_cases(data, index + 2, remaining - 1)


def calc(nums, i):
    # Recursively calculate sum of power 4 of negative numbers
    if i >= len(nums):
        return 0

    if nums[i] < 0:
        return (nums[i] ** 4) + calc(nums, i + 1)

    return calc(nums, i + 1)


def solve(cases, i):
    # Process each test case recursively
    if i >= len(cases):
        return

    x, nums = cases[i]

    if x != len(nums):
        print(-1)
    else:
        print(calc(nums, 0))

    solve(cases, i + 1)


def main():
    data = sys.stdin.read().strip().split("\n")

    # If no input
    if len(data) == 0 or data[0] == "":
        return

    n = int(data[0])

    cases = build_cases(data, 1, n)

    solve(cases, 0)


if __name__ == "__main__":
    main()