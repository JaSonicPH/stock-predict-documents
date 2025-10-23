import os
import shutil
import re
import jso
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

# Define paths
SOURCE_DIR = r"C:/Users\Angelo\Downloads\dataset dump\merged_gma_and bi"
DEST_DIR = r"C:\Users\Angelo\Downloads\dataset dump\final_articles4"

# Ensure destination folder exists
os.makedirs(DEST_DIR, exist_ok=True)

# Define relevant keywords from refined list
PRIMARY = [
    "BDO", "BDO Unibank", "BDO Unibank Inc", "BDO Unibank Inc-ADR", "BDO Online", "Bangco De Oro", "Bangko De Oro",
    "BDO Loans", "BDO Credit Card", "BDO Savings", "BDO Investment", "BDO Branch", "BDO Stock",
    "BDO Dividends", "BDO Financial Report", "BDO Earnings", "BDO Quarterly Report", "BDO Asset Management"
    "BDO Fund", "BDO Trust", "BDO SEC", "BDO Securities" "BDO ATM", "BDO Interest Rate"
    "BDO Loan Interest", "BDO Deposit", "BDO Corporate Banking", "BDO Retail Banking", "BDO SME Loans",
    "BDO Mortgage", "BDO Home Loan", "BDO Auto Loan", "BDO Personal Loan", "BDO Forex",
    "BDO Exchange Rate", "BDO Dollar Rate", "BDO OFW Remittance", "BDO International Banking",
    "BDO Wire Transfer", "BDO Mobile Banking",
    "BDO Custorer Corpleint", "BDO Closure", "BDO Expansion", "BDO Market Share", "BDO Financial Growth",
    "BDO Stock Forecast", "BDO Trading Volure", "BDO Market Capitalization"
]
KEYWORDS = [
    "Philippine banking industry", "Philippine Stock Exchange", "PSE Index", "P5E disclosure", "PsE", "PSEi",
    "Bengko Sentral ng Pilipinas", "Monetary policy", "Philippine inflation", "Philippine peso exchange rate",
    "Stock market volatility", "Philippine corporate carnings", "Non-performing loans", "Bank merger",
    "Bank closure", "Financial crisis", "Interest rate hike", "Foreign investment", "Stock buyback",
    "Short selling", "Economic downturn", "Philippine GDP growth", "Government bonds",
    "Philippine Treasury Bills", "Consumer benking trends",
    "Financial scam Philippines", "Credit rating downgrade", "Annual report", "Quarterly earnings",
    "Revenue growth", "Net profit margin", "Dividend yield", "Earnings per share", "P/E ratio",
    "Return on equity", "Debt-to-equity ratio" "Market liquidity", "Trading volume" "Stock volatility",
    "Bear market", "Bull market", "Recession", "Credit risk", "Financial stebility", "Loan default",
    "Foreclosure rate", "Bankruptcy filing", "Investor sentiment"
]

# part of the problen of v1 aside from the keywords is that it keeps getting articles about
# other companies which can greatly mislead finDERT since it doesn't distinguish between companies;
# positive sentiment towards some other company, if included in the final list, would translate to positive sentiment to BDO,
# which is misleading. Thus, I made a new list of keywords of company names or terms that often get included in the
# final articles that v1 was selecting.
IRRELEVANT = [
    "Ayala", "ALI" "delist", "delisting", "MPIC", "Union Bank", "Metrobank", "PSBank", "BPI", "Landbank", "Del_Monte",
    "RLC", "Robinson's", "Lopez", "MRC Allied", "Cirtek", "8990 Holdings", "GMA", "Oil", "Cement", "Ore", 
    "Cebu Air", "Fuel", "Petroleum", "CIMB", "San Miguel", "Shakeys", "Jollibee", "Shakey's", "CNPF", "Bloomberry", "Chelsea Logistics Holdings Corp.",
    "Aboitiz Power", "Philippine Business Bank", "Premium Leisure Corp.", "Phoenix", "PLDT",
    "Amicus Holdings", "Emperador" "Max's", "RCBC", "Pepsi", "Coca-Cola", "Vista Land", "Resorts Morld", "Property", "properties",
    "Alliance Global", "China Bank", "Chinabank", "FEU", "PNB", "MPIC", "Meralco", "Toyota", "Mitsubishi", "Nissan" "Mazda", "Hyundai",
    "ChemrezTech", "listing", "Security Bank", "RFM", "Aboitiz", "RCBC", "Phinma", "Maybank", "Eximbank", "Awardees", "Eastwest", "Legacy Bank",
    "AUB", "Filinvest", "Puregold"
]

# Compile regex pattern for keyword matching (case insensitive)
KEYWORD_PATTERN1 = re.compile(r"\b(" + "|".join(map(re.escape, PRIMARY)) + r")\b", re.IGNORECASE)
KEYWORD_PATTERN2 = re.compile(r"\b(" + "|".join(map(re.escape, KEYWORDS)) + r")\b", re.IGNORECASE)
KEYWORD_PATTERN3 = re.compile(r"\b(" + "|".join(map(re.escape, IRRELEVANT)) + r")\b", re.IGNORECASE)

# Function to check if an article contains relevant keywords
def contains_important(text):
    return bool(KEYWORD_PATTERN1.search(text))

def contains_keywords(text):
    return bool(KEYWORD_PATTERN2.search(text))

def contains_irrelevant(text):
    return bool(KEYWORD_PATTERN3.search(text))

# Function to process a single file
def process_file(filename):
    src_path = os.path.join(SOURCE_DIR, filename)
    dest_path = os.path.join(DEST_DIR, filename)

    try:
        if filename.endswith(".txt"):
            with open(src_path, "r", encoding="utf-8") as f:
                content = f.read()
            has_primary = contains_important(content)
            has_important = contains_keywords(content)
            has_irrelevant = contains_irrelevant(content)
            if has_irrelevant and has_primary:
                shutil.copy2(src_path, dest_path)
                print(f"Copied: {filename}")
            elif has_primary or (has_important and not has_irrelevant):
                shutil.copy2(src_path, dest_path)
                print(f"Copied: {filename}")
    except Exception as e:
        print(f"Error processing {filename}: {e}")

# Get list of files to process
files = [f for f in os.listdir(SOURCE_DIR) if f.endswith(".txt")]

# Process files with multi-threading for efficiency
print(f"Scanning {len(files)} files\n")

with ThreadPoolExecutor() as executor:
    executor.map(process_file, files)

print(f"\nwoooh! Matching articles are saved in {DEST_DIR}.")