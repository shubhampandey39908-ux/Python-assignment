def factorial(a):
    facto_rial=1
    for i in range(a,1,-1):
        facto_rial=facto_rial*i
    print(f'factorial of {a} is {facto_rial}')
    return facto_rial
a=int(input("enter the number: "))
res_1=factorial(a)
print(res_1)
out_put=input()
