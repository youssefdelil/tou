import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class GeminiAnalyzer:
    def __init__(self):
        """تهيئة Gemini API"""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("يرجى إضافة GEMINI_API_KEY في ملف .env")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def analyze_tweets(self, tweets_data):
        """تحليل التغريدات واستخراج النكت"""
        try:
            prompt = f"""
            أنت محلل محتوى ذكي. قم بتحليل التغريدات التالية عن الرئيس ترامب والرئيس ماكرون:
            
            {tweets_data}
            
            المطلوب:
            1. استخرج أفضل النكت والتعليقات المضحكة
            2. حدد المواقف الساخرة والطريفة
            3. اقترح فكرة لفيديو مضحك يجمع بين الموضوعين
            4. اكتب نص قصير (30-60 ثانية) لفيديو كوميدي
            
            قدم النتيجة بتنسيق واضح ومنظم.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"خطأ في التحليل: {str(e)}"
    
    def generate_video_script(self, analysis_result):
        """توليد سيناريو فيديو مضحك"""
        try:
            prompt = f"""
            بناءً على التحليل التالي:
            
            {analysis_result}
            
            اكتب سيناريو فيديو رسوم متحركة مضحك (30-60 ثانية) يتضمن:
            1. وصف المشاهد (Scene descriptions)
            2. النص الصوتي أو التعليقات
            3. الحركات والتعبيرات المقترحة
            4. الموسيقى أو المؤثرات الصوتية المقترحة
            
            اجعل السيناريو مناسباً لـ TikTok وجذاباً للمشاهدين.
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"خطأ في توليد السيناريو: {str(e)}"
    
    def generate_scene_descriptions(self, script):
        """توليد وصف تفصيلي لكل مشهد للرسوم المتحركة"""
        try:
            prompt = f"""
            من السيناريو التالي:
            
            {script}
            
            قم بإنشاء وصف تفصيلي لكل مشهد بصيغة يمكن استخدامها لتوليد الصور:
            - وصف الشخصيات وملابسهم
            - الخلفية والبيئة
            - التعبيرات والحركات
            - الألوان والإضاءة
            
            اجعل كل وصف في سطر منفصل يبدأ بـ "SCENE:"
            """
            
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"خطأ في توليد أوصاف المشاهد: {str(e)}"
