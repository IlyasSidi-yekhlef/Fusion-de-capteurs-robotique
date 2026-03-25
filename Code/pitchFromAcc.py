# -*- coding: utf-8 -*-
"""
Pitch estimation from accelerometers' measurements

(c) S. Bertrand
"""


import math
import numpy as np
import matplotlib.pyplot as plt
import ImuData as imud



if __name__=='__main__':

    # sampling period (s)
    Te = 0.01  # Exemple : 100 Hz
    
    # read data file
    fileName = 'donneesIMUAuRepos.txt'
    #fileName = 'donneesIMUPetitsAngles.txt'
    delimiter = '\t'
    imuMes = imud.ImuData(fileName, delimiter, Te)


    # init data structures for simulation
    computedPitchFromAcc = []
    pitchImu = []
    indicesK = [0]


    # main loop to parse data from IMU
    for i in range(0, len(imuMes.time)):

        # compute pitch from acc measurements
        ax = imuMes.accX[i]
        ay = imuMes.accY[i]
        az = imuMes.accZ[i]
        pitchAcc = np.arctan2(-ax, az)

               
                
        # save to data structures used for simulation
        computedPitchFromAcc.append(pitchAcc)    
        indicesK.append(i+1)    
        pitchImu.append( math.radians(  imuMes.pitchDeg[i] ) )

    mean_pitch = np.mean(computedPitchFromAcc)
    var_pitch = np.var(computedPitchFromAcc)

    print("Moyenne de thetaAcc (au repos) :", mean_pitch)
    print("Variance estimée du bruit de mesure w_theta (sigma_thetaAcc^2) :", var_pitch)

    plt.figure(1)
    plt.plot(indicesK[1:len(indicesK)], computedPitchFromAcc, color='g')
    plt.plot(indicesK[1:len(indicesK)], pitchImu, color='b')
    plt.ylabel('Estimated pitch (rad)')  
    plt.xlabel('Iteration')
    plt.title('Green: computed from Acceleros, Blue: from IMU filter')
    plt.grid(True)
    plt.show()
