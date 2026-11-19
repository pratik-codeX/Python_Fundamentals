#Q3. Count the frequency of each element.


list = [10,11,5,4,4]

dist = {}

cnt = 0

for i in list:
    if i in dist:
        dist[i] += 1
    else:
        dist[i] = 1

print(dist)