def IsPrime(number) :
    for v in range(2,(i)):
        if i % v == 0:
            return False           
            
    return True

z=int(input("輸入 : "))
print("2 是質數")
c=0
b=0
for i in range(3,(z+1)):
    '''
    c=0
    for v in range(2,(i)):
        if i % v == 0:
            c += 1   
            break
    if c == 0:
        print(i, "是質數" ) 
        b+=1
    '''
    if IsPrime(i) :
        print(i,"是質數")
        b+=1
b+=1
print("有" , b , "個質數")