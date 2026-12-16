from load_csv import load
import matplotlib.pyplot as plt


def main():
    """Load life expectancy data and plot Lebanon's curve over time."""
    try:
        data_file = load("life_expectancy_years.csv")
        if data_file is None:
            return
        leb_data = data_file[data_file["country"] == "Lebanon"]
        if leb_data.empty:
            return
        years = data_file.columns[1:].astype(int)
        life_expectancy = leb_data.drop(columns=["country"]).values.flatten()
        plt.plot(years, life_expectancy)
        plt.title("Lebanon Life expectancy Projections")
        plt.xlabel("Years")
        plt.ylabel("Life expectancy")
        plt.xticks(range(1800, 2101, 40))
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
