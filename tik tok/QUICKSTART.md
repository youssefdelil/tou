# 🚀 دليل البدء السريع

## للمبتدئين - ابدأ في 5 دقائق!

### 1. جرّب العرض التجريبي أولاً (بدون API)
```bash
python demo.py
```
هذا سيعرض لك كيفية عمل البرنامج بدون الحاجة لمفاتيح API.

### 2. احصل على مفاتيح API المجانية

#### Gemini API (مجاني - ضروري)
1. اذهب إلى: https://makersuite.google.com/app/apikey
2. سجّل دخول بحساب Google
3. اضغط "Create API Key"
4. انسخ المفتاح

#### Twitter API (مجاني - ضروري)
1. اذهب إلى: https://developer.twitter.com/en/portal/dashboard
2. أنشئ حساب مطور (مجاني)
3. أنشئ مشروع جديد
4. احصل على المفاتيح الخمسة

#### ElevenLabs (مجاني - اختياري)
1. اذهب إلى: https://elevenlabs.io/
2. سجّل حساب مجاني (10,000 حرف/شهر)
3. Profile → API Keys
4. انسخ المفتاح

### 3. أنشئ ملف .env
```bash
copy .env.example .env
```

افتح `.env` بالمفكرة وأضف مفاتيحك:
```env
GEMINI_API_KEY=AIzaSy...  # ضع مفتاحك هنا
TWITTER_API_KEY=...
TWITTER_API_SECRET=...
TWITTER_ACCESS_TOKEN=...
TWITTER_ACCESS_SECRET=...
TWITTER_BEARER_TOKEN=...
ELEVENLABS_API_KEY=...  # اختياري
```

### 4. ثبّت المكتبات
```bash
pip install -r requirements.txt
```

⏳ قد يستغرق 2-5 دقائق

### 5. شغّل البرنامج!
```bash
python main.py
```

## 🎯 الاستخدام الأول

1. **اضبط الإعدادات:**
   - عدد التغريدات: 20-30 (للبداية)
   - مدة المشهد: 4 ثواني
   - التعليق الصوتي: اتركه معطّل أول مرة

2. **اضغط الأزرار بالترتيب:**
   - 1️⃣ جمع التغريدات (30 ثانية)
   - 2️⃣ تحليل Gemini (10 ثواني)
   - 3️⃣ توليد السيناريو (10 ثواني)
   - 4️⃣ إنشاء الفيديو (30 ثانية)
   - 5️⃣ إرشادات النشر

3. **ستجد الفيديو في:**
   ```
   c:\Users\Admin\Desktop\tik tok\output\funny_video.mp4
   ```

## 🎤 لتفعيل التعليق الصوتي

1. أضف `ELEVENLABS_API_KEY` في `.env`
2. فعّل خيار "إضافة تعليق صوتي" في الواجهة
3. أنشئ الفيديو كالمعتاد

## ⏰ للجدولة التلقائية

1. افتح `.env` وعدّل:
```env
AUTO_SCHEDULE_ENABLED=true
SCHEDULE_TIME=19:00
TIMEZONE=Africa/Algiers
```

2. شغّل:
```bash
python scheduler.py
```

سيعمل البرنامج تلقائياً كل يوم الساعة 7 مساءً!

## ❓ مشاكل شائعة

### "No module named 'customtkinter'"
```bash
pip install customtkinter
```

### "GEMINI_API_KEY not found"
- تأكد من إنشاء ملف `.env`
- تأكد من كتابة المفتاح بدون مسافات

### الفيديو لا يُنشأ
- تأكد من وجود مساحة كافية (100 MB على الأقل)
- جرب تقليل عدد المشاهد

### Twitter API لا يعمل
- تأكد من تفعيل Read permissions في لوحة تحكم Twitter
- جرب استخدام Bearer Token فقط

## 💡 نصائح للنجاح على TikTok

1. **التوقيت:**
   - انشر بين 7-11 مساءً
   - عطلة نهاية الأسبوع أفضل

2. **الهاشتاجات:**
   ```
   #trump #macron #funny #comedy #viral #foryou #fyp
   ```

3. **التفاعل:**
   - رد على التعليقات في أول ساعة
   - اطرح سؤال في التعليق

4. **الاتساق:**
   - انشر 1-2 فيديو يومياً
   - استخدم الجدولة التلقائية

## 🎓 للمتقدمين

### تخصيص الألوان
افتح `video_creator.py` → ابحث عن `bg_colors` → غيّر القيم RGB

### تغيير الأصوات
افتح `audio_generator.py` → ابحث عن `self.voices` → غيّر IDs

### إضافة مشاهد
عدّل السيناريو يدوياً قبل الضغط على "إنشاء الفيديو"

## 📞 الدعم

إذا واجهت مشكلة:
1. راجع هذا الدليل
2. اقرأ `README.md` الكامل
3. تحقق من السجلات في الواجهة

---

**مبروك! أنت الآن جاهز لإنشاء فيديوهات TikTok فيروسية! 🎉**
