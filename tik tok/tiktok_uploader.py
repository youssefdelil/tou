import os
from dotenv import load_dotenv

load_dotenv()

class TikTokUploader:
    def __init__(self):
        """تهيئة رافع TikTok"""
        self.session_id = os.getenv('TIKTOK_SESSION_ID')
    
    def upload_video(self, video_path, caption, hashtags=None):
        """
        رفع فيديو إلى TikTok
        
        ملاحظة: TikTok لا يوفر API رسمي للرفع التلقائي.
        هذه الوظيفة تعرض إرشادات للرفع اليدوي.
        """
        if hashtags is None:
            hashtags = ['#funny', '#trump', '#macron', '#comedy', '#viral']
        
        full_caption = f"{caption}\n\n" + " ".join(hashtags)
        
        print("\n" + "="*60)
        print("📱 إرشادات رفع الفيديو إلى TikTok")
        print("="*60)
        print(f"\n📹 مسار الفيديو: {video_path}")
        print(f"\n📝 النص المقترح:\n{full_caption}")
        print("\n🔧 خطوات الرفع:")
        print("1. افتح تطبيق TikTok على هاتفك")
        print("2. اضغط على زر '+' في الأسفل")
        print("3. اختر 'رفع' (Upload)")
        print("4. اختر الفيديو من المجلد:")
        print(f"   {os.path.abspath(video_path)}")
        print("5. أضف النص المقترح أعلاه")
        print("6. اضبط الإعدادات حسب رغبتك")
        print("7. اضغط 'نشر' (Post)")
        print("\n💡 نصائح:")
        print("- انقل الفيديو إلى هاتفك عبر USB أو السحابة")
        print("- استخدم الهاشتاجات الشائعة لزيادة الوصول")
        print("- انشر في أوقات الذروة (8-11 مساءً)")
        print("="*60 + "\n")
        
        return {
            'status': 'manual_upload_required',
            'video_path': os.path.abspath(video_path),
            'caption': full_caption,
            'instructions': 'يرجى رفع الفيديو يدوياً باستخدام تطبيق TikTok'
        }
    
    def get_upload_tips(self):
        """الحصول على نصائح لزيادة المشاهدات"""
        tips = """
        🌟 نصائح لزيادة المشاهدات على TikTok:
        
        1. ⏰ التوقيت المثالي:
           - الصباح: 6-10 صباحاً
           - المساء: 7-11 مساءً
           - عطلة نهاية الأسبوع: طوال اليوم
        
        2. #️⃣ الهاشتاجات:
           - استخدم 3-5 هاشتاجات ذات صلة
           - امزج بين الشائعة والمتخصصة
           - أضف هاشتاج فريد لعلامتك
        
        3. 🎬 جودة المحتوى:
           - أول 3 ثواني حاسمة
           - استخدم موسيقى شائعة
           - أضف تأثيرات وانتقالات
        
        4. 💬 التفاعل:
           - رد على التعليقات بسرعة
           - اطرح أسئلة في التعليق
           - شجع المشاركة
        
        5. 🔄 الاتساق:
           - انشر بانتظام (1-3 مرات يومياً)
           - حافظ على نمط محدد
           - تابع الترندات
        """
        return tips
