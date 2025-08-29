sample = [6,5,3,4,7,8]
#Converting a list to a set
sampleset = set(sample)

print(sampleset)
#Sets are not indexible

if 9 in sampleset:
    print("yes")
else:
    print("no")

myset = set([])
myset.add(13)
myset.add("elephant")
myset.add(1999)
myset.add("pop")
print(myset)

myset.remove(1999)
print(myset)
#remove throws an error if element is not present

myset.discard(4)
print(myset)
#discard does not throw an error if an element is not present

gt = {5,6,78,9,9}
ts = {3,6,2,1,0}

print(gt.union(ts))
print(gt|ts)

print(gt.intersection(ts))
print(gt&ts)

print(gt.difference(ts))
print(gt-ts)

print(gt.symmetric_difference(ts))
print(gt^ts)
