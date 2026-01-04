# The Monte Carlo Dice Simulation

import random
import statistics


results = []
for i in range(1000):
    first = random.randint(1, 6)
    second = random.randint(1, 6)
    dice_sum = first + second
    results.append(dice_sum)

mean = statistics.mean(results)
median = statistics.median(results)
mode = statistics.mode(results)

print("--- Simulation Results (1000 rolls) ---")
print(f"Mean: {mean:.2f}")
print(f"Median: {median:.2f}")
print(f"Mode: {mode}")
