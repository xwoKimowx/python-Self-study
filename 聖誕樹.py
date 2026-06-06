a=(int(input("曾數:")))
print("-"*50)
for j in range(2,a+2):
    for i in range(1,(j+1)):
        print('{:^{}s}'.format("*"*(i*2-1),a*2+1))
print('{:^{}s}'.format("*",a*2+1))