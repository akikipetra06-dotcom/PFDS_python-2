import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a CSV file from a given path and print its dimensions.

    Args:
        path: File path to the target CSV dataset.

    Returns:
        The loaded DataFrame, or None if loading fails.
    """
    try:
        data_file = pd.read_csv(path)
    except Exception as e:
        print(f"Error loading file: {e}")
        return None
    print(f"Loading dataset of dimensions {data_file.shape}")
    return data_file


def main():
    """Run basic tests for load."""
    try:
        print(load("life_expectancy_years.csv"))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
