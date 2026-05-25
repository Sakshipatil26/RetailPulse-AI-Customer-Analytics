import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ks_2samp
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


def check_drift():
    print("🚀 Checking data drift...")

    # -------------------------------
    # Load Data safely
    # -------------------------------
    file_path = BASE_DIR / "data/processed/labeled_customers.csv"
    df = pd.read_csv(file_path)

    # -------------------------------
    # REALISTIC DRIFT SIMULATION
    # (time-based split if possible)
    # -------------------------------
    if len(df) < 10:
        print("❌ Not enough data for drift check")
        return

    split_idx = int(len(df) * 0.7)

    old_data = df.iloc[:split_idx]
    new_data = df.iloc[split_idx:]

    # -------------------------------
    # KS TEST (Monetary feature)
    # -------------------------------
    stat, p_value = ks_2samp(
        old_data["Monetary"],
        new_data["Monetary"]
    )

    print(f"KS Statistic: {stat:.4f}")
    print(f"p-value: {p_value:.4f}")

    if p_value < 0.05:
        print("⚠ Drift detected!")
    else:
        print("✅ No significant drift")

    # -------------------------------
    # Visualization (SAFE MODE)
    # -------------------------------
    plt.figure(figsize=(8, 5))
    plt.hist(old_data["Monetary"], alpha=0.5, label="Old")
    plt.hist(new_data["Monetary"], alpha=0.5, label="New")
    plt.legend()
    plt.title("Data Drift - Monetary Distribution")

   

    # X-axis:** Monetary values (customer spending amounts)
    #Y-axis:** Frequency of occurrence (how many customers fall into each monetary range)


    # Save instead of show (production safe)
    output_path = BASE_DIR / "reports/data_drift.png"
    plt.savefig(output_path)
    print(f"📊 Drift plot saved at: {output_path}")

    plt.close()


if __name__ == "__main__":
    check_drift()