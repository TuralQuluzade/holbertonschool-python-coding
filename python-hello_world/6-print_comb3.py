#!/usr/bin/python3
result = "01"
for i in range (2,100):
    if i < 10:
        result += ", 0{}".format(i)
        continue
    if str(i)[::-1] in result:
        continue
    result += ", {}".format(i)
print(result)
