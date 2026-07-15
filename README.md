
# E-Commerce Data Cleaning Pipeline

A robust, lightweight Python data preparation script powered by **Pandas** to clean, standardize, and format raw e-commerce transaction history datasets.

## 📌 Features

* **Null Value Handling:** Automatically replaces empty fields in non-critical tracking columns (`CouponCode`, `TrackingNumber`, `ReferralSource`) with clean default string markers like `'NONE'` or `'Unknown'`.
* **Deduplication:** Identifies and safely drops duplicate entries based on the primary key column (`OrderID`).
* **String Standardization:** Trims invisible trailing/leading whitespaces and automatically corrects the formatting casing across categories (`Product`, `PaymentMethod`, `OrderStatus`).
* **Mathematical Verification:** Audits and recalculates the `TotalPrice` column based on the ground truth variables ($TotalPrice = Quantity \times UnitPrice$) to eliminate legacy rounding or entry errors.

---

## 🛠️ Requirements & Installation

Before running the pipeline, ensure you have Python installed along with the required third-party data science packages.

1. **Clone or create a folder** for this project on your system.
2. Open your terminal or command prompt and run the following command to install the required libraries:

```bash
pip install pandas openpyxl

```

---

## 📂 Project Structure

Organize your script and dataset inside the same directory structure as shown below:

```text
Data_Cleaning/
│
├── Dataset for Data Analytics.xlsx  # Your raw input Excel file
├── clean_data.py                    # The execution Python script
└── README.md                        # Documentation (This file)

```

---

## 🚀 How To Run

1. Place your raw Excel dataset into the root directory of the project and ensure it is named exactly `Dataset for Data Analytics.xlsx`.
2. Open your terminal or command prompt and navigate (`cd`) to your project directory:

```bash
cd path/to/your/Data_Cleaning

```

3. Execute the Python cleaning script:

```bash
python clean_data.py

```

4. A brand new, fully polished file named **`Cleaned_ECommerce_Orders.csv`** will instantly generate right inside your folder, ready for import into Tableau, Power BI, or Google Sheets!
