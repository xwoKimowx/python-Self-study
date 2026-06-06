import math
'''
N = int(input("輸入N:"))
方向 = int(input("輸入方向:"))
表格 = []
for i in range(N):
    a=list(map(int,input("輸入表內數字:").split()))
    表格.append(a)
'''
N = 5
方向 = 0
表格 = [[3, 4, 2, 1, 4], [4, 2, 3, 8, 9], [2, 1, 9, 5, 6], [4, 2, 3, 7, 8], [1, 2, 6, 4, 3]]



print(表格)
目前行 = (math.ceil(N/2))
目前列 = (math.ceil(N/2))
print(目前行,目前列)