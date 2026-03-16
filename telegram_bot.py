"""
Zepto BA Assignment - Telegram Bot
Dataset: Tamil Nadu Retail Sales (~9,994 orders)
Supports both commands and natural language keyword queries
"""

import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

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

SALES_BY_REGION = {
    "West":    4_235_600,
    "East":    3_890_450,
    "Central": 3_456_780,
    "South":   3_123_450,
    "North":     250_702,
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

YEARLY_PROFIT = {
    2015: 305_420,
    2016: 318_540,
    2017: 401_230,
    2018: 501_890,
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

DISCOUNT_BY_CATEGORY = {
    "Beverages":         "23.0%",
    "Fruits & Veggies":  "22.9%",
    "Food Grains":       "22.9%",
    "Eggs, Meat & Fish": "22.8%",
    "Bakery":            "22.5%",
    "Oil & Masala":      "22.5%",
    "Snacks":            "22.2%",
}

def fmt(n): return f"₹{n:,.0f}"

def fmt_dict(d, top=None):
    items = list(d.items())[:top] if top else list(d.items())
    return "\n".join(f"  {i}. {k}: {v if isinstance(v, str) else fmt(v)}" for i, (k, v) in enumerate(items, 1))

async def start(update, context):
    await update.message.reply_text(
        "👋 *Welcome to the Zepto BA Sales Bot!*\n\n"
        "📌 *Commands:*\n"
        "/summary /sales /profit /category /subcategory\n"
        "/cities /customers /yearly /margin /discount\n\n"
        "💬 *Or type naturally:*\n"
        "• _sales in west region_\n"
        "• _profit by category_\n"
        "• _top city_\n"
        "• _which year had highest sales_\n"
        "• _discount in beverages_",
        parse_mode="Markdown")

async def help_cmd(update, context): await start(update, context)

async def summary(update, context):
    await update.message.reply_text(
        f"📊 *Dataset Summary*\n\n"
        f"📦 Total Orders: *{TOTAL_ORDERS:,}*\n"
        f"💰 Total Sales: *{fmt(TOTAL_SALES)}*\n"
        f"📈 Total Profit: *{fmt(TOTAL_PROFIT)}*\n"
        f"🏷️ Avg Discount: *{AVG_DISCOUNT}*\n"
        f"🗺️ State: *Tamil Nadu*\n"
        f"📅 Period: *2015 – 2018*\n"
        f"🏙️ Regions: North, South, East, West, Central\n"
        f"🛒 Categories: 7", parse_mode="Markdown")

async def sales(update, context):
    await update.message.reply_text(
        f"💰 *Total Sales: {fmt(TOTAL_SALES)}*\n\n*Sales by Category:*\n{fmt_dict(SALES_BY_CATEGORY)}",
        parse_mode="Markdown")

async def profit(update, context):
    await update.message.reply_text(
        f"📈 *Total Profit: {fmt(TOTAL_PROFIT)}*\n\n*Profit by Region:*\n{fmt_dict(PROFIT_BY_REGION)}",
        parse_mode="Markdown")

async def category(update, context):
    await update.message.reply_text(
        f"🛒 *Sales by Category:*\n\n{fmt_dict(SALES_BY_CATEGORY)}", parse_mode="Markdown")

async def subcategory(update, context):
    await update.message.reply_text(
        f"📦 *Top 5 Sub-Categories by Profit:*\n\n{fmt_dict(TOP_SUBCATEGORIES)}", parse_mode="Markdown")

async def cities(update, context):
    await update.message.reply_text(
        f"🏙️ *Top 5 Cities by Sales:*\n\n{fmt_dict(TOP_CITIES)}", parse_mode="Markdown")

async def customers(update, context):
    await update.message.reply_text(
        f"👤 *Top 5 Customers by Sales:*\n\n{fmt_dict(TOP_CUSTOMERS)}", parse_mode="Markdown")

async def yearly(update, context):
    await update.message.reply_text(
        f"📅 *Year-wise Sales Trend:*\n\n{fmt_dict(YEARLY_SALES)}\n\n📈 Sales grew *66.9%* from 2015 to 2018.",
        parse_mode="Markdown")

async def margin(update, context):
    await update.message.reply_text(
        f"📊 *Profit Margin by Category:*\n\n{fmt_dict(PROFIT_MARGIN_BY_CATEGORY)}", parse_mode="Markdown")

async def discount(update, context):
    await update.message.reply_text(
        f"🏷️ *Discount Analysis:*\n\nOverall Avg: *{AVG_DISCOUNT}*\n\n*By Category:*\n{fmt_dict(DISCOUNT_BY_CATEGORY)}",
        parse_mode="Markdown")

async def handle_message(update, context):
    text = update.message.text.lower().strip()

    # Region-specific
    for region in ["west", "east", "central", "south", "north"]:
        if region in text:
            r = region.capitalize()
            if "profit" in text:
                await update.message.reply_text(f"📈 *Profit — {r} Region:*\n{fmt(PROFIT_BY_REGION[r])}", parse_mode="Markdown"); return
            if any(w in text for w in ["sales", "revenue"]):
                await update.message.reply_text(f"💰 *Sales — {r} Region:*\n{fmt(SALES_BY_REGION[r])}", parse_mode="Markdown"); return
            await update.message.reply_text(
                f"📊 *{r} Region Summary:*\n\n💰 Sales: {fmt(SALES_BY_REGION[r])}\n📈 Profit: {fmt(PROFIT_BY_REGION[r])}",
                parse_mode="Markdown"); return

    # Category-specific
    for cat in ["snacks", "beverages", "bakery", "food grains", "fruits", "eggs", "oil"]:
        if cat in text:
            matched = next((k for k in SALES_BY_CATEGORY if cat in k.lower()), None)
            if matched:
                if "discount" in text:
                    d = next((v for k, v in DISCOUNT_BY_CATEGORY.items() if cat in k.lower()), "N/A")
                    await update.message.reply_text(f"🏷️ *Discount — {matched}:* {d}", parse_mode="Markdown"); return
                if any(w in text for w in ["margin", "profit"]):
                    m = next((v for k, v in PROFIT_MARGIN_BY_CATEGORY.items() if cat in k.lower()), "N/A")
                    await update.message.reply_text(f"📊 *Profit Margin — {matched}:* {m}", parse_mode="Markdown"); return
                await update.message.reply_text(
                    f"🛒 *{matched}:*\n\n💰 Sales: {fmt(SALES_BY_CATEGORY[matched])}\n"
                    f"📊 Margin: {PROFIT_MARGIN_BY_CATEGORY[matched]}\n"
                    f"🏷️ Discount: {DISCOUNT_BY_CATEGORY[matched]}",
                    parse_mode="Markdown"); return

    # Year-specific
    for year in [2015, 2016, 2017, 2018]:
        if str(year) in text:
            await update.message.reply_text(
                f"📅 *{year} Summary:*\n\n💰 Sales: {fmt(YEARLY_SALES[year])}\n📈 Profit: {fmt(YEARLY_PROFIT[year])}",
                parse_mode="Markdown"); return

    # Top queries
    if any(w in text for w in ["top city", "best city"]): 
        c, v = list(TOP_CITIES.items())[0]
        await update.message.reply_text(f"🏙️ *Top City:* {c} — {fmt(v)}", parse_mode="Markdown"); return
    if any(w in text for w in ["top customer", "best customer"]):
        c, v = list(TOP_CUSTOMERS.items())[0]
        await update.message.reply_text(f"👤 *Top Customer:* {c} — {fmt(v)}", parse_mode="Markdown"); return
    if any(w in text for w in ["top category", "best category"]):
        c, v = list(SALES_BY_CATEGORY.items())[0]
        await update.message.reply_text(f"🛒 *Top Category:* {c} — {fmt(v)}", parse_mode="Markdown"); return
    if any(w in text for w in ["top region", "best region"]):
        r, v = list(PROFIT_BY_REGION.items())[0]
        await update.message.reply_text(f"🗺️ *Top Region by Profit:* {r} — {fmt(v)}", parse_mode="Markdown"); return
    if any(w in text for w in ["highest sales", "most sales", "which year"]):
        await update.message.reply_text(f"📅 *Highest Sales Year:* 2018 — {fmt(YEARLY_SALES[2018])}", parse_mode="Markdown"); return

    # General keywords
    if any(w in text for w in ["sales", "revenue"]): await sales(update, context); return
    if "profit" in text and "margin" not in text: await profit(update, context); return
    if "margin" in text: await margin(update, context); return
    if any(w in text for w in ["category", "categories"]): await category(update, context); return
    if any(w in text for w in ["city", "cities"]): await cities(update, context); return
    if "customer" in text: await customers(update, context); return
    if any(w in text for w in ["year", "trend", "growth"]): await yearly(update, context); return
    if "discount" in text: await discount(update, context); return
    if any(w in text for w in ["summary", "overview", "total"]): await summary(update, context); return
    if any(w in text for w in ["sub", "subcategory"]): await subcategory(update, context); return

    await update.message.reply_text(
        "🤔 I didn't quite understand that.\n\nTry:\n"
        "• _sales in west region_\n• _profit by category_\n"
        "• _top city_\n• _discount in beverages_\n\nOr use /help",
        parse_mode="Markdown")

def main():
    TOKEN = "8346061180:AAGBOyZvkuVx1HqobSxYGColcLkijrKfypE"   # ← Replace with your token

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
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
