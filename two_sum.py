def two_sum(numbers: list[int], target: int) -> list[int]:
    """Return the indices of two numbers that add up to target."""
    seen: dict[int, int] = {}

    for index, number in enumerate(numbers):
        required = target - number

        if required in seen:
            return [seen[required], index]

        seen[number] = index

    return []


if __name__ == "__main__":
    numbers = [2, 7, 11, 15]
    target = 9
    print(two_sum(numbers, target))
