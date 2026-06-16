# ==========================================
# BOT NAME:        LeadVault Sanitizer
# BUSINESS GOAL:   Automatically clean messy lead exports (Shopify, scraped CSVs,
#                  raw CRM dumps) by removing duplicates, blank critical fields,
#                  and fixing inconsistent formatting & delivering a client-ready file.
# DEVELOPER:       Jyoti Adhikari
# REQUIREMENTS:    pandas
# ==========================================
import pandas as pd

# --- STEP 1: Load raw CSV into memory ---
# Reads the messy input file and builds a working DataFrame
data = pd.read_csv("raw_leads.csv")
print(f"[SANITIZER] Loaded raw file — {data.shape[0]} rows found")

# --- STEP 2: Fix email column (critical field) ---
# Drop any row missing an email or password that leads with no contact value
data = data.dropna(subset=["email", "password"])
print(f"[SANITIZER] After dropping blank emails/passwords — {data.shape[0]} rows remain")

# Standardize all emails to lowercase that prevents alice@gmail.com vs ALICE@GMAIL.COM duplicates
data["email"] = data["email"].str.lower()

# One account per email program keep the first occurrence, eliminate all repeat entries
data = data.drop_duplicates(subset=["email"], keep="first")
print(f"[SANITIZER] After removing duplicate emails — {data.shape[0]} rows remain")

# --- STEP 3: Fix username column ---
# Apply Title Case — converts mAnAn_99 → Manan_99 for professional presentation
data["username"] = data["username"].str.title()

# --- STEP 4: Fix password column ---
# Strip leading/trailing whitespace, invisible characters break authentication systems
data["password"] = data["password"].str.strip()

# --- STEP 5: Fix product_name column ---
# Strip spaces first, then apply Title Case: "  DATA SCRAPER  " → "Data Scraper"
data["product_name"] = data["product_name"].str.strip().str.title()

# --- STEP 6: Export cleaned file ---
# Delivers the sanitized, client-ready CSV, due to  index=False removes pandas row numbers
data.to_csv("cleaned_leads_report.csv", index=False)
print(f"[SANITIZER] cleaned_leads_report.csv exported — {data.shape[0]} clean rows delivered")
print("[SANITIZER] Job complete. File is client-ready.")