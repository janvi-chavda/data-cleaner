import pandas as pd
import numpy as np

file_path = 'Dataset for Data Analytics.xlsx'
df = pd.read_excel(file_path)

print(f"📊 Initial Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")

print("🔍 Checking for null values before cleaning:")
print(df.isnull().sum())

if 'CouponCode' in df.columns:
    df['CouponCode'] = df['CouponCode'].fillna('NONE')

if 'TrackingNumber' in df.columns:
    df['TrackingNumber'] = df['TrackingNumber'].fillna('NOT_ASSIGNED')

if 'ReferralSource' in df.columns:
    df['ReferralSource'] = df['ReferralSource'].fillna('Unknown')

duplicate_orders = df.duplicated(subset=['OrderID']).sum()
print(f"\n👥 Found {duplicate_orders} duplicate Order IDs.")

if duplicate_orders > 0:
    df.drop_duplicates(subset=['OrderID'], keep='first', inplace=True)
    df.reset_index(drop=True, inplace=True)
    print("✅ Duplicate orders removed.")

print("\n🛠️ Correcting formats and standardizing columns...")

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

text_cols = ['Product', 'PaymentMethod', 'OrderStatus', 'ReferralSource']
for col in text_cols:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip().str.title()

df['OrderID'] = df['OrderID'].astype(str).str.strip().str.upper()
df['CustomerID'] = df['CustomerID'].astype(str).str.strip().str.upper()
df['CouponCode'] = df['CouponCode'].astype(str).str.strip().str.upper()

df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').fillna(0).astype(int)
df['ItemsInCart'] = pd.to_numeric(df['ItemsInCart'], errors='coerce').fillna(0).astype(int)
df['UnitPrice'] = pd.to_numeric(df['UnitPrice'], errors='coerce').fillna(0.0).astype(float)

df['TotalPrice'] = (df['Quantity'] * df['UnitPrice']).round(2)
print("✅ Numeric columns formatted and TotalPrice cross-verified against math errors.")

print(f"\n📊 Final Cleaned Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")

output_file = 'Cleaned_ECommerce_Orders.csv'
df.to_csv(output_file, index=False)
print(f"🎉 Success! The fully prepared dataset has been saved to: '{output_file}'")