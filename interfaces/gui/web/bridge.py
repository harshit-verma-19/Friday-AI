class FridayBridge:
    def __init__(self):
        self.status = "STANDBY"

    def get_status(self):
        return self.status

    def set_status(self, status):
        self.status = status
        return self.status

    def ping(self):
        return "FRIDAY BRIDGE ONLINE"
