from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import re

# ================== إعداد مجلد التحميل ==================
download_dir = os.path.abspath("downloads")
os.makedirs(download_dir, exist_ok=True)

try:
    # استخراج معرفات التقارير الموجودة مسبقاً
    existing_ids = set()
    if os.path.exists(download_dir):
        for f in os.listdir(download_dir):
            if f.endswith(".pdf"):
                # البحث عن رقم التقرير في اسم الملف (Rapport N°XXXX.pdf)
                # دعم وجود مسافات محتملة حول الرقم
                match = re.search(r"N°\s*(\d+)", f)
                if match:
                    existing_ids.add(match.group(1))

    print(f"📂 تم العثور على {len(existing_ids)} تقرير تم تحميله مسبقاً: {list(existing_ids)[:10]}...")

    options = webdriver.ChromeOptions()
    options.add_experimental_option(
        "prefs",
        {
            "download.default_directory": download_dir,
            "download.prompt_for_download": False,
            "directory_upgrade": True,
            "safebrowsing.enabled": True
        }
    )

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 30)

    # ================== 1) فتح صفحة تسجيل الدخول ==================
    driver.get("https://teralab.bmvie.net/login")

    # ================== 2) إدخال اسم المستخدم ==================
    username = wait.until(
        EC.presence_of_element_located((By.ID, "UserNameInput"))
    )
    username.clear()
    username.send_keys("528ptt")

    # ================== 3) إدخال كلمة المرور ==================
    password = wait.until(
        EC.presence_of_element_located((By.ID, "PasswordInput"))
    )
    password.clear()
    password.send_keys("672525")

    # ================== 4) تسجيل الدخول ==================
    wait.until(
        EC.element_to_be_clickable((By.ID, "LoginIdButton"))
    ).click()

    # Blazor يحتاج وقت
    time.sleep(5)

    # ================== 5) جلب كل أزرار Aperçu (مرة واحدة في البداية) ==================
    apercu_buttons = wait.until(
        EC.presence_of_all_elements_located((
            By.XPATH,
            "//span[text()='Aperçu']/ancestor::button"
        ))
    )

    print(f"🔎 عدد النتائج: {len(apercu_buttons)}")

    should_refetch = False

    # ================== 6) تحميل كل التقارير ==================
    for i in range(len(apercu_buttons)):
        # إعادة جلب الأزرار فقط إذا تغيرت الصفحة (بعد تحميل ملف)
        if should_refetch:
            try:
                apercu_buttons = wait.until(
                    EC.presence_of_all_elements_located((
                        By.XPATH,
                        "//span[text()='Aperçu']/ancestor::button"
                    ))
                )
                should_refetch = False
            except Exception:
                print("⚠️ تعذر تحديث القائمة، محاولة الاستمرار...")

        # حماية من تغير عدد العناصر
        if i >= len(apercu_buttons):
            print("⚠️ انتهت القائمة المتاحة.")
            break

        # ===== التحقق مما إذا كان الملف موجوداً مسبقاً =====
        try:
            current_button = apercu_buttons[i]
            
            # التمرير للعنصر أولاً
            driver.execute_script("arguments[0].scrollIntoView(true);", current_button)
            time.sleep(0.5)
            
            # محاولة الوصول إلى الصف وقراءة النص
            # نستخدم retry بسيط في حال كان العنصر غير مستقر
            try:
                row = current_button.find_element(By.XPATH, "./ancestor::tr")
                row_text = row.get_attribute("textContent")
            except:
                # محاولة أخيرة بالتحديث إذا فشلت القراءة
                apercu_buttons = wait.until(
                    EC.presence_of_all_elements_located((
                        By.XPATH,
                        "//span[text()='Aperçu']/ancestor::button"
                    ))
                )
                current_button = apercu_buttons[i]
                row = current_button.find_element(By.XPATH, "./ancestor::tr")
                row_text = row.get_attribute("textContent")

            
            # استخراج الأرقام
            numbers_in_row = re.findall(r"\b\d+\b", row_text)
            
            is_existing = False
            for num in numbers_in_row:
                if num in existing_ids:
                    is_existing = True
                    print(f"⏭️ التقرير رقم {num} (الصف {i+1}) موجود مسبقاً، تخطي سريع.")
                    break
            
            if is_existing:
                # إذا كان موجوداً، نتخطى ونبقي should_refetch = False (لن نعيد التحميل)
                continue
                
        except Exception as e:
            print(f"⚠️ تعذر التحقق من الصف {i+1}: {e}")

        # إذا وصلنا هنا، يعني أن الملف جديد ويجب تحميله
        print(f"⬇️ جاري تحميل التقرير رقم {i+1}")

        try:
            # الضغط على Aperçu
            driver.execute_script("arguments[0].click();", apercu_buttons[i])
            
            # ... خطوات التحميل ...
            # انتظار صفحة التقرير
            time.sleep(5)

            # التحقق من فتح نافذة جديدة
            if len(driver.window_handles) > 1:
                driver.switch_to.window(driver.window_handles[-1])

            # زر التحميل
            download_link = wait.until(
                EC.presence_of_element_located((
                    By.XPATH,
                    "//a[contains(@href,'handler=Download') or contains(text(), 'Télécharger') or contains(text(), 'Download')]"
                ))
            )
            
            driver.execute_script("arguments[0].scrollIntoView(true);", download_link)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", download_link)
            time.sleep(5)
            
            # إغلاق النافذة والعودة
            if len(driver.window_handles) > 1:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
            else:
                driver.back()
            
            time.sleep(3)
            
            # بما أننا غادرنا الصفحة وعدنا، يجب تحديث القائمة في الدورة القادمة
            should_refetch = True

        except Exception as e:
            print(f"❌ خطأ أثناء تحميل التقرير {i+1}: {e}")
            # محاولة العودة للوضع الطبيعي
            if len(driver.window_handles) > 1:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
            should_refetch = True

    print("✅ تم تحميل جميع التحاليل الجديدة بنجاح")

except KeyboardInterrupt:
    print("\n🛑 تم إيقاف البرنامج بواسطة المستخدم.")
except Exception as e:
    print(f"\n❌ حدث خطأ غير متوقع: {e}")
finally:
    # ================== إغلاق المتصفح (اختياري) ==================
    # if 'driver' in locals():
    #     driver.quit()
    pass