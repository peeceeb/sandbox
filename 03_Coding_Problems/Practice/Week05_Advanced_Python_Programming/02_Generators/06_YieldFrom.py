def employee_ids():
    yield 101
    yield 102
    yield 103

def department_ids():
    yield 201
    yield 202

def all_ids():
    yield from employee_ids()
    yield from department_ids()

result=all_ids()
print(next(result))
print(next(result))
print(next(result))
print(next(result))
print(next(result))

