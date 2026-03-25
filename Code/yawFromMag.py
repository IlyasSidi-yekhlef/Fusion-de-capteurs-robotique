# -*- coding: utf-8 -*-


import math
import numpy as np
import matplotlib.pyplot as plt
import ImuData as imud

def wrapToPi(a):
    return math.atan2(math.sin(a), math.cos(a))

if __name__ == '__main__':

    Te = 0.01
    fileName  = 'donneesIMUPetitsAngles.txt'
    delimiter = '\t'
    imuMes = imud.ImuData(fileName, delimiter, Te)

    # on supose que l'angle pitch et roulis sont deja estimé (on prend donc de imu)
    phi   = np.radians(imuMes.rollDeg)
    theta = np.radians(imuMes.pitchDeg)

    yaw_simple = []
    yaw_tilt = []

    for i in range(len(imuMes.time)):
        mx, my, mz = imuMes.magX[i], imuMes.magY[i], imuMes.magZ[i]

        psi_simple = math.atan2(-my, mx)
        yaw_simple.append(psi_simple)

        cphi  = math.cos(phi[i])
        sphi  = math.sin(phi[i])
        ctheta= math.cos(theta[i])
        stheta= math.sin(theta[i])

        mx_c = mx * ctheta + mz * stheta
        my_c = mx * sphi * stheta + my * cphi - mz * sphi * ctheta

        psi = math.atan2(-my_c, mx_c)
        yaw_tilt.append(psi)

    yaw_tilt = np.array(yaw_tilt)
    yaw_simple = np.array(yaw_simple)
    yaw_ref = np.radians(imuMes.yawDeg)


    def wrap_to_pi(a):
        return (a + np.pi) % (2 * np.pi) - np.pi

    yaw_tilt_corr = wrap_to_pi(yaw_tilt - yaw_tilt[0] + yaw_ref[0])
    yaw_simple_corr = wrap_to_pi(yaw_simple - yaw_simple[0] + yaw_ref[0])

    t = imuMes.time
    plt.figure()
    plt.plot(t, yaw_tilt_corr,   label='yaw mag (tilt compensé)', color='r')
    plt.plot(t, yaw_simple_corr, label='yaw mag (sans tilt)',   color='g', linestyle='--')
    plt.plot(t, yaw_ref,    label='yaw imu (ref)',             color='b', alpha=0.5)
    plt.grid(True)
    plt.xlabel('time (s)')
    plt.ylabel('yaw (rad)')
    plt.legend()
    plt.title('Yaw estimé')
    plt.show()