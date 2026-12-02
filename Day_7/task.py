# for i in range(7):
#     print(i)


# Nested Loops


# for i in range(5):
#     for j in range(4):
#         print(i,j)

'''
****
****
****
****
'''

# for i in range(4):
#     for j in range(4):
#         print("*",end=" ")
#     print()

'''
0000
1111
2222
3333
'''

# for i in range(4):
#     for j in range(4):
#         print(j,end=" ")
#     print()

'''
11111
22222
33333
44444
'''
# for i in range(1,5):
#     for j in range(1,6):
#         print(j,end="")
#     print()

'''
0
11
222
3333
44444
'''

# for i in range(5):
#     for j in range(0,i+1):
#         print(i,end="")
#     print()

'''
0
01
012
0123
01234
'''

# for i in range(5):
#     for j in range(0,i+1):
#         print(j,end="")
#     print()

for i in range(5):
    for j in range(0,i+1):
        print("*",end="")
    print()