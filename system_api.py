class SystemController:
    def __init__(self, ip):
        self.ip = ip
        self.connected = False

    def connect(self):
        self.connected = True
        return True

    def disconnect(self):
        self.connected = False
        return True

    def get_status(self):
        return "READY" if self.connected else "OFFLINE"

    def reboot(self):
        return True if self.connected else False