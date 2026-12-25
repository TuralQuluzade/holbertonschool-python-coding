#!/usr/bin/python3
str = "00"
for i in range(1,100):
    if i < 10:
        str += ", 0{}".format(i)
        continue
    str += ", {}".format(i) 
print(str)
