class PID:
    def __init__(self, kp):
        self.kp = kp

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        return self.kp * error
