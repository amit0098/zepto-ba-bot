"""
Zepto BA Assignment - Telegram Bot
Dataset: Tamil Nadu Retail Sales (~9,994 orders)
"""

import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# ─── PRE-COMPUTED METRICS (from Dataset__BA.csv) ─────────────────────────────

TOTAL_ORDERS   = 9994
TOTAL_SALES    = 14_956_982
TOTAL_PROFIT   = 3_747_121
AVG_DISCOUNT   = "22.68%"

SALES_BY_CATEGORY = {
    "Eggs, Meat & Fish": 2_267_401,
    "Snacks":            2_237_546,
    "Food Grains":       2_115_272,
    "Bakery":            2_112_281,
    "Fruits & Veggies":  2_100_727,
    "Beverages":         2_074_015,
    "Oil & Masala":      2_049_740,
}

PROFIT_BY_REGION = {
    "West":    1_192_005,
    "East":    1_074_346,
    "Central":   856_807,
    "South":     623_563,
    "North":         401,
}

TOP_CITIES = {
    "Kanyakumari": 706_764,
    "Vellore":     676_550,
    "Bodi":        667_177,
    "Tirunelveli": 659_812,
    "Perambalur":  659_738,
}

TOP_CUSTOMERS = {
    "Krithika": 334_361,
    "Amrish":   333_351,
    "Verma":    331_665,
    "Arutra":   325_720,
    "Vidya":    321_798,
}

YEARLY_SALES = {
    2015: 1_200_655,
    2016: 1_236_970,
    2017: 1_611_269,
    2018: 2_004_606,
}

TOP_SUBCATEGORIES = {
    "Health Drinks": 267_470,
    "Soft Drinks":   258_136,
    "Noodles":       193_686,
    "Breads & Buns": 190_765,
    "Cookies":       190_644,
}

PROFIT_MARGIN_BY_CATEGORY = {
    "Snacks":            "25.3%",
    "Fruits & Veggies":  "25.2%",
    "Beverages":         "25.1%",
    "Bakery":            "25.1%",
    "Food Grains":       "25.0%",
    "Eggs, Meat & Fish": "24.9%",
    "Oil & Masala":      "24.4%",
}

# ─── HELPERS ─────────────────────────────────────────────────────────────────

def fmt(n): return f"₹{n:,.0f}"

def fmt_dict(d, key_label="", val_label="", top=None):
    items = list(d.items())[:top] if top else list(d.items())
    lines = []
    for i, (k, v) in enumerate(items, 1):
        val = v if isinstance(v, str) else fmt(v)
        lines.append(f"  {i}. {k}: {val}")
    return "\n".join(lines)

# ─── COMMAND HANDLERS ────────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "👋 *Welcome to the Zepto BA Sales Bot!*\n\n"
        "I can answer queries about the Tamil Nadu retail sales dataset.\n\n"
        "📌 *Available Commands:*\n"
        "/summary — Overall dataset summary\n"
        "/sales — Total sales figures\n"
        "/profit — Profit by region\n"
        "/category — Sales by product category\n"
        "/subcategory — Top sub-categories by profit\n"
        "/cities — Top cities by sales\n"
        "/customers — Top customers by sales\n"
        "/yearly — Year-wise sales trend\n"
        "/margin — Profit margin by category\n"
        "/discount — Average discount info\n"
        "/help — Show this menu again"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

async def summary(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "📊 *Dataset Summary*\n\n"
        f"📦 Total Orders: *{TOTAL_ORDERS:,}*\n"
        f"💰 Total Sales: *{fmt(TOTAL_SALES)}*\n"
        f"📈 Total Profit: *{fmt(TOTAL_PROFIT)}*\n"
        f"🏷️ Avg Discount: *{AVG_DISCOUNT}*\n"
        f"🗺️ State: *Tamil Nadu*\n"
        f"📅 Period: *2015 – 2018*\n"
        f"🏙️ Regions: North, South, East, West, Central\n"
        f"🛒 Categories: 7"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def sales(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        f"💰 *Total Sales: {fmt(TOTAL_SALES)}*\n\n"
        "*Sales by Category:*\n"
        f"{fmt_dict(SALES_BY_CATEGORY)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def profit(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        f"📈 *Total Profit: {fmt(TOTAL_PROFIT)}*\n\n"
        "*Profit by Region:*\n"
        f"{fmt_dict(PROFIT_BY_REGION)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "🛒 *Sales by Category (Highest to Lowest):*\n\n"
        f"{fmt_dict(SALES_BY_CATEGORY)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def subcategory(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "📦 *Top 5 Sub-Categories by Profit:*\n\n"
        f"{fmt_dict(TOP_SUBCATEGORIES)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def cities(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "🏙️ *Top 5 Cities by Sales:*\n\n"
        f"{fmt_dict(TOP_CITIES)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def customers(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "👤 *Top 5 Customers by Sales:*\n\n"
        f"{fmt_dict(TOP_CUSTOMERS)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def yearly(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "📅 *Year-wise Sales Trend:*\n\n"
        f"{fmt_dict(YEARLY_SALES)}\n\n"
        "📈 Sales grew *66.9%* from 2015 to 2018."
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def margin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "📊 *Profit Margin by Category:*\n\n"
        f"{fmt_dict(PROFIT_MARGIN_BY_CATEGORY)}"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def discount(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        f"🏷️ *Discount Analysis:*\n\n"
        f"📌 Overall Avg Discount: *{AVG_DISCOUNT}*\n\n"
        "*Avg Discount by Category:*\n"
        "  1. Beverages: 23.0%\n"
        "  2. Fruits & Veggies: 22.9%\n"
        "  3. Food Grains: 22.9%\n"
        "  4. Eggs, Meat & Fish: 22.8%\n"
        "  5. Bakery: 22.5%\n"
        "  6. Oil & Masala: 22.5%\n"
        "  7. Snacks: 22.2%"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower() if update.message.text else ""

    # Keyword-based fallback responses
    if "sales" in text and "category" in text:
        await category(update, context)
    elif "profit" in text and "region" in text:
        await profit(update, context)
    elif "top" in text and "city" in text or "cities" in text:
        await cities(update, context)
    elif "customer" in text:
        await customers(update, context)
    elif "discount" in text:
        await discount(update, context)
    elif "year" in text or "trend" in text:
        await yearly(update, context)
    elif "summary" in text or "overview" in text:
        await summary(update, context)
    else:
        await update.message.reply_text(
            "🤔 I didn't understand that. Try /help to see all available commands!",
            parse_mode="Markdown"
        )

# ─── MAIN ────────────────────────────────────────────────────────────────────

def main():
    TOKEN = "8346061180:AAGBOyZvkuVx1HqobSxYGColcLkijrKfypE"   # ← Replace with token from BotFather

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start",       start))
    app.add_handler(CommandHandler("help",        help_cmd))
    app.add_handler(CommandHandler("summary",     summary))
    app.add_handler(CommandHandler("sales",       sales))
    app.add_handler(CommandHandler("profit",      profit))
    app.add_handler(CommandHandler("category",    category))
    app.add_handler(CommandHandler("subcategory", subcategory))
    app.add_handler(CommandHandler("cities",      cities))
    app.add_handler(CommandHandler("customers",   customers))
    app.add_handler(CommandHandler("yearly",      yearly))
    app.add_handler(CommandHandler("margin",      margin))
    app.add_handler(CommandHandler("discount",    discount))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
