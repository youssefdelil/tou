import customtkinter as ctk
from tkinter import messagebox
import threading
import os
from datetime import datetime

# استيراد الوحدات المخصصة
from gemini_analyzer import GeminiAnalyzer
from video_creator import VideoCreator
from tiktok_uploader import TikTokUploader

# محاولة استيراد audio_generator (اختياري)
try:
    from audio_generator import AudioGenerator
    AUDIO_AVAILABLE = True
except:
    AUDIO_AVAILABLE = False

# إعدادات المظهر
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class TikTokCreatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # إعدادات النافذة
        self.title("🎬 منشئ فيديوهات TikTok الذكي")
        self.geometry("1100x800")
        
        # المتغيرات
        self.script_result = ""
        self.video_path = ""
        self.use_voice = ctk.BooleanVar(value=False)
        
        # إنشاء الواجهة
        self.create_widgets()
        
    def create_widgets(self):
        """إنشاء عناصر الواجهة"""
        
        # الإطار الرئيسي
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # العنوان
        title_label = ctk.CTkLabel(
            main_frame,
            text="🎬 منشئ فيديوهات TikTok الذكي",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(pady=10)
        
        # إطار المحتوى
        content_frame = ctk.CTkFrame(main_frame)
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # الجانب الأيسر - الإعدادات والأزرار
        left_frame = ctk.CTkFrame(content_frame, width=380)
        left_frame.pack(side="left", fill="y", padx=(0, 10))
        left_frame.pack_propagate(False)
        
        # قسم إدخال النكتة
        joke_label = ctk.CTkLabel(
            left_frame,
            text="✍️ اكتب نكتتك هنا:",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        joke_label.pack(pady=(10, 5))
        
        # حقل إدخال النكتة
        self.joke_input = ctk.CTkTextbox(
            left_frame,
            height=150,
            font=ctk.CTkFont(size=13),
            wrap="word"
        )
        self.joke_input.pack(fill="x", padx=10, pady=5)
        self.joke_input.insert("1.0", "اكتب نكتتك هنا...\n\nمثال:\nترامب وماكرون في مطعم...\nترامب: أريد همبرغر!\nماكرون: هذا مطعم فرنسي راقي!\nترامب: إذن أريد همبرغر... بالفرنسية! 🍔😂")
        
        # قسم الإعدادات
        settings_label = ctk.CTkLabel(
            left_frame,
            text="⚙️ الإعدادات",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        settings_label.pack(pady=(15, 5))
        
        # مدة كل مشهد
        duration_frame = ctk.CTkFrame(left_frame)
        duration_frame.pack(fill="x", padx=10, pady=5)
        
        ctk.CTkLabel(
            duration_frame,
            text="مدة المشهد (ثانية):",
            font=ctk.CTkFont(size=12)
        ).pack(side="left", padx=5)
        
        self.scene_duration = ctk.CTkEntry(duration_frame, width=60)
        self.scene_duration.insert(0, "4")
        self.scene_duration.pack(side="right", padx=5)
        
        # خيار التعليق الصوتي
        if AUDIO_AVAILABLE:
            self.voice_checkbox = ctk.CTkCheckBox(
                left_frame,
                text="🎤 إضافة تعليق صوتي",
                variable=self.use_voice,
                font=ctk.CTkFont(size=12)
            )
            self.voice_checkbox.pack(pady=5)
        
        # قسم الأزرار
        buttons_label = ctk.CTkLabel(
            left_frame,
            text="📋 الخطوات",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        buttons_label.pack(pady=(15, 5))
        
        # زر توليد السيناريو
        self.btn_script = ctk.CTkButton(
            left_frame,
            text="1️⃣ تحويل النكتة لسيناريو",
            command=self.generate_script,
            height=45,
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="#4285F4",
            hover_color="#3367D6"
        )
        self.btn_script.pack(fill="x", padx=10, pady=5)
        
        # زر إنشاء الفيديو
        self.btn_video = ctk.CTkButton(
            left_frame,
            text="2️⃣ إنشاء الفيديو",
            command=self.create_video,
            height=45,
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="#34A853",
            hover_color="#2d8e47",
            state="disabled"
        )
        self.btn_video.pack(fill="x", padx=10, pady=5)
        
        # زر إرشادات TikTok
        self.btn_upload = ctk.CTkButton(
            left_frame,
            text="3️⃣ إرشادات النشر",
            command=self.show_upload_instructions,
            height=45,
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="#000000",
            hover_color="#333333",
            state="disabled"
        )
        self.btn_upload.pack(fill="x", padx=10, pady=5)
        
        # زر الكل في خطوة واحدة
        self.btn_auto = ctk.CTkButton(
            left_frame,
            text="🚀 إنشاء فيديو مباشرة!",
            command=self.auto_generate,
            height=55,
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color="#9C27B0",
            hover_color="#7B1FA2"
        )
        self.btn_auto.pack(fill="x", padx=10, pady=15)
        
        # شريط التقدم
        self.progress = ctk.CTkProgressBar(left_frame)
        self.progress.pack(fill="x", padx=10, pady=5)
        self.progress.set(0)
        
        # حالة التطبيق
        self.status_label = ctk.CTkLabel(
            left_frame,
            text="✨ جاهز - اكتب نكتتك واضغط إنشاء!",
            font=ctk.CTkFont(size=11),
            text_color="gray"
        )
        self.status_label.pack(pady=5)
        
        # الجانب الأيمن - النتائج
        right_frame = ctk.CTkFrame(content_frame)
        right_frame.pack(side="right", fill="both", expand=True)
        
        results_label = ctk.CTkLabel(
            right_frame,
            text="📊 السجلات والنتائج",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        results_label.pack(pady=10)
        
        # منطقة النص
        self.results_text = ctk.CTkTextbox(
            right_frame,
            font=ctk.CTkFont(size=11),
            wrap="word"
        )
        self.results_text.pack(fill="both", expand=True, padx=10, pady=10)
        
        # رسالة ترحيب
        self.log("🎉 مرحباً بك!")
        self.log("📌 اكتب نكتتك في الحقل على اليسار")
        self.log("📌 اضغط '🚀 إنشاء فيديو مباشرة!' لإنشاء الفيديو")
        self.log("\n💡 Gemini سيحول نكتتك إلى فيديو رسوم متحركة!")
        
    def log(self, message):
        """إضافة رسالة"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.results_text.insert("end", f"[{timestamp}] {message}\n")
        self.results_text.see("end")
        self.update()
    
    def update_status(self, status, progress=None):
        """تحديث الحالة"""
        self.status_label.configure(text=status)
        if progress is not None:
            self.progress.set(progress)
        self.update()
    
    def get_joke_text(self):
        """الحصول على نص النكتة"""
        text = self.joke_input.get("1.0", "end").strip()
        if "اكتب نكتتك هنا" in text:
            return ""
        return text
    
    def generate_script(self):
        """تحويل النكتة إلى سيناريو"""
        joke = self.get_joke_text()
        if not joke:
            messagebox.showwarning("تنبيه", "اكتب نكتتك أولاً!")
            return
        
        def task():
            try:
                self.update_status("🤖 Gemini يحول النكتة لسيناريو...", 0.3)
                self.log("\n" + "="*40)
                self.log(f"📝 النكتة: {joke[:100]}...")
                
                analyzer = GeminiAnalyzer()
                
                prompt = f"""
                حول هذه النكتة إلى سيناريو فيديو TikTok قصير (30 ثانية):
                
                النكتة:
                {joke}
                
                المطلوب:
                - قسّم النكتة إلى 3-5 مشاهد
                - كل مشهد يبدأ بـ "🎬 المشهد X:"
                - أضف وصف للشخصيات والحركات
                - اجعلها مناسبة لرسوم متحركة كوميدية
                - إذا ذكرت ترامب أو ماكرون، اجعلهما الشخصيات الرئيسية
                
                اكتب بالعربية.
                """
                
                self.script_result = analyzer.model.generate_content(prompt).text
                
                self.log("\n🎬 السيناريو:")
                self.log(self.script_result)
                
                self.btn_video.configure(state="normal")
                self.update_status("✅ السيناريو جاهز!", 0.5)
                
            except Exception as e:
                self.log(f"❌ خطأ: {str(e)}")
                self.update_status("❌ خطأ", 0)
                messagebox.showerror("خطأ", f"تأكد من GEMINI_API_KEY\n\n{str(e)}")
        
        threading.Thread(target=task, daemon=True).start()
    
    def create_video(self):
        """إنشاء الفيديو"""
        if not self.script_result:
            messagebox.showwarning("تنبيه", "ولّد السيناريو أولاً!")
            return
        
        def task():
            try:
                self.update_status("🎥 إنشاء الفيديو...", 0.7)
                self.log("\n🎬 بدء إنشاء الفيديو...")
                
                creator = VideoCreator()
                duration = int(self.scene_duration.get())
                
                audio_path = None
                if AUDIO_AVAILABLE and self.use_voice.get():
                    self.log("🎤 توليد الصوت...")
                    audio_gen = AudioGenerator()
                    audio_path = audio_gen.generate_voice_over(
                        self.script_result[:500],
                        voice_type='comedy',
                        output_path='output/voiceover.mp3'
                    )
                
                self.video_path = creator.create_video_from_script(
                    self.script_result,
                    duration_per_scene=duration,
                    audio_path=audio_path
                )
                
                if self.video_path:
                    self.log(f"\n✅ تم إنشاء الفيديو!")
                    self.log(f"📁 {self.video_path}")
                    
                    self.btn_upload.configure(state="normal")
                    self.update_status("✅ الفيديو جاهز!", 1.0)
                    
                    messagebox.showinfo("🎉 نجاح!", f"الفيديو جاهز!\n\n{self.video_path}")
                    
            except Exception as e:
                self.log(f"❌ خطأ: {str(e)}")
                self.update_status("❌ خطأ", 0.5)
        
        threading.Thread(target=task, daemon=True).start()
    
    def auto_generate(self):
        """إنشاء تلقائي من النكتة مباشرة"""
        joke = self.get_joke_text()
        if not joke:
            messagebox.showwarning("تنبيه", "اكتب نكتتك أولاً!")
            return
        
        def task():
            try:
                # الخطوة 1
                self.update_status("🤖 1/2: تحويل النكتة لسيناريو...", 0.2)
                self.log("\n" + "="*40)
                self.log("🚀 إنشاء تلقائي...")
                self.log(f"📝 النكتة: {joke[:80]}...")
                
                analyzer = GeminiAnalyzer()
                
                prompt = f"""
                حول هذه النكتة إلى سيناريو فيديو TikTok مضحك:
                
                {joke}
                
                المطلوب:
                - 3-5 مشاهد قصيرة
                - كل مشهد يبدأ بـ "🎬 المشهد"
                - وصف للشخصيات (ترامب برتقالي، ماكرون فرنسي أنيق)
                - حوارات مضحكة
                
                اكتب بالعربية.
                """
                
                self.script_result = analyzer.model.generate_content(prompt).text
                self.log("\n📝 تم توليد السيناريو!")
                
                # الخطوة 2
                self.update_status("🎥 2/2: إنشاء الفيديو...", 0.5)
                self.log("🎬 إنشاء الفيديو...")
                
                creator = VideoCreator()
                duration = int(self.scene_duration.get())
                
                self.video_path = creator.create_video_from_script(
                    self.script_result,
                    duration_per_scene=duration
                )
                
                if self.video_path:
                    self.log(f"\n✅ الفيديو جاهز!")
                    self.log(f"📁 {self.video_path}")
                    
                    self.btn_video.configure(state="normal")
                    self.btn_upload.configure(state="normal")
                    self.update_status("✅ تم بنجاح!", 1.0)
                    
                    messagebox.showinfo("🎉 نجاح!", f"الفيديو جاهز!\n\n{self.video_path}")
                    
            except Exception as e:
                self.log(f"❌ خطأ: {str(e)}")
                self.update_status("❌ خطأ", 0)
                messagebox.showerror("خطأ", str(e))
        
        threading.Thread(target=task, daemon=True).start()
    
    def show_upload_instructions(self):
        """إرشادات النشر"""
        if not self.video_path:
            return
        
        self.log("\n" + "="*40)
        self.log("📱 إرشادات النشر على TikTok:")
        self.log(f"📁 الفيديو: {self.video_path}")
        self.log("\n1️⃣ انقل الفيديو لهاتفك")
        self.log("2️⃣ افتح TikTok واضغط +")
        self.log("3️⃣ اختر الفيديو")
        self.log("4️⃣ أضف هاشتاجات: #funny #trump #macron")
        self.log("5️⃣ انشر! 🚀")
        
        messagebox.showinfo("📱 TikTok", f"الفيديو جاهز للنشر!\n\n{self.video_path}")

def main():
    app = TikTokCreatorApp()
    app.mainloop()

if __name__ == "__main__":
    main()
