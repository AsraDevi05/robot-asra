class PID:
    def __init__(self, kp, ki=0.0):
        self.kp = kp
        self.ki = ki
        self.integral = 0.0

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        self.integral += error * dt
        return self.kp * error + self.ki * self.integral
