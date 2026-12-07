# Given a list of integers and a target, return the indices of two distinct
# values that add up to the target. Assume there is exactly one valid pair.


def two_sum(nums, target):
    seen_numbers = {}

    for index, number in enumerate(nums):
        needed_number = target - number

        if needed_number in seen_numbers:
            return [seen_numbers[needed_number], index]

        seen_numbers[number] = index

    raise ValueError("No two numbers add up to the target.")


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 18
    print("Indices:", two_sum(nums, target))
