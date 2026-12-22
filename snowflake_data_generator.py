
import csv
import json
import random
import os
from datetime import datetime, timedelta

random.seed(42)

BASE_PATH = "trade_lifecycle_project"

FOLDERS = [
    "trade_events",
    "client_reference",
    "product_master",
    "counterparty_reference",
    "fx_rates"
]

for folder in FOLDERS:
    os.makedirs(f"{BASE_PATH}/{folder}", exist_ok=True)


def write_csv(filename, rows, headers):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def write_jsonl(filename, rows):
    with open(filename, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")


# ------------------------------------------------
# 1. CLIENT REFERENCE
# ------------------------------------------------

clients = []

countries = ["US", "UK", "IN", "SG", "DE"]
risk_ratings = ["LOW", "MEDIUM", "HIGH"]

for i in range(1, 101):
    clients.append({
        "client_id": f"CL{1000+i}",
        "client_name": f"Client_{i}",
        "country": random.choice(countries),
        "risk_rating": random.choice(risk_ratings),
        "client_type": random.choice(["INSTITUTIONAL", "CORPORATE"]),
        "created_date": "2025-01-01",
        "updated_at": "2026-12-20 10:00:00"
    })

# Introduce duplicate and missing data
clients.append(clients[0].copy())
clients[5]["risk_rating"] = ""

write_csv(
    f"{BASE_PATH}/client_reference/client_reference.csv",
    clients,
    list(clients[0].keys())
)


# ------------------------------------------------
# 2. PRODUCT MASTER
# ------------------------------------------------

products = []

for i in range(1, 21):
    products.append({
        "product_id": f"PRD{100+i}",
        "product_name": f"Financial_Product_{i}",
        "product_type": random.choice(
            ["SWAP", "OPTION", "FUTURE", "BOND"]
        ),
        "asset_class": random.choice(
            ["EQUITY", "FIXED_INCOME", "DERIVATIVE"]
        ),
        "currency": random.choice(["USD", "EUR", "GBP"]),
        "active_flag": "Y",
        "updated_at": "2026-12-20 10:00:00"
    })

products.append(products[0].copy())

write_csv(
    f"{BASE_PATH}/product_master/product_master.csv",
    products,
    list(products[0].keys())
)


# ------------------------------------------------
# 3. COUNTERPARTY REFERENCE - JSON
# ------------------------------------------------

counterparties = []

for i in range(1, 31):
    counterparties.append({
        "counterparty_id": f"CP{1000+i}",
        "counterparty_name": f"Bank_{i}",
        "country": random.choice(countries),
        "bank_details": {
            "swift_code": f"BANK{i:04d}US",
            "account_number": f"ACC{100000+i}"
        },
        "status": "ACTIVE",
        "updated_at": "2026-12-20T10:00:00"
    })

counterparties.append(counterparties[0].copy())

write_jsonl(
    f"{BASE_PATH}/counterparty_reference/counterparty_reference.jsonl",
    counterparties
)


# ------------------------------------------------
# 4. FX RATES
# ------------------------------------------------

fx_rates = []

currency_pairs = [
    ("USD", "INR"),
    ("USD", "EUR"),
    ("USD", "GBP"),
    ("EUR", "INR"),
    ("GBP", "INR")
]

for day in range(1, 8):
    effective_date = (
        datetime(2026, 12, 14) + timedelta(days=day)
    ).strftime("%Y-%m-%d")

    for idx, (source, target) in enumerate(currency_pairs):
        fx_rates.append({
            "rate_id": f"FX{day}{idx+1:03d}",
            "from_currency": source,
            "to_currency": target,
            "exchange_rate": round(random.uniform(0.8, 95), 4),
            "effective_date": effective_date,
            "updated_at": effective_date + " 10:00:00"
        })

write_csv(
    f"{BASE_PATH}/fx_rates/fx_rates.csv",
    fx_rates,
    list(fx_rates[0].keys())
)


# ------------------------------------------------
# 5. TRADE EVENTS - CSV
# ------------------------------------------------

trades = []
statuses = ["NEW", "VALIDATED", "FAILED", "COMPLETED"]

for i in range(1, 1001):
    trades.append({
        "trade_id": f"TRD{100000+i}",
        "client_id": f"CL{random.randint(1001, 1100)}",
        "product_id": f"PRD{random.randint(101, 120)}",
        "counterparty_id": f"CP{random.randint(1001, 1030)}",
        "trade_date": (
            datetime(2026, 12, 1) +
            timedelta(days=random.randint(0, 19))
        ).strftime("%Y-%m-%d"),
        "trade_status": random.choice(statuses),
        "quantity": random.randint(1, 1000),
        "price": round(random.uniform(10, 5000), 2),
        "currency": random.choice(["USD", "EUR", "GBP"]),
        "last_updated": (
            datetime(2026, 12, 20, 10, 0) +
            timedelta(minutes=i)
        ).strftime("%Y-%m-%d %H:%M:%S")
    })

# Introduce data quality issues
trades[10]["client_id"] = ""
trades[20]["quantity"] = -100
trades[30]["trade_status"] = "UNKNOWN"
trades[40]["product_id"] = "PRD999"

# Duplicate record with a newer update timestamp
duplicate = trades[0].copy()
duplicate["price"] = 275.50
duplicate["last_updated"] = "2026-12-21 12:00:00"
trades.append(duplicate)

write_csv(
    f"{BASE_PATH}/trade_events/trade_events.csv",
    trades,
    list(trades[0].keys())
)


# ------------------------------------------------
# 6. TRADE EVENT PAYLOAD - NESTED JSON
# ------------------------------------------------

trade_payloads = []

for i in range(1, 101):
    trade_id = f"TRD{100000+i}"

    trade_payloads.append({
        "event_id": f"EVT{200000+i}",
        "trade_id": trade_id,
        "event_type": random.choice([
            "TRADE_CREATED",
            "TRADE_VALIDATED",
            "TRADE_SETTLED"
        ]),
        "event_timestamp": "2026-12-20T10:30:00",
        "source_system": "TRADE_PLATFORM",
        "trade_details": {
            "quantity": random.randint(1, 1000),
            "price": round(random.uniform(10, 5000), 2),
            "currency": random.choice(["USD", "EUR", "GBP"])
        },
        "status_history": [
            {"status": "NEW"},
            {"status": "VALIDATED"}
        ]
    })

write_jsonl(
    f"{BASE_PATH}/trade_events/trade_event_payload.jsonl",
    trade_payloads
)


print("Raw source files generated successfully.")

for root, dirs, files in os.walk(BASE_PATH):
    for filename in files:
        print(os.path.join(root, filename))
