def func():
    x = 0
    print('Part 1')
    print(x)
    yield x
    x += 10
    print('Part 2')
    print(x)
    yield x 
    x += 5
    print('Part 3')
    print(x)
    yield x


try:
    test = func()
    print(type(test))
    z = next(test)
    
    z = next(test)
    
    z = next(test)
    
except StopIteration:
    print('Deu ruim')

def funcSenc():
    print('SendPart 1')

    x = yield
    print(x)
    print('SendPart 2')

    a = yield
    print(a)
    print('SendPart 3')

try:
    y = funcSenc()

    next(y)
    y.send(6)
    y.send(12)
except StopIteration: 
    print('Deu ruim')

    