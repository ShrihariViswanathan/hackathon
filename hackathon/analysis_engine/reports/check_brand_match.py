# analysis_engine/reports/name_similarity.py

import re
from difflib import SequenceMatcher

def normalize_text(s: str):
    return re.sub(r'[^a-z0-9]', '', (s or "").lower())


def similarity_ratio(a: str, b: str):
    return SequenceMatcher(None, a, b).ratio() if a and b else 0.0


def check_brand_match(title: str, brand_list: list | None = None):
    """
    Compare the app title against known brand names and
    return the best match with similarity score.

    brand_list comes from your DB (models/brand.py)
    If None, fallback to default brand list.
    """

    # If no brand list passed, use fallback
    DEFAULT_BRANDS = [
        
    "phonepe", "paytm", "gpay", "google pay", "upi",
    "sbi", "icici", "hdfc", "axis bank",
    "amazon", "flipkart",
    "airtel", "jio", "freecharge",
    "pnb", "canara", "kotak",

    # --- Payments / Wallets / Fintech ---
    "bharatpe", "mobikwik", "cred", "razorpay", "paypal", "stripe", "square",
    "wise", "skrill", "revolut", "payoneer", "venmo", "cashapp",
    "zelle", "alipay", "wechat pay", "grabpay", "gcash", "paytm money",
    "navi", "policybazaar", "groww", "zerodha", "upstox", "coinbase",
    "robinhood", "etrade", "fidelity", "binance", "kucoin", "bybit",
    "okx", "kraken", "bitstamp", "wazirx", "coin dcx",

    # --- Indian Banks ---
    "bank of baroda", "union bank", "yes bank", "idbi bank", "idfc bank",
    "federal bank", "south indian bank", "karur vysya bank", "bandhan bank",
    "rbl bank", "indian bank", "indian overseas bank", "uco bank",
    "city union bank", "dcb bank", "au small finance bank", "equitas bank",

    # --- Global Banks ---
    "bank of america", "chase", "wells fargo", "capital one", "citi",
    "hsbc", "barclays", "natwest", "lloyds", "deutsche bank",
    "ing", "unicredit", "credit suisse", "ubs", "bnp paribas",
    "societe generale", "morgan stanley", "goldman sachs",

    # --- Telecom ---
    "vi", "t mobile", "verizon", "at&t", "boost mobile", "lyca", "mint mobile",
    "rogers", "bell", "telus", "o2", "vodafone", "orange", "telefonica",
    "do co mo", "sk telecom", "etisalat", "stc",

    # --- Ecommerce ---
    "myntra", "ajio", "snapdeal", "shopclues", "bigbasket", "blinkit",
    "dunzo", "jiomart", "nykaa", "meesho", "tatacliq", "olx", "ebay",
    "walmart", "target", "aliexpress", "jd", "shein", "etsy",
    "craigslist", "wayfair", "costco", "best buy",

    # --- Delivery / Food ---
    "swiggy", "zomato", "ubereats", "doordash", "grubhub", "postmates",
    "deliveroo", "foodpanda", "just eat", "talabat",

    # --- Travel / Hotels ---
    "makemytrip", "goibibo", "yatra", "ixigo", "agoda", "booking.com",
    "airbnb", "expedia", "kayak", "skyscanner", "tripadvisor",
    "oyo", "trivago", "redbus", "blablacar", "uber", "ola",

    # --- Tech Giants ---
    "google", "youtube", "gmail", "chrome", "android", "apple",
    "icloud", "itunes", "app store", "safari", "facebook", "instagram",
    "whatsapp", "meta", "snapchat", "telegram", "signal", "discord",
    "reddit", "pinterest", "tiktok", "netflix", "spotify",
    "prime video", "hotstar", "sonyliv", "zee5", "mx player",

    # --- Logistics / Courier ---
    "dhl", "fedex", "ups", "bluedart", "delhivery", "ekart",
    "shadowfax", "xpressbees", "usps", "hermes", "dpd", "canada post",

    # --- Insurance ---
    "lic", "hdfc ergo", "tata aig", "bajaj allianz", "icici lombard",
    "new india assurance", "oriental insurance", "max life", "kotak life",

    # --- Finance / EMI / Loans ---
    "bajaj finserv", "lendingkart", "kissht", "cashe", "moneytap",
    "slice", "onecard", "simpl", "lazy pay", "jeta",

    # --- Gaming Companies ---
    "supercell", "tencent", "garena", "riot games", "epic games",
    "activision", "ea sports", "rockstar games", "moonton",

    # --- Automobiles ---
    "tesla", "bmw", "mercedes", "audi", "toyota", "honda",
    "hyundai", "kia", "mahindra", "tata motors", "volvo",
    "nissan", "renault", "ford", "chevrolet", "fiat",

    # --- Airlines ---
    "indigo", "air india", "vistara", "spicejet", "go first",
    "emirates", "qatar airways", "lufthansa", "british airways",
    "air france", "klm", "delta", "american airlines",

    # --- Retail ---
    "reliance retail", "dmart", "pantaloons", "zara", "h&m",
    "decathlon", "ikea", "costco", "woolworths", "aldi",

    # --- Streaming / Music ---
    "gaana", "wynk", "jiosaavn", "soundcloud", "deezer",

    # --- Education / Learning ---
    "byju's", "unacademy", "vedantu", "coursera", "udemy",
    "edx", "khan academy", "skillshare", "duolingo", "brainly",

    # --- Health / Hospital Chains ---
    "apollo", "fortis", "manipal", "aster", "max healthcare",
    "1mg", "pharmeasy", "netmeds", "practo",

    # --- Crypto Exchanges (Global) ---
    "bitfinex", "bitmex", "huobi", "bittrex", "gate.io",

    # --- Additional Global Brands ---
    "starbucks", "mcdonalds", "kfc", "dominos", "pizzahut",
    "nike", "adidas", "puma", "reebok", "levi's",
    "hugo boss", "armani", "gucci", "lv", "prada",

    # --- Enterprise / SaaS ---
    "zoom", "slack", "salesforce", "aws", "digitalocean",
    "cloudflare", "atlassian", "notion", "asana", "hubspot",

    # --- More telecom & ISPs ---
    "spectrum", "xfinity", "comcast", "centurylink", "bt",
    "vodacom", "cellc", "telkom", "telenor",

    # --- More BFSI institutions ---
    "western union", "moneygram", "openhdfc", "citibank",
    "scb", "dbs", "uob", "ocbc",

    # --- Ride Sharing / Mobility ---
    "lyft", "grab", "didi", "bolt", "lime", "bird",

    # --- Additional Fintech / Credit Apps ---
    "kabbage", "sofi", "avant", "affirm", "klarna",
    "afterpay", "monzo", "starling bank", "atom bank",

    # --- Extra ecommerce ---
    "shopee", "lazada", "tokopedia", "rakuten", "newegg",


    ]

    brands = brand_list if brand_list else DEFAULT_BRANDS

    title_norm = normalize_text(title)
    best_brand = None
    best_score = 0.0

    for b in brands:
        score = similarity_ratio(title_norm, normalize_text(b))
        if score > best_score:
            best_score = score
            best_brand = b

    return {
        "available": True,
        "best_brand": best_brand,
        "best_brand_score": round(best_score, 3)
    }