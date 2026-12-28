class Numbers:

    def __init__(self):
        self.current = 10

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 50:
            value = self.current
            self.current += 10
            return value

        raise StopIteration


numbers = Numbers()

for number in numbers:
    print(number)