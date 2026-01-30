import schedule
import time
import os
from datetime import datetime
from dotenv import load_dotenv
import pytz
from plyer import notification

# استيراد الوحدات المخصصة
from twitter_scraper import TwitterScraper
from gemini_analyzer import GeminiAnalyzer
from video_creator import VideoCreator
from audio_generator import AudioGenerator
from tiktok_uploader import TikTokUploader

load_dotenv()

class AutoScheduler:
    def __init__(self):
        """تهيئة الجدولة التلقائية"""
        self.enabled = os.getenv('AUTO_SCHEDULE_ENABLED', 'false').lower() == 'true'
        self.schedule_time = os.getenv('SCHEDULE_TIME', '19:00')  # 7 PM
        self.timezone = os.getenv('TIMEZONE', 'Africa/Algiers')
        
        # الوحدات
        self.scraper = None
        self.analyzer = None
        self.video_creator = None
        self.audio_gen = None
        self.uploader = None
        
        print(f"⏰ الجدولة التلقائية: {'مفعّلة' if self.enabled else 'معطّلة'}")
        if self.enabled:
            print(f"📅 الوقت المحدد: {self.schedule_time} ({self.timezone})")
    
    def initialize_modules(self):
        """تهيئة جميع الوحدات"""
        try:
            print("🔧 تهيئة الوحدات...")
            self.scraper = TwitterScraper()
            self.analyzer = GeminiAnalyzer()
            self.video_creator = VideoCreator()
            self.audio_gen = AudioGenerator()
            self.uploader = TikTokUploader()
            print("✅ تم تهيئة جميع الوحدات")
            return True
        except Exception as e:
            print(f"❌ خطأ في تهيئة الوحدات: {str(e)}")
            return False
    
    def create_daily_video(self):
        """إنشاء فيديو يومي تلقائياً"""
        try:
            print("\n" + "="*60)
            print(f"🎬 بدء إنشاء الفيديو اليومي - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("="*60 + "\n")
            
            # 1. جمع التغريدات
            print("📥 الخطوة 1/5: جمع التغريدات...")
            tweets_data = self.scraper.search_trump_macron_jokes(max_tweets=30)
            
            if not tweets_data:
                self.send_notification(
                    "فشل جمع التغريدات",
                    "لم يتم العثور على تغريدات. تحقق من إعدادات API."
                )
                return False
            
            print(f"✅ تم جمع {len(tweets_data)} تغريدة")
            
            # 2. تحليل التغريدات
            print("\n🤖 الخطوة 2/5: تحليل التغريدات بـ Gemini AI...")
            formatted_tweets = self.scraper.format_tweets_for_analysis(tweets_data)
            analysis_result = self.analyzer.analyze_tweets(formatted_tweets)
            print("✅ اكتمل التحليل")
            
            # 3. توليد السيناريو
            print("\n✍️ الخطوة 3/5: توليد السيناريو...")
            script_result = self.analyzer.generate_video_script(analysis_result)
            print("✅ تم توليد السيناريو")
            
            # 4. توليد التعليق الصوتي
            print("\n🎤 الخطوة 4/5: توليد التعليق الصوتي...")
            audio_path = None
            
            # استخراج نص للتعليق الصوتي
            voice_text = self._extract_voice_text(script_result)
            if voice_text and self.audio_gen.client:
                audio_path = self.audio_gen.generate_voice_over(
                    voice_text,
                    voice_type='comedy',
                    output_path='output/daily_voiceover.mp3'
                )
                if audio_path:
                    print("✅ تم توليد التعليق الصوتي")
                else:
                    print("⚠️ تخطي التعليق الصوتي")
            else:
                print("⚠️ تخطي التعليق الصوتي (غير متاح)")
            
            # 5. إنشاء الفيديو
            print("\n🎥 الخطوة 5/5: إنشاء الفيديو...")
            video_path = self.video_creator.create_video_from_script(
                script_result,
                duration_per_scene=4,
                audio_path=audio_path
            )
            
            if video_path:
                print(f"\n✅ نجح إنشاء الفيديو اليومي!")
                print(f"📁 المسار: {video_path}")
                
                # إرسال إشعار
                self.send_notification(
                    "✅ الفيديو جاهز!",
                    f"تم إنشاء فيديو TikTok بنجاح!\nالمسار: {video_path}"
                )
                
                # عرض إرشادات الرفع
                print("\n" + "="*60)
                print("📱 الفيديو جاهز للنشر على TikTok!")
                print("="*60)
                
                caption = "فيديو مضحك عن ترامب وماكرون! 😂🎭"
                self.uploader.upload_video(video_path, caption)
                
                return True
            else:
                self.send_notification(
                    "❌ فشل إنشاء الفيديو",
                    "حدث خطأ أثناء إنشاء الفيديو. راجع السجلات."
                )
                return False
                
        except Exception as e:
            print(f"\n❌ خطأ في إنشاء الفيديو اليومي: {str(e)}")
            self.send_notification(
                "❌ خطأ",
                f"حدث خطأ: {str(e)}"
            )
            return False
    
    def _extract_voice_text(self, script):
        """استخراج نص مناسب للتعليق الصوتي من السيناريو"""
        lines = []
        for line in script.split('\n'):
            line = line.strip()
            # تجاهل العناوين والأوصاف الفنية
            if (line and 
                not line.startswith('🎬') and 
                not line.startswith('SCENE:') and
                not line.startswith('مشهد:') and
                not line.startswith('الخلفية:') and
                not line.startswith('الحركة:') and
                not 'الموسيقى' in line and
                not 'التأثيرات' in line):
                lines.append(line)
        
        # أخذ أول 200 كلمة تقريباً (حوالي 60 ثانية)
        text = ' '.join(lines)
        words = text.split()
        if len(words) > 200:
            text = ' '.join(words[:200]) + '...'
        
        return text
    
    def send_notification(self, title, message):
        """إرسال إشعار إلى النظام"""
        try:
            notification.notify(
                title=title,
                message=message,
                app_name='TikTok Creator',
                timeout=10
            )
        except Exception as e:
            print(f"⚠️ تعذر إرسال الإشعار: {str(e)}")
    
    def start_scheduler(self):
        """بدء الجدولة التلقائية"""
        if not self.enabled:
            print("⚠️ الجدولة التلقائية معطّلة")
            return
        
        if not self.initialize_modules():
            print("❌ فشل تهيئة الوحدات. لن يتم بدء الجدولة.")
            return
        
        # جدولة المهمة اليومية
        schedule.every().day.at(self.schedule_time).do(self.create_daily_video)
        
        print(f"\n✅ تم تفعيل الجدولة التلقائية")
        print(f"⏰ سيتم إنشاء فيديو يومياً في الساعة {self.schedule_time}")
        print(f"📍 المنطقة الزمنية: {self.timezone}")
        print("\n💡 اضغط Ctrl+C للإيقاف\n")
        
        # إرسال إشعار بالتفعيل
        self.send_notification(
            "✅ الجدولة مفعّلة",
            f"سيتم إنشاء فيديو يومياً في {self.schedule_time}"
        )
        
        # تشغيل الحلقة
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # فحص كل دقيقة
        except KeyboardInterrupt:
            print("\n\n⏹️ تم إيقاف الجدولة التلقائية")
            self.send_notification(
                "⏹️ توقف الجدولة",
                "تم إيقاف الجدولة التلقائية"
            )
    
    def run_now(self):
        """تشغيل فوري (للاختبار)"""
        print("🚀 تشغيل فوري...")
        if not self.initialize_modules():
            print("❌ فشل تهيئة الوحدات")
            return False
        
        return self.create_daily_video()

def main():
    """نقطة الدخول الرئيسية"""
    import sys
    
    scheduler = AutoScheduler()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--now':
        # تشغيل فوري
        scheduler.run_now()
    else:
        # بدء الجدولة
        scheduler.start_scheduler()

if __name__ == "__main__":
    main()
