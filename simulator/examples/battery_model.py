class BatteryModel:
    def __init__(self, capacity_mah=1000):
        self.cap = capacity_mah
    def discharge(self, mA, seconds):
        return max(0, self.cap - (mA * (seconds/3600)))
