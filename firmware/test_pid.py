from pid import PID


def test_proporsional():
    assert PID(kp=2.0).update(5.0, 3.0, 0.1) == 4.0


def test_integral():
    pid = PID(kp=0.0, ki=1.0)
    pid.update(1.0, 0.0, 0.5)
    assert pid.update(1.0, 0.0, 0.5) == 1.0


def test_derivatif():
    pid = PID(kp=0.0, kd=1.0)
    pid.update(1.0, 0.0, 0.5)
    assert pid.update(2.0, 0.0, 0.5) == 2.0
