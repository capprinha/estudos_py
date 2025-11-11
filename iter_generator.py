myList = [1,2,3,4,5,]

#for list in myList:
#    print(list)
listIterator = iter(myList)
print(listIterator)

while True:
    try:
        print(next(listIterator))
    except StopIteration:
        break

def myGen():
    n = 1
    print('Primeiro print, n igual {}'.format(n))
    yield n 
    n += 1
    print('Segundo print, n igual a {}'.format(n))
    yield n
    n += 1
    print('Terceiro e ultimo print, n igual a {}'.format(n))
    yield n

test = myGen()
while True:
    try:
        print(next(test))
    except StopIteration:
        break
