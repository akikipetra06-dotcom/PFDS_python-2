from load_csv import load
import matplotlib.pyplot as plt


def parse_population(value: str | float | int) -> float:
    """Convert population string with M, k, or B suffix to a float."""
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    if text.endswith("B"):
        return float(text[:-1]) * 1e9
    if text.endswith("M"):
        return float(text[:-1]) * 1e6
    if text.endswith("k"):
        return float(text[:-1]) * 1e3
    return float(text)


def main():
    """Load total population data and plot Lebanon vs. France (1800-2050)."""
    try:
        data_file = load("population_total.csv")
        if data_file is None:
            return
        year_cols = [col for col in data_file.columns[1:] if int(col) <= 2050]
        years = [int(col) for col in year_cols]
        leb_data = data_file[data_file["country"] == "Lebanon"][year_cols]
        fra_data = data_file[data_file["country"] == "France"][year_cols]
        if leb_data.empty or fra_data.empty:
            return
        population_leb = [
            parse_population(val) for val in leb_data.values.flatten()
        ]
        population_fra = [
            parse_population(val) for val in fra_data.values.flatten()
        ]
        plt.plot(years, population_leb, label="Lebanon")
        plt.plot(years, population_fra, label="France")
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.xticks(range(1800, 2051, 40))
        plt.yticks([20e6, 40e6, 60e6], ["20M", "40M", "60M"])
        plt.legend(loc="lower right")
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
