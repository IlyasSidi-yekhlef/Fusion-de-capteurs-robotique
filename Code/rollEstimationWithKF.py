import math
import KalmanFilter as kf
import numpy as np
import matplotlib.pyplot as plt
import ImuData as imud

if __name__ == '__main__':

    Te = 0.01  # 100 Hz

    fileName = 'donneesIMUPetitsAngles.txt'
    delimiter = '\t'
    imuMes = imud.ImuData(fileName, delimiter, Te)

    nx = 2
    nu = 1
    ny = 1

    Ak = np.array([[1.0, -Te],
                   [0.0,  1.0]])
    Bk = np.array([[Te],
                   [0.0]])
    Ck = np.array([[1.0, 0.0]])

    # Bruits
    gyroRollRateStdDev = 0.02
    gyroRollRateBiasStdDev = 0.00005
    acceleroRollStdDev = 0.1
    biasRateGyro = 0.0

    Qk = Te * np.array([[gyroRollRateStdDev**2,         0.0],
                        [0.0,                   gyroRollRateBiasStdDev**2]])
    Rk = np.array([acceleroRollStdDev**2])

    x0 = np.array([[0.0], [-biasRateGyro]])
    P0 = np.array([[0.5, 0.0],
                   [0.0, 0.1]])

    rollKF = kf.KalmanFilter(nx, nu, ny)
    rollKF.setStateEquation(Ak, Bk)
    rollKF.setCk(Ck)
    rollKF.setQk(Qk)
    rollKF.setRk(Rk)
    rollKF.initFilter(x0, P0)

    estimatedRoll = [x0[0, 0]]
    estimatedBias = [x0[1, 0]]
    rollFromGyro = [0.0]
    rollFromAcc = []
    rollImu = []
    k_vect = [0]

    for i in range(len(imuMes.time)):

        uk = np.array([[imuMes.gyrX[i]]])

        rollKF.predict(uk)

        ay = imuMes.accY[i]
        az = imuMes.accZ[i]
        z  = np.array([[math.atan2(ay, az)]])
        rollFromAcc.append(z[0])

        rollKF.update(z)

        estimatedRoll.append(rollKF.xk[0, 0])
        estimatedBias.append(rollKF.xk[1, 0])
        rollImu.append(math.radians(imuMes.rollDeg[i]))
        k_vect.append(i + 1)

        rollGyro = rollFromGyro[-1] + Te * imuMes.gyrX[i]
        rollFromGyro.append(rollGyro)

    fig1, ax1 = plt.subplots()
    ax1.plot(k_vect, estimatedRoll, color='r', label='Kalman roll')
    ax1.plot(k_vect[1:], rollImu, color='b', label='IMU roll (ref)')
    ax1.plot(k_vect, rollFromGyro, color='k', linestyle='--', label='gyro')
    ax1.plot(k_vect[1:], rollFromAcc, color='g', linestyle='--', label='acc')
    ax1.set_title('Roll (roulis) estimation')
    ax1.set_ylabel('roll (rad)')
    ax1.set_xlabel('k')
    ax1.grid(True)
    ax1.legend()

    fig2, ax2 = plt.subplots()
    ax2.plot(k_vect, estimatedBias, color='m')
    ax2.set_title('bias estimé du gyro (roll)')
    ax2.set_ylabel('bias (rad/s)')
    ax2.set_xlabel('k')
    ax2.grid(True)

    plt.show()