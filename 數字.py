import random

def generate_unique_number():
    while True:
        number = random.sample(range(0, 10), 3)
        return int(''.join(map(str, number)))

unique_number = generate_unique_number()
print("產生的三位數且數字不相同的數字是:", unique_number)
playerNumbers=input("你覺得數字是: ")
