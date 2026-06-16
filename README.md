

# 🧹 LeadVault Sanitizer

**Developer:** Jyoti Adhikari

### 🎯 Business Goal

Raw data exports from CRMs, Shopify, or web scrapers are rarely ready for immediate client use. They are often plagued with duplicate entries, missing critical fields, and inconsistent formatting. I developed the LeadVault Sanitizer to automatically ingest messy CSV files and output a pristine, client-ready database. This script ensures data integrity by stripping invalid rows, enforcing strict deduplication rules on primary contacts, and standardizing text formatting across the board.

---

### 🛠️ Tech Stack & Reliability

**Python:** Core automation logic.
* **Pandas:** Utilized for high-performance, in-memory data manipulation. Pandas allows the script to efficiently process massive lead lists (thousands or millions of rows) in seconds, far outperforming standard Excel operations.

---

### 🚀 How to Run

**1. Install Dependencies:**
Ensure you have Python installed, then run the following command to grab the required data analysis library:

```bash
pip install pandas

```

**2. Prepare Your Data:**
Place your messy data export into the project root directory and ensure it is named `raw_leads.csv`.

**3. Execute the Sanitizer:**
Open your terminal and run the main script:

```bash
python sanitizer.py

```

---

### 📊 Expected Output

When executed, the script will process the data entirely in the background and print a step-by-step audit log to your terminal.

The sanitizer automatically performs the following:

* **Critical Field Validation:** Drops any row missing an email or password.
* **Strict Deduplication:** Standardizes all emails to lowercase to prevent case-sensitive duplicates (e.g., Alice@... vs alice@...), then eliminates all repeat entries.
* **Formatting Standardization:** Strips invisible whitespace from passwords to prevent authentication errors and applies clean Title Case to usernames and product names.
* **Export:** Generates a fresh, formatted file named `cleaned_leads_report.csv` directly into your folder, completely stripped of messy index numbers and ready for client delivery.
---