import csv
from datetime import datetime
import os

def calculate_gold_price(
    rate_24k_per_10g,
    gross_weight_g,
    stone_weight_g=0.0,
    purity_karat=22,
    making_type="pct",
    making_value=10.0,
    old_gold_value=0.0,
    gst_pct=3.0
):
    purity_factors = {24: 1.0, 22: 0.916, 18: 0.750, 14: 0.585}
    if purity_karat not in purity_factors:
        raise ValueError("Unsupported purity. Choose from 24, 22, 18, or 14.")

    net_weight_g = max(0.0, gross_weight_g - stone_weight_g)
    rate_per_gram = (rate_24k_per_10g / 10) * purity_factors[purity_karat]
    base_gold_value = rate_per_gram * net_weight_g

    if making_type == "flat":
        making_charges = making_value * net_weight_g
    else:
        making_charges = base_gold_value * (making_value / 100)

    subtotal = base_gold_value + making_charges
    gst_amount = subtotal * (gst_pct / 100)
    gross_total = subtotal + gst_amount
    net_payable = max(0.0, gross_total - old_gold_value)

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "purity": f"{purity_karat}K",
        "rate_per_gram": round(rate_per_gram, 2),
        "gross_weight_g": round(gross_weight_g, 3),
        "stone_weight_g": round(stone_weight_g, 3),
        "net_weight_g": round(net_weight_g, 3),
        "base_gold_value": round(base_gold_value, 2),
        "making_charges": round(making_charges, 2),
        "gst_amount": round(gst_amount, 2),
        "gross_total": round(gross_total, 2),
        "old_gold_exchange": round(old_gold_value, 2),
        "net_payable": round(net_payable, 2)
    }

def export_to_csv(record, filename="gold_estimates.csv"):
    file_exists = os.path.isfile(filename)
    with open(filename, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=record.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)

if __name__ == "__main__":
    print("=== Gold Purity & Price Calculator ===")
    rate_24k = float(input("24K Gold Rate (per 10g in ₹): "))
    gross_wt = float(input("Gross Weight (grams): "))
    stone_wt = float(input("Stone/Bead Weight to deduct (grams, 0 if none): "))
    karat = int(input("Purity (24 / 22 / 18 / 14): "))

    m_type = input("Making Charges Type ('pct' for % or 'flat' for ₹/gram): ").strip().lower()
    m_val = float(input("Making Charges Value (% or ₹/gram): "))
    old_gold = float(input("Old Gold Exchange Deduction (₹, 0 if none): "))

    result = calculate_gold_price(
        rate_24k_per_10g=rate_24k,
        gross_weight_g=gross_wt,
        stone_weight_g=stone_wt,
        purity_karat=karat,
        making_type=m_type,
        making_value=m_val,
        old_gold_value=old_gold
    )

    print("\n--- Estimate Breakdown ---")
    for k, v in result.items():
        if k == "timestamp":
            continue
        label = k.replace("_", " ").title()
        prefix = "₹" if any(x in k for x in ["rate", "value", "charges", "amount", "total", "exchange", "payable"]) else ""
        print(f"{label}: {prefix}{v}")

    export_to_csv(result)
    print("\nSaved estimate to 'gold_estimates.csv'.")
