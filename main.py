cyclist1=int(input("what is the first cyclists speed"))
cyclist2=int(input("what is the second cyclists speed"))
cyclist3=int(input("what is the third cyclists speed"))
average=(cyclist1+cyclist2+cyclist3)/3
print("the average is",average)
if average > cyclist1 and average > cyclist2 and average > cyclist3:
    print("%d is higher than %d, %d, %d" %(average,cyclist1,cyclist2,cyclist3))
elif average > cyclist1 and average > cyclist2:
    print("%d is higher than %d %d" %(average, cyclist1, cyclist2))
elif average > cyclist2 and average > cyclist3:
    print("%d is higher than %d %d" %(average, cyclist2, cyclist3))
elif average > cyclist1 and average > cyclist2:
    print("%d is higher than %d %d" %(average, cyclist1, cyclist3))
elif average > cyclist1:
    print("%d is higher than %d" %(average, cyclist1))
elif average > cyclist2:
    print("%d is higher than %d"%(average, cyclist2))
elif average > cyclist3:
    print("%d is higher than %d" %(average,cyclist3))
else:
    print("invalid input")