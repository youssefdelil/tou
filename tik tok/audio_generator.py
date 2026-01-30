import os
from elevenlabs import VoiceSettings
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv

load_dotenv()

class AudioGenerator:
    def __init__(self):
        """تهيئة ElevenLabs API"""
        api_key = os.getenv('ELEVENLABS_API_KEY')
        if not api_key:
            print("⚠️ تحذير: لم يتم العثور على ELEVENLABS_API_KEY")
            self.client = None
        else:
            self.client = ElevenLabs(api_key=api_key)
        
        # أصوات مشابهة لترامب وماكرون
        self.voices = {
            'trump': 'pNInz6obpgDQGcFmaJgB',  # Adam (deep, authoritative)
            'macron': 'EXAVITQu4vr4xnSDxMaL',  # Antoni (smooth, European)
            'narrator': 'pqHfZKP75CvOlQylNhV4',  # Bill (professional narrator)
            'comedy': 'TxGEqnHWrfWFTfGW9XjX'   # Josh (energetic, funny)
        }
    
    def generate_voice_over(self, text, voice_type='narrator', output_path='output/voiceover.mp3'):
        """
        توليد تعليق صوتي من النص
        
        Args:
            text: النص المراد تحويله لصوت
            voice_type: نوع الصوت (trump, macron, narrator, comedy)
            output_path: مسار حفظ الملف الصوتي
        
        Returns:
            مسار الملف الصوتي أو None في حالة الفشل
        """
        if not self.client:
            print("❌ ElevenLabs API غير متاح. تخطي التعليق الصوتي.")
            return None
        
        try:
            # التأكد من وجود المجلد
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # اختيار الصوت
            voice_id = self.voices.get(voice_type, self.voices['narrator'])
            
            print(f"🎤 توليد التعليق الصوتي بصوت {voice_type}...")
            
            # توليد الصوت
            audio = self.client.generate(
                text=text,
                voice=voice_id,
                model="eleven_multilingual_v2",  # يدعم العربية والإنجليزية
                voice_settings=VoiceSettings(
                    stability=0.5,
                    similarity_boost=0.75,
                    style=0.5,
                    use_speaker_boost=True
                )
            )
            
            # حفظ الملف
            with open(output_path, 'wb') as f:
                for chunk in audio:
                    f.write(chunk)
            
            print(f"✅ تم توليد التعليق الصوتي: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"❌ خطأ في توليد التعليق الصوتي: {str(e)}")
            return None
    
    def generate_multi_voice_script(self, script_parts):
        """
        توليد تعليق صوتي متعدد الأصوات
        
        Args:
            script_parts: قائمة من القواميس مثل:
                [
                    {'text': 'Hello!', 'voice': 'trump'},
                    {'text': 'Bonjour!', 'voice': 'macron'}
                ]
        
        Returns:
            قائمة بمسارات الملفات الصوتية
        """
        audio_files = []
        
        for i, part in enumerate(script_parts):
            text = part.get('text', '')
            voice = part.get('voice', 'narrator')
            output_path = f'output/voice_part_{i}.mp3'
            
            audio_path = self.generate_voice_over(text, voice, output_path)
            if audio_path:
                audio_files.append(audio_path)
        
        return audio_files
    
    def create_comedy_dialogue(self, trump_text, macron_text):
        """
        إنشاء حوار كوميدي بين ترامب وماكرون
        
        Args:
            trump_text: نص ترامب
            macron_text: نص ماكرون
        
        Returns:
            قائمة بمسارات الملفات الصوتية
        """
        dialogue = [
            {'text': trump_text, 'voice': 'trump'},
            {'text': macron_text, 'voice': 'macron'}
        ]
        
        return self.generate_multi_voice_script(dialogue)
    
    def get_available_voices(self):
        """الحصول على قائمة الأصوات المتاحة"""
        if not self.client:
            return []
        
        try:
            voices = self.client.voices.get_all()
            return [
                {
                    'id': voice.voice_id,
                    'name': voice.name,
                    'category': voice.category
                }
                for voice in voices.voices
            ]
        except Exception as e:
            print(f"❌ خطأ في جلب الأصوات: {str(e)}")
            return []
