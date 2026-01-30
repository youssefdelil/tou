"""
ملف تجريبي لاختبار البرنامج بدون الحاجة إلى API Keys
يستخدم بيانات وهمية لعرض كيفية عمل البرنامج
"""

import customtkinter as ctk
from tkinter import messagebox
import time
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class DemoApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("🎬 عرض تجريبي - منشئ فيديوهات TikTok")
        self.geometry("1000x700")
        
        self.create_widgets()
        
    def create_widgets(self):
        # الإطار الرئيسي
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # العنوان
        title = ctk.CTkLabel(
            main_frame,
            text="🎬 عرض تجريبي - منشئ فيديوهات TikTok الذكي",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(pady=20)
        
        # الوصف
        desc = ctk.CTkLabel(
            main_frame,
            text="هذا عرض تجريبي يوضح كيفية عمل البرنامج بدون الحاجة إلى API Keys",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        desc.pack(pady=5)
        
        # إطار المحتوى
        content_frame = ctk.CTkFrame(main_frame)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # الأزرار
        btn_frame = ctk.CTkFrame(content_frame)
        btn_frame.pack(side="left", fill="y", padx=(0, 10))
        
        ctk.CTkLabel(
            btn_frame,
            text="📋 الخطوات التجريبية",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=10)
        
        self.btn1 = ctk.CTkButton(
            btn_frame,
            text="1️⃣ محاكاة جمع التغريدات",
            command=self.demo_scrape,
            height=50,
            fg_color="#1DA1F2"
        )
        self.btn1.pack(fill="x", padx=10, pady=5)
        
        self.btn2 = ctk.CTkButton(
            btn_frame,
            text="2️⃣ محاكاة تحليل Gemini",
            command=self.demo_analyze,
            height=50,
            fg_color="#4285F4",
            state="disabled"
        )
        self.btn2.pack(fill="x", padx=10, pady=5)
        
        self.btn3 = ctk.CTkButton(
            btn_frame,
            text="3️⃣ محاكاة توليد السيناريو",
            command=self.demo_script,
            height=50,
            fg_color="#34A853",
            state="disabled"
        )
        self.btn3.pack(fill="x", padx=10, pady=5)
        
        self.btn4 = ctk.CTkButton(
            btn_frame,
            text="4️⃣ عرض مثال الفيديو",
            command=self.demo_video,
            height=50,
            fg_color="#EA4335",
            state="disabled"
        )
        self.btn4.pack(fill="x", padx=10, pady=5)
        
        # شريط التقدم
        self.progress = ctk.CTkProgressBar(btn_frame)
        self.progress.pack(fill="x", padx=10, pady=20)
        self.progress.set(0)
        
        self.status = ctk.CTkLabel(
            btn_frame,
            text="جاهز للبدء",
            font=ctk.CTkFont(size=11),
            text_color="gray"
        )
        self.status.pack(pady=5)
        
        # منطقة النتائج
        results_frame = ctk.CTkFrame(content_frame)
        results_frame.pack(side="right", fill="both", expand=True)
        
        ctk.CTkLabel(
            results_frame,
            text="📊 النتائج التجريبية",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=10)
        
        self.results = ctk.CTkTextbox(
            results_frame,
            font=ctk.CTkFont(size=11),
            wrap="word"
        )
        self.results.pack(fill="both", expand=True, padx=10, pady=10)
        
    def log(self, msg):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.results.insert("end", f"[{timestamp}] {msg}\n")
        self.results.see("end")
        self.update()
        
    def demo_scrape(self):
        self.status.configure(text="🔍 جاري البحث...")
        self.progress.set(0.2)
        self.log("بدء البحث في منصة X...")
        self.update()
        time.sleep(1)
        
        self.progress.set(0.5)
        self.log("\n✅ تم جمع 30 تغريدة تجريبية!")
        self.log("\nعينة من التغريدات:")
        
        tweets = [
            "Trump and Macron at the G7 summit 😂 #funny",
            "When Trump meets Macron, comedy gold! 🎭",
            "ترامب وماكرون في قمة مضحكة 😄"
        ]
        
        for i, tweet in enumerate(tweets, 1):
            self.log(f"{i}. {tweet}")
            time.sleep(0.3)
            
        self.btn2.configure(state="normal")
        self.status.configure(text="✅ اكتمل جمع التغريدات")
        self.progress.set(0.5)
        
    def demo_analyze(self):
        self.status.configure(text="🤖 جاري التحليل...")
        self.progress.set(0.6)
        self.log("\n" + "="*50)
        self.log("بدء التحليل بواسطة Gemini AI...")
        self.update()
        time.sleep(1.5)
        
        self.progress.set(0.7)
        self.log("\n📊 نتيجة التحليل:")
        
        analysis = """
        🎭 أفضل النكت والمواقف المضحكة:
        
        1. المصافحة الشهيرة بين ترامب وماكرون
        2. التعليقات الساخرة على تويتر
        3. اللحظات المحرجة في القمم الدولية
        
        💡 فكرة الفيديو المقترحة:
        فيديو رسوم متحركة يصور لقاء كوميدي بين الشخصيتين
        مع حوار مضحك ومواقف طريفة
        
        ⏱️ المدة المقترحة: 30-45 ثانية
        🎯 الجمهور المستهدف: محبي الكوميديا السياسية
        """
        
        for line in analysis.split('\n'):
            self.log(line)
            time.sleep(0.2)
            
        self.btn3.configure(state="normal")
        self.status.configure(text="✅ اكتمل التحليل")
        self.progress.set(0.7)
        
    def demo_script(self):
        self.status.configure(text="✍️ جاري توليد السيناريو...")
        self.progress.set(0.8)
        self.log("\n" + "="*50)
        self.log("بدء توليد السيناريو...")
        self.update()
        time.sleep(1.5)
        
        self.log("\n🎬 السيناريو المولد:")
        
        script = """
        🎬 المشهد 1 (0-5 ثواني):
        الخلفية: البيت الأبيض
        الشخصيات: ترامب وماكرون كرسوم متحركة
        الحركة: يتصافحان بقوة
        النص: "مرحباً يا صديقي!"
        
        🎬 المشهد 2 (5-10 ثواني):
        الخلفية: قاعة المؤتمرات
        الحركة: ينظران لبعضهما بتعابير مضحكة
        النص: "من الأقوى؟ 💪"
        
        🎬 المشهد 3 (10-15 ثواني):
        الخلفية: حديقة
        الحركة: يتسابقان بشكل كوميدي
        النص: "السباق الرئاسي! 🏃"
        
        🎬 المشهد 4 (15-20 ثواني):
        الخلفية: مطعم فرنسي
        الحركة: يأكلان معاً
        النص: "همبرغر أم كرواسون؟ 🍔🥐"
        
        🎬 المشهد 5 (20-25 ثواني):
        الخلفية: برج إيفل
        الحركة: يلتقطان صورة سيلفي
        النص: "#أصدقاء_للأبد 📸"
        
        🎵 الموسيقى: موسيقى كوميدية خفيفة
        🎨 الألوان: زاهية ومبهجة
        ✨ التأثيرات: انتقالات سلسة ونجوم متلألئة
        """
        
        for line in script.split('\n'):
            if line.strip():
                self.log(line)
                time.sleep(0.15)
                
        self.btn4.configure(state="normal")
        self.status.configure(text="✅ اكتمل توليد السيناريو")
        self.progress.set(0.9)
        
    def demo_video(self):
        self.status.configure(text="🎥 عرض مثال الفيديو...")
        self.progress.set(0.95)
        self.log("\n" + "="*50)
        self.log("📹 معلومات الفيديو المُنتج:")
        self.log("\n✅ المواصفات:")
        self.log("   • الدقة: 1080x1920 (TikTok)")
        self.log("   • المدة: 25 ثانية")
        self.log("   • عدد المشاهد: 5")
        self.log("   • الإطارات: 24 fps")
        self.log("   • الحجم: ~5 MB")
        
        self.log("\n📱 جاهز للنشر على TikTok!")
        self.log("\n💡 نصائح النشر:")
        self.log("   • استخدم هاشتاجات شائعة")
        self.log("   • انشر في أوقات الذروة (7-11 مساءً)")
        self.log("   • أضف موسيقى شائعة")
        self.log("   • تفاعل مع التعليقات")
        
        self.status.configure(text="✅ العرض التجريبي مكتمل!")
        self.progress.set(1.0)
        
        messagebox.showinfo(
            "العرض التجريبي",
            "🎉 تم إكمال العرض التجريبي بنجاح!\n\n"
            "للاستخدام الفعلي:\n"
            "1. احصل على مفاتيح API\n"
            "2. أضفها في ملف .env\n"
            "3. شغّل main.py\n\n"
            "راجع README.md للتفاصيل الكاملة!"
        )

if __name__ == "__main__":
    app = DemoApp()
    app.mainloop()
