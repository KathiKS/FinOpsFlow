
import pandas as pd

def detect_anomalies(file_path, threshold=30):
    df = pd.read_csv(file_path)

    required = ["service", "previous_cost", "current_cost"]
    if not all(col in df.columns for col in required):
        raise ValueError(f"CSV must contain: {required}")

    df["previous_cost"] = pd.to_numeric(df["previous_cost"], errors="coerce")
    df["current_cost"] = pd.to_numeric(df["current_cost"], errors="coerce")
    df = df.dropna(subset=["previous_cost", "current_cost"])

    df["cost_difference"] = df["current_cost"] - df["previous_cost"]

    df["change_percentage"] = (
        df["cost_difference"] /
        df["previous_cost"].replace(0, float("nan"))
    ) * 100

    df["change_percentage"] = df["change_percentage"].fillna(0)

    def classify(value):
        if value >= 100:
            return "CRITICAL"
        elif value >= 50:
            return "HIGH"
        elif value >= threshold:
            return "MEDIUM"
        return "NORMAL"

    df["severity"] = df["change_percentage"].apply(classify)

    anomalies = df[df["change_percentage"] >= threshold].copy()

    return anomalies.sort_values(
        by="change_percentage",
        ascending=False
    )

if __name__ == "__main__":
    try:
        result = detect_anomalies("cloud_costs.csv")

        if result.empty:
            print("No cost anomalies detected.")
        else:
            print("\nCLOUD COST ANOMALIES")
            print(result.to_string(index=False))

            result.to_csv("anomaly_report.csv", index=False)
            print("\nReport saved: anomaly_report.csv")

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")
