class EvenNumbers:
    def __iter__(self):
        return EvenNumbersIterator()

class EvenNumbersIterator:

    def __init__(self):
        self.current=2

    def __iter__(self):
        return self

    def __next__(self):
        if self.current<=20:
            value=self.current
            self.current+=2
            return value
        raise StopIteration
    



numbers = EvenNumbers()

iterator1 = iter(numbers)
iterator2 = iter(numbers)

print(next(iterator1))
print(next(iterator1))
print(next(iterator2))
print(next(iterator1))
print(next(iterator2))







import torch
import torch.nn as nn

loss_function = nn.CrossEntropyLoss()
loss = loss_function(predictions, actual_values)





