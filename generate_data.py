# ==========================================
# GENERATOR: LeadVault Sanitizer — Dirty Data Factory
# PURPOSE: Manufacture a realistic messy CSV for sanitizer testing
# ==========================================

import pandas as pd
import random
import string

# --- STEP 1: Define clean base data pools ---
clean_emails = [
    "alice@gmail.com", "bob@yahoo.com", "carol@outlook.com",
    "dave@gmail.com", "eve@hotmail.com", "frank@gmail.com",
    "grace@yahoo.com", "henry@outlook.com", "iris@gmail.com",
    "jack@hotmail.com", "karen@gmail.com", "leo@yahoo.com"
]

clean_usernames = [
    "alice_wonder", "bobby123", "carol_c", "dave_99",
    "eve_smith", "frank_j", "grace_h", "henry_w",
    "iris_x", "jack_k", "karen_lee", "leo_m"
]

clean_passwords = [
    "Pass@1234", "Secure#99", "Hello$World", "Admin@2024",
    "Test#Pass1", "Welcome@1", "Strong#99", "Safe$2024",
    "Login@123", "Crypto#01", "Access$99", "Guard@2025"
]

clean_products = [
    "shopify starter", "leads pro", "email hunter",
    "crm suite", "data scraper", "analytics dash",
    "sales booster", "lead magnet", "inbox zero", "pipeline ai"
]

# --- STEP 2: Mess injection functions ---

def mess_email(email):
    """50% chance to inject one of 3 email mess types"""
    roll = random.random()
    if roll < 0.20:
        return ""                          # blank
    elif roll < 0.40:
        return email.upper()              # UPPERCASE
    elif roll < 0.50:
        return email                      # duplicate bait (handled at row level)
    return email                          # clean

def mess_username(username):
    """Random casing chaos"""
    if random.random() < 0.5:
        return "".join(
            c.upper() if random.random() < 0.5 else c.lower()
            for c in username
        )
    return username

def mess_password(password):
    """20% chance to blank out"""
    if random.random() < 0.20:
        return ""
    return password

def mess_product(product):
    """Mixed casing + leading/trailing spaces"""
    roll = random.random()
    if roll < 0.25:
        return "  " + product.upper() + "  "   # spaces + caps
    elif roll < 0.50:
        return product.title()                  # Title Case inconsistency
    return product

# --- STEP 3: Generate 55 rows (1:1 dirty ratio via mess functions) ---

rows = []
total_rows = 55

for i in range(total_rows):
    base_idx = i % len(clean_emails)

    # Every 8th row = forced full duplicate of row 0
    if i != 0 and i % 8 == 0:
        rows.append(rows[0].copy())
        continue

    email    = mess_email(clean_emails[base_idx])
    username = mess_username(clean_usernames[base_idx])
    password = mess_password(clean_passwords[base_idx])
    product  = mess_product(clean_products[base_idx % len(clean_products)])

    rows.append({
        "email":        email,
        "username":     username,
        "password":     password,
        "product_name": product
    })

# --- STEP 4: Build DataFrame and export ---
df = pd.DataFrame(rows)
df.to_csv("raw_leads.csv", index=False)

print(f"[GENERATOR] raw_leads.csv created — {len(df)} rows")
print(f"[GENERATOR] Blank emails injected:   {(df['email'] == '').sum()}")
print(f"[GENERATOR] Blank passwords injected: {(df['password'] == '').sum()}")
print(f"[GENERATOR] Duplicate rows present:   {df.duplicated().sum()}")
print("[GENERATOR] Dirty data factory complete. Run sanitizer.py next.")