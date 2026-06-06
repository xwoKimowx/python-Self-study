層=int(input("層?"))
a=0
for i in range(1,層+1):
    b=0
    for j in range(1,i*2,2):
        b+=j
    a+=b
print(層,"層需要",a,"塊")