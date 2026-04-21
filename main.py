#Three cyclists are riding at the speed of 10, 20, and 30 km/h. find the average 
# and compare which cyclist is riding slower than the average speed?
x=10
y=20
z=30
avg=(x+y+z)/3
print(avg)
if x<avg:
    print(f"{x} is lower than the average speed.")
elif y<avg:
    print(f"{y} is lower than the average speed.")
elif z<avg: 
    print(f"{z} is lower than the average speed.")
else:
    pass