L = [2,4,16,14,10,12,8,14,21,5]
print("original list:", L)

count = 0
for i in L:
    count = count + i 

print("sum:", count)
avg = count/len(L)
print('AVERAGE:', avg)

L.sort()
print("smallest element:", L[0])
print("largest element:", L[-1])
