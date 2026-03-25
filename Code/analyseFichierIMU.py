import matplotlib.pyplot as plt
from ImuData import ImuData
import numpy as np

def main():


    imu_data = ImuData("donneesIMUAuRepos.txt", "\t", 0.01)  # Te = 1 / 100Hz = 0.01s

    plt.close('all')

    imu_data.plotAcc()
    imu_data.plotGyr()
    imu_data.plotMag()
    imu_data.plotEulerAngles()

    plt.show()

    def analyse_stats_capteurs(imu_data):
        print("\n--- Analyse des mesures accélérométriques ---")
        print(
            f"Acc X : moy = {np.mean(imu_data.accX):.6f}, écart-type = {np.std(imu_data.accX):.6f}, variance = {np.var(imu_data.accX):.6f}")
        print(
            f"Acc Y : moy = {np.mean(imu_data.accY):.6f}, écart-type = {np.std(imu_data.accY):.6f}, variance = {np.var(imu_data.accY):.6f}")
        print(
            f"Acc Z : moy = {np.mean(imu_data.accZ):.6f}, écart-type = {np.std(imu_data.accZ):.6f}, variance = {np.var(imu_data.accZ):.6f}")

        print("\n--- Analyse des mesures gyroscopiques ---")
        print(
            f"Gyr X : moy = {np.mean(imu_data.gyrX):.6f}, écart-type = {np.std(imu_data.gyrX):.6f}, variance = {np.var(imu_data.gyrX):.6f}")
        print(
            f"Gyr Y : moy = {np.mean(imu_data.gyrY):.6f}, écart-type = {np.std(imu_data.gyrY):.6f}, variance = {np.var(imu_data.gyrY):.6f}")
        print(
            f"Gyr Z : moy = {np.mean(imu_data.gyrZ):.6f}, écart-type = {np.std(imu_data.gyrZ):.6f}, variance = {np.var(imu_data.gyrZ):.6f}")

    analyse_stats_capteurs(imu_data)

if __name__ == "__main__":

    main()