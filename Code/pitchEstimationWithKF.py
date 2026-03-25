# -*- coding: utf-8 -*-
"""
Pitch estimation from gyro and accelero measurements
using Kalman Filter (small angles assumption)

(c) S. Bertrand
"""

import math
import KalmanFilter as kf
import numpy as np
import matplotlib.pyplot as plt
import ImuData as imud

if __name__ == '__main__':

    # sampling period (s)
    Te = 0.01  # 100 Hz

    # read data file
    fileName = 'donneesIMUPetitsAngles.txt'
    delimiter = '\t'
    imuMes = imud.ImuData(fileName, delimiter, Te)

    # system definition
    nx = 2  # [angle, bias]
    nu = 1  # input: pitch rate from gyro
    ny = 1  # measurement: pitch angle from accelerometer

    # Discrete-time state-space matrices
    Ak = np.array([[1.0, -Te],
                   [0.0, 1.0]])
    Bk = np.array([[Te],
                   [0.0]])
    Ck = np.array([[1.0, 0.0]])

    # noises std dev (estimated)
    gyroPitchRateStdDev = 0.02         # rad/s
    gyroPitchRateBiasStdDev = 0.00005  # rad/s
    acceleroPitchStdDev = 0.1          # rad
    biasRateGyro = 0.0                 # rad

    # covariance matrices
    Qk = Te * np.array([[gyroPitchRateStdDev**2, 0.0],
                        [0.0, gyroPitchRateBiasStdDev**2]])
    Rk = np.array([acceleroPitchStdDev**2])

    # initial state estimate and covariance
    x0 = np.array([[0.0], [-biasRateGyro]])
    P0 = np.array([[0.5, 0.0],
                   [0.0, 0.1]])

    # Kalman filter initialization
    pitchKF = kf.KalmanFilter(nx, nu, ny)
    pitchKF.setStateEquation(Ak, Bk)
    pitchKF.setCk(Ck)
    pitchKF.setQk(Qk)
    pitchKF.setRk(Rk)
    pitchKF.initFilter(x0, P0)

    # Data structures
    estimatedPitch = [x0[0, 0]]
    estimatedBias = [x0[1, 0]]
    computedPitchFromGyro = [0.0]
    computedPitchFromAcc = []
    pitchImu = []
    indicesK = [0]

    # Main loop
    for i in range(len(imuMes.time)):
        uk = np.array([[imuMes.gyrY[i]]])  # input: gyro Y

        pitchKF.predict(uk)

        # Measurement from accelerometer
        ax = imuMes.accX[i]
        az = imuMes.accZ[i]
        yk = np.array([[np.arctan2(-ax, az)]])
        computedPitchFromAcc.append(yk[0])

        pitchKF.update(yk)

        estimatedPitch.append(pitchKF.xk[0, 0])
        estimatedBias.append(pitchKF.xk[1, 0])
        pitchImu.append(math.radians(imuMes.pitchDeg[i]))
        indicesK.append(i + 1)

        pitchGyr = computedPitchFromGyro[-1] + Te * imuMes.gyrY[i]
        computedPitchFromGyro.append(pitchGyr)

    # Plotting
    fig1, graph1 = plt.subplots()
    graph1.plot(indicesK, estimatedPitch, color='r', label='Kalman Filter')
    graph1.plot(indicesK[1:], pitchImu, color='b', label='IMU reference')
    graph1.plot(indicesK, computedPitchFromGyro, color='k', linestyle='--', label='Gyro only')
    graph1.plot(indicesK[1:], computedPitchFromAcc, color='g', linestyle='--', label='Acc only')
    graph1.set_title('Pitch Angle Estimation')
    graph1.set_ylabel('Pitch (rad)')
    graph1.set_xlabel('Iteration')
    graph1.grid(True)
    graph1.legend()

    fig2, graph2 = plt.subplots()
    graph2.plot(indicesK, estimatedBias, color='m')
    graph2.set_title('Estimated Gyro Bias')
    graph2.set_ylabel('Bias (rad/s)')
    graph2.set_xlabel('Iteration')
    graph2.grid(True)

    plt.show()