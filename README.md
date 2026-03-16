# 🤖 Zepto Sales Bot — Telegram Bot

A Telegram bot built as part of the **Zepto Business Analyst Take-Home Assignment**.  
The bot retrieves and returns key business insights from a Tamil Nadu retail sales dataset (9,994 transactions, 2015–2018).

---

## 🚀 Live Bot

👉 **[Click to open the bot on Telegram](https://t.me/ZeptoAmitSalesBot)**

---

## 📊 Assignment Deliverables

| Deliverable | Link |
|-------------|------|
| 🤖 Telegram Bot | [t.me/ZeptoAmitSalesBot](https://t.me/ZeptoAmitSalesBot) |
| 📈 Looker Studio Dashboard | [View Dashboard](https://lookerstudio.google.com/reporting/5ebd01bb-44d7-4df2-8656-bd78aa410c92) |
| 📋 Google Sheet | [Amit_Zepto_BA](https://docs.google.com/spreadsheets/d/1z_M13JpNUmKJ1T9r_Oh0Ye6g3sFo-aXsPSG8tkcY7LY/edit?usp=sharing) |

---

## 🛠️ Tech Stack

- **Language:** Python 3.11
- **Library:** python-telegram-bot
- **Data Analysis:** pandas (used to compute metrics from dataset)
- **Deployment:** Railway (24/7 cloud hosting)
- **Data Source:** Google Sheets → Looker Studio

---

## 💬 Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message and full command menu |
| `/summary` | Overall dataset summary (orders, sales, profit, discount) |
| `/sales` | Total sales and breakdown by category |
| `/profit` | Total profit and breakdown by region |
| `/category` | Sales by all 7 product categories |
| `/subcategory` | Top 5 sub-categories by profit |
| `/cities` | Top 5 cities by sales |
| `/customers` | Top 5 customers by sales |
| `/yearly` | Year-wise sales trend (2015–2018) |
| `/margin` | Profit margin by category |
| `/discount` | Average discount by category |
| `/help` | Show all available commands |

---

## 🧠 Natural Language Queries

The bot also understands free-text queries. Just type naturally:

| You type | Bot replies |
|----------|-------------|
| `sales in west region` | West region sales figure |
| `profit by category` | All category profits |
| `top city` | Kanyakumari — ₹706,764 |
| `discount in beverages` | 23.0% |
| `which year had highest sales` | 2018 — ₹2,004,606 |
| `snacks` | Sales + margin + discount for Snacks |
| `2017` | Full 2017 summary |

---

## 📁 Repository Structure

```
zepto-ba-bot/
│
├── telegram_bot.py       # Main bot code
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

---

## ⚙️ How to Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/amit0098/zepto-ba-bot.git
cd zepto-ba-bot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your bot token in telegram_bot.py
# Find this line and replace with your token:
# TOKEN = "YOUR_BOT_TOKEN_HERE"

# 4. Run the bot
python telegram_bot.py
```

---

## ☁️ Deployment

The bot is deployed on **[Railway](https://railway.app)** for 24/7 availability.  
Every push to the `main` branch triggers an automatic redeployment.

---

## 📊 Dataset Overview

| Metric | Value |
|--------|-------|
| Total Orders | 9,994 |
| Total Sales | ₹14,956,982 |
| Total Profit | ₹3,747,121 |
| Avg Discount | 22.68% |
| Period | 2015 – 2018 |
| State | Tamil Nadu |
| Categories | 7 |
| Regions | 5 (North, South, East, West, Central) |

---

## 👤 Author

**Amit Kumar**  
Data Analyst | Bangalore  
[GitHub](https://github.com/amit0098)

---

*Built for Zepto BA Take-Home Assignment — March 2026*
