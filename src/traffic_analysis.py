import pandas as pd
import matplotlib.pyplot as plt


def load_data():
    """
    Load traffic dataset
    """
    data = pd.read_excel("data/traffic_data.xlsx")
    return data


def total_vehicles(data):
    """
    Calculate total vehicles per hour
    """
    data["Total_Vehicles"] = (
        data["Cars"] +
        data["Buses"] +
        data["Trucks"] +
        data["Motorcycles"]
    )
    return data


def peak_hour(data):
    """
    Find peak traffic hour
    """
    peak = data.loc[data["Total_Vehicles"].idxmax()]
    return peak


def vehicle_distribution(data):
    """
    Calculate vehicle type totals
    """
    totals = data[["Cars","Buses","Trucks","Motorcycles"]].sum()
    return totals


def plot_hourly_traffic(data):

    plt.figure(figsize=(8,5))

    plt.plot(data["Hour"], data["Total_Vehicles"], marker="o")

    plt.title("Hourly Traffic Volume")
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Vehicles")

    plt.grid(True)

    plt.savefig("outputs/hourly_traffic.png")

    plt.show()


def plot_vehicle_distribution(totals):

    plt.figure(figsize=(8,5))

    totals.plot(kind="bar")

    plt.title("Vehicle Type Distribution")
    plt.xlabel("Vehicle Type")
    plt.ylabel("Total Count")

    plt.grid(True)

    plt.savefig("outputs/vehicle_distribution.png")

    plt.show()


def main():

    data = load_data()

    data = total_vehicles(data)

    print("\nDataset Preview\n")
    print(data.head())

    peak = peak_hour(data)

    print("\nPeak Traffic Hour\n")
    print(peak[["Hour","Total_Vehicles"]])

    totals = vehicle_distribution(data)

    print("\nVehicle Distribution\n")
    print(totals)

    plot_hourly_traffic(data)
    plot_vehicle_distribution(totals)


if __name__ == "__main__":
    main()