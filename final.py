from openpyxl import load_workbook
import imaplib
import email
import re
from bs4 import BeautifulSoup
import uiautomator2 as u2
import requests
import csv
import time
import random
import string
import hashlib
import subprocess
import datetime

wb = load_workbook("Untitled spreadsheet (1).xlsx") 
sheet = wb.active  
MONTHS = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"
}
for row in sheet.iter_rows(min_row=2, values_only=True):
    first_name, last_name, dob, postal, city, street, email_gmx, password = row
    print("First Name:", first_name)
    print("Last Name:", last_name)
    print("Date of Birth:", dob)
    print("Postal Code:", postal)
    print("City:", city)
    print("Street Address:", street)
    print("EMAIL:", email_gmx)
    print("PASSWORD:", password)
    print("-" * 30)  
    PHONE_API_KEY = "KEqg52uLXB6ULqq3W1tzOmw8Q104d2NWRkvnbcMTGlzcsda4Ve2hR30VVaAT3pAy"
    amount_to_ask='100'
    if isinstance(dob, str):  # If date is in format 'DD.MM.YYYY'
        day_str, month_str, year_str = dob.split(".")
        day = day_str.zfill(2)
        month = MONTHS[int(month_str)]
        year = year_str
    elif isinstance(dob, datetime.datetime):  # If Excel stores as date type
        day = str(dob.day).zfill(2)
        month = MONTHS[dob.month]
        year = str(dob.year)

    print(f"Day: {day}, Month: {month}, Year: {year}")
    def get_number_(PHONE_API_KEY):
        PRODUCT_ID = 8018

        url = "https://anosim.net/api/v1/Orders"

        params = {
            "apikey": PHONE_API_KEY,
            "productId": PRODUCT_ID,
            "amount": 1,       
            "providerId": 0    
        }

        response = requests.post(url, params=params)
        response.raise_for_status()

        order = response.json()

        print("✅ Order ID:", order)
        order_id = order["id"]
        booking = order["orderBookings"][0] 
        booking_id = booking["id"]
        phone_number = booking["number"]

        print("✅ Order ID:", order_id)
        print("🆔 Booking ID:", booking_id)
        print("📞 Phone Number:", phone_number)
        return order_id,booking_id,phone_number

    def scroll_picker_to_text(picker, text):
        for _ in range(30):
            value = picker.child(className="android.widget.EditText").get_text()
            if value == text:
                return
            picker.swipe("down", steps=50)
        raise Exception(f"{text} not found")

    def scroll_year_to(picker, target_year):
        target_year = int(target_year)

        for _ in range(40):
            current = int(picker.child(className="android.widget.EditText").get_text())

            if current == target_year:
                return

            if current > target_year:
                picker.swipe("down", steps=30)
            else:
                picker.swipe("up", steps=30)

        raise Exception(f"Year {target_year} not found")

    def get_otp_(PHONE_API_KEY,BOOKING_ID):

        url = f"https://anosim.net/api/v1/Sms/{BOOKING_ID}"

        def fetch_otp():
            r = requests.get(url, params={"apikey": PHONE_API_KEY})
            r.raise_for_status()

            for sms in r.json():
                match = re.search(r"\b\d{4,8}\b", sms["messageText"])
                if match:
                    return match.group()
            return None

        print("⏳ Waiting for Klarna OTP...")

        start = time.time()
        while time.time() - start < 300:  # 5 minutes
            otp = fetch_otp()
            if otp:
                print("✅ OTP RECEIVED:", otp)
                return otp
        else:
            return 'NONE'

    d = u2.connect('0H73A24I221012D8')  

    ADB_PATH = r"C:\scrcpy-win64-v3.3.4\adb.exe"
    PACKAGE = "com.myklarnamobile"
    CHROME_PACKAGE = "com.android.chrome"

    subprocess.run(
        [ADB_PATH, "shell", "pm", "clear", CHROME_PACKAGE],
        check=True
    )

    print("✅ Chrome app data cleared successfully")

    subprocess.run(
        [ADB_PATH, "shell", "pm", "clear", PACKAGE],
        check=True
    )

    print("✅ App data cleared successfully")

    d.app_start(PACKAGE)
    time.sleep(10)

    print('waited 10 seconds')
    retryl=0
    while retryl<10:

            import pyautogui
            import time
            import random

            pyautogui.PAUSE = 0.2
            pyautogui.FAILSAFE = True  # move mouse to corner to stop script

            time.sleep(2)  # let scrcpy / window stabilize

            try:
                location = pyautogui.locateOnScreen(
                    "c.png",
                    confidence=0.50  # VERY IMPORTANT
                )

                if location:
                    x, y = pyautogui.center(location)

                    pyautogui.moveTo(
                        x + random.randint(-2, 2),
                        y + random.randint(-2, 2),
                        duration=random.uniform(0.2, 0.4)
                    )

                    pyautogui.mouseDown()
                    time.sleep(random.uniform(0.08, 0.15))
                    pyautogui.mouseUp()

                    print("✅ Checkbox clicked")
                    break
                else:
                    print("❌ Checkbox image not found")

            except pyautogui.ImageNotFoundException:
                print("❌ Image matching failed")

    d(description="Continue").click()
    retry=0
    while retry<14:
        try:
            d(description="More, tab, 4 out of 4").click()
            break
        except:
            retry+=1
    time.sleep(5)
    d(resourceId="sign-in__market-selector")[0].click(timeout=120)
    print('Clicked On Dropdown')

    def scroll_until_found(desc, max_swipes=35):
        for _ in range(max_swipes):
            if d(className="android.widget.RadioButton", description=desc).exists:
                d(className="android.widget.RadioButton", description=desc).click()
                return True

            # swipe up (scroll down)
            d.swipe_ext("up", scale=0.7)
            # time.sleep(0.5)

        raise Exception(f"{desc} not found after scrolling")

    print('Waiting for Germany')
    scroll_until_found("Germany")
    time.sleep(10)
    d(description="Sign in").click()
    d(resourceId="com.android.chrome:id/signin_fre_dismiss_button").click(timeout=120)
    d(resourceId="com.android.chrome:id/no_button").click(timeout=120)
    d(resourceId="com.android.chrome:id/more_button").click(timeout=120)
    d(resourceId="com.android.chrome:id/ack_button").click(timeout=120)
    retry=0
    while retry<10:
        try:
            d(text="Create account").click()
            time.sleep(10)
            break
        except:
            pass
    order_id,booking_id,Phone_number_=get_number_(PHONE_API_KEY)
    d(resourceId="phone").send_keys(f'{Phone_number_}')
    time.sleep(5)
    d(resourceId="onContinue").click()
    otp_code_n=get_otp_(PHONE_API_KEY,booking_id)
    d(resourceId="otp_field").send_keys(otp_code_n)
    d(resourceId="email").send_keys(f'{email_gmx}')
    try:
        d(resourceId="onContinue").click()
    except:
        pass
    # email_md5 = hashlib.md5(email.encode()).hexdigest()
    time.sleep(10)


    # --- CONFIGURATION ---
    IMAP_SERVER = "imap.gmx.net"
    EMAIL_ID = f"{email_gmx.strip()}"
    PASSWORD = f"{password.strip()}"
    FROM_FILTER = "noreply-de@klarna.de"

    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL_ID, PASSWORD)
    mail.select("INBOX")  

    status, messages = mail.search(None, 'ALL')
    mail_ids = messages[0].split()

    for mail_id in reversed(mail_ids):  
        status, msg_data = mail.fetch(mail_id, '(RFC822)')
        msg = email.message_from_bytes(msg_data[0][1])

        from_ = msg.get("From", "").lower()
        if FROM_FILTER.lower() not in from_:
            continue

        subject = msg.get("Subject", "")
        body = ""

        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                payload = part.get_payload(decode=True)
                if not payload:
                    continue
                if content_type == "text/plain":
                    body += payload.decode(errors="ignore")
                elif content_type == "text/html":
                    soup = BeautifulSoup(payload, "html.parser")
                    body += soup.get_text()
        else:
            body = msg.get_payload(decode=True).decode(errors="ignore")

        full_text = subject + " " + body
        otp = re.search(r"\b\d{6}\b", full_text)
        if otp:
            print(f"OTP FOUND from {from_}: {otp.group()}")
            d(resourceId="otp_field").send_keys(f'{otp.group()}')
            break
        else:
            print(f"No OTP in email from {from_}")

    mail.logout()
    retry=0
    while retry<14:
        try:
            d(description="More, tab, 4 out of 4").click()
            break
        except:
            retry+=1

    def generate_pin(length=6):
        return "".join(str(random.randint(0, 9)) for _ in range(length))

    pin = generate_pin()
    print("🔐 Generated Klarna PIN:", pin)

    time.sleep(20)
    for digit in pin:
        d(text=digit).click()
        time.sleep(0.3)
    time.sleep(5)
    for digit in pin:
        d(text=digit).click()
        time.sleep(0.3)

    d(description="Close").click()
    time.sleep(5)
    d(description="Close").click()

    d(description="Later", className="android.widget.Button").click()

    d(description="Manage account").click()
    d(description="Legal name, Add").click()

    d(description="First name(s) on ID", className="android.widget.EditText").set_text("CIAO")
    d(description="Last name(s) on ID", className="android.widget.EditText").set_text("CIAO")
    d(description="Confirm").click()

    d(description="Date of birth, Add").click()

    d(description="Date of birth", className="android.widget.EditText").click()
    month_picker = d(className="android.widget.NumberPicker")[0]
    day_picker   = d(className="android.widget.NumberPicker")[1]
    year_picker  = d(className="android.widget.NumberPicker")[2]
    scroll_picker_to_text(month_picker, f"{month}")
    scroll_year_to(day_picker, f"{day}")
    scroll_year_to(year_picker, year)
    d(text="OK").click()

    d(description="Done").click()



    d(description="Billing address, Add").click()

    d(description="Street name and number", className="android.widget.EditText").set_text(street)
    d(description="City" , className="android.widget.EditText").set_text(city)
    d(description="Postal code", className="android.widget.EditText").set_text(postal)
    d(description="Done").click()
    time.sleep(10)
    d.press("back")

    d(description="Wallet, tab, 3 out of 4").click()
    d(description="Create new card").click()    
    d(description="IKEA, IKEA",className="android.widget.Button").click()    

    d(resourceId="browser-interstitial__continue-to-browser-button",description="Continue to ikea.com").click()
    time.sleep(5)
    d(resourceId="browser-bottom-bar__wallet-button").click()
    time.sleep(5)
    d(description="IKEA gift card, IKEA gift card, Buy").click()
    time.sleep(5)
    d(className="android.widget.EditText")[0].send_keys(amount_to_ask)
    d(description="Continue").click()
    try:
        d(description="Continue").click()
    except:
        pass
    retry_f=0
    while retry_f<17:
        try:
            d.xpath('//*[contains(text(),"Choose how to pay")]')
            with open('good.csv','a',newline='',encoding='utf-8') as file:
                writer=csv.writer(file)
                writer.writerow([first_name,last_name,dob,postal,city,street,email,password])
            break

        except:
            retry_f+=1
        try:
            d(description="IKEA gift card, IKEA gift card, Buy").wait()
            with open('bad.csv','a',newline='',encoding='utf-8') as file:
                writer=csv.writer(file)
                writer.writerow([first_name,last_name,dob,postal,city,street,email,password])
        except:
            pass