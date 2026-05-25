import pandas as pd

def optimize_inventory():
    print("🚀 Running inventory optimization...")

    # -------------------------------
    # LOAD FORECAST DATA
    # -------------------------------
    try:
        df = pd.read_csv("data/processed/hybrid_forecast.csv")
        print("✅ Forecast data loaded")
    except Exception as e:
        print("❌ Error loading forecast:", e)
        return

    print(df.head())

    # -------------------------------
    # BASIC INVENTORY LOGIC
    # -------------------------------
    # Assume:
    # Lead time = 7 days
    # Safety stock = 20% of demand

    df['Reorder_Point'] = df['Final_Forecast'] * 7   # demand for next 7 days
    df['Safety_Stock'] = df['Final_Forecast'] * 0.2

    # Total recommended stock
    df['Recommended_Stock'] = df['Reorder_Point'] + df['Safety_Stock']

    # -------------------------------
    # SAVE OUTPUT
    # -------------------------------
    df.to_csv("data/processed/inventory_plan.csv", index=False)

    print("✅ Inventory plan saved!")

    print("\nSample Output:")
    print(df[['Date', 'Final_Forecast', 'Recommended_Stock']].head())

# -------------------------------
# RUN SCRIPT
# -------------------------------
if __name__ == "__main__":
    optimize_inventory()