from load_csv import load
import pandas as pd
import matplotlib.pyplot as plt


def parse_value(val):
    """Convert string numbers with 'k' suffix into floats."""
    if isinstance(val, str) and val.endswith("k"):
        return float(val[:-1]) * 1000
    return float(val)


def main():
    """Load GDP per capita and life expectancy data.

    Plots the 1900 projection of life expectancy vs. GDP per capita.
    """
    try:
        data_file = load(
            "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
        )
        data_file2 = load("life_expectancy_years.csv")
        if data_file is None or data_file2 is None:
            return
        merged = pd.merge(
            data_file[["country", "1900"]],
            data_file2[["country", "1900"]],
            on="country",
            suffixes=("_data_file", "_data_file2"),
        ).dropna()
        merged["1900_data_file"] = merged["1900_data_file"].apply(parse_value)
        plt.scatter(merged["1900_data_file"],
                    merged["1900_data_file2"], label="1900")
        plt.title("1900")
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.legend(loc="lower right")
        plt.xscale("log")
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        plt.yticks(range(20, 55, 5))
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
