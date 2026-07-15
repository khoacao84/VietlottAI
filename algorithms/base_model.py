class BaseModel:

    name = ""

    def train(self):
        raise NotImplementedError

    def benchmark(self):
        raise NotImplementedError

    def predict(self):
        raise NotImplementedError