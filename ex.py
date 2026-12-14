def estaisticas(nums):
    total = sum(nums)
    media = total / len(nums)
    return total, media

t, m = estaisticas({8, 9, 7})
print(f"Total: {t}, Media: {m} ")