class SensorModel:
    def __init__(self, bias=0.0):
        self.bias = bias
    def read(self, value):
        return value + self.bias
