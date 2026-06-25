import telebot
import asyncio
from playwright.async_api import async_playwright

# =========================
# توکن ربات را اینجا بگذار
# =========================

BOT_TOKEN = "7561653912:AAFo4bZ-tyZC6HRPCYekjiSFlf96Aq7unyc"

bot = telebot.TeleBot(BOT_TOKEN)


browser = None
page = None


async def open_browser():

    global browser, page

    if browser is None:

        p = await async_playwright().start()

        browser = await p.chromium.launch(
            headless=True
        )

        page = await browser.new_page()


async def do_action(command):

    await open_browser()

    command = command.lower()


    # باز کردن سایت
    if command.startswith("باز کن"):

        url = command.replace("باز کن","").strip()

        if not url.startswith("http"):
            url = "https://" + url


        await page.goto(
            url,
            wait_until="networkidle"
        )


        return "سایت باز شد"


    # کلیک روی متن
    elif command.startswith("کلیک"):

        text = command.replace("کلیک","").strip()


        try:

            await page.get_by_text(text).click()

            return "کلیک انجام شد"

        except:

            return "چیزی با این اسم پیدا نشد"



    # تایپ متن
    elif command.startswith("تایپ"):


        txt = command.replace("تایپ","").strip()


        await page.keyboard.type(txt)


        return "متن تایپ شد"



    # اسکرول
    elif "اسکرول" in command:


        await page.mouse.wheel(
            0,
            800
        )


        return "اسکرول انجام شد"



    # عکس صفحه
    elif "عکس" in command:


        await page.screenshot(
            path="screen.png"
        )

        return "عکس گرفته شد"



    else:

        return """
دستورها:

باز کن example.com

کلیک ورود

تایپ سلام

اسکرول

عکس
"""


@bot.message_handler(func=lambda m: True)
def message(msg):


    result = asyncio.run(
        do_action(msg.text)
    )


    bot.reply_to(
        msg,
        result
    )



print("BOT STARTED")

bot.infinity_polling()