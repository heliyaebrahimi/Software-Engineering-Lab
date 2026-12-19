import random


numbers = []

for i in range(100):
    numbers.append(random.randint(1, 100))


averages = []

for i in range(len(numbers) - 2):
    average = (numbers[i] + numbers[i + 1] + numbers[i + 2]) / 3
    averages.append(average)

print("Original array:")
print(numbers)

print("\nMoving averages:")
for i in range(len(averages)):
    print(
        f"Numbers {i + 1} to {i + 3}: "
        f"{numbers[i]}, {numbers[i + 1]}, {numbers[i + 2]} "
        f"=> Average = {averages[i]:.2f}"
    )

print("\nSecond array:")
print(averages)
