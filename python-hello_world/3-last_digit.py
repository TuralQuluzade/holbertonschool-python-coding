#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
end = str(number)[-1]
if number >= 0:
    if int(str(number)[-1]) > 5:
        print(f"Last digit of {number} is {end} and is greater than 5")
    elif int(str(number)[-1]) == 0:
        print(f"Last digit of {number} is {end} and is 0")
    else:
        print(f"Last digit of {number} is {end} and is less than 6 and not 0")
else:
    print(f"Last digit of {number} is -{end} and is less than 6 and not 0")
