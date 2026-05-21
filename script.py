# def fun7(*a):
#     i=0;s=0;
#     while i<len(a):
#         if a[i]%2==0:
#
#             s=s+a[i]
#         i+=1
#     print(s)
# fun7(1,7,8,25,30,60,70)
def fun(*a):
    i=0
    s=0
    while i<len(a):
        if i%2==0:
            s+=a[i]
        i+=1
    fun(1,2,3,4,5,7,7,8,8,10)
