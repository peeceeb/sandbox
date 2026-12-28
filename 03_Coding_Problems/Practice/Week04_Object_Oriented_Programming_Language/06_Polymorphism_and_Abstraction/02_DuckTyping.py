class PDF:
    def read(self):
        print("Reading PDF")


class Word:
    def read(self):
        print("Reading Word")


class Excel:
    def read(self):
        print("Reading Excel")


def process_document(document):
    document.read()


documents = [PDF(), Word(), Excel()]

for doc in documents:
    process_document(doc)