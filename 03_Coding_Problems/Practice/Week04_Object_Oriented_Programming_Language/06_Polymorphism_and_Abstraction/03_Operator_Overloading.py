class Model:
    def __init__(self, name, accuracy):
        self.name = name
        self.accuracy = accuracy

    def __add__(self, other):
        return self.accuracy + other.accuracy

    def __gt__(self, other):
        return self.accuracy > other.accuracy


model1 = Model("BERT", 92)
model2 = Model("RoBERTa", 95)

print(model1 + model2)
print(model1 > model2)
print(model2 > model1)