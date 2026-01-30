import os
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageSequenceClip, VideoFileClip, AudioFileClip, concatenate_videoclips
import numpy as np
import requests
from io import BytesIO
from dotenv import load_dotenv
import time
import warnings
warnings.filterwarnings("ignore")

load_dotenv()

class VideoCreator:
    def __init__(self):
        """تهيئة منشئ الفيديو"""
        self.output_dir = "output"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        # التحقق من توفر Veo API (سيتم تفعيله لاحقاً)
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key:
            self.veo_available = False  # معطل حالياً حتى يتوفر Veo
            print("✅ سيتم استخدام الرسوم المتحركة المحسّنة")
        else:
            self.veo_available = False
            print("⚠️ Veo API غير متاح - سيتم استخدام الرسوم البسيطة")
    
    def generate_video_with_veo(self, prompt, duration=5, output_path=None):
        """
        توليد فيديو باستخدام Veo API
        
        Args:
            prompt: وصف الفيديو المطلوب
            duration: مدة الفيديو بالثواني (5-8 ثواني)
            output_path: مسار حفظ الفيديو
        
        Returns:
            مسار الفيديو المولد أو None
        """
        if not self.veo_available:
            return None
        
        try:
            if output_path is None:
                output_path = os.path.join(self.output_dir, f"veo_scene_{int(time.time())}.mp4")
            
            print(f"🎬 توليد فيديو: {prompt[:50]}...")
            
            # حالياً نستخدم الرسوم المتحركة المحسّنة
            # سيتم تفعيل Veo API عند توفره
            return self._generate_animated_image(prompt, duration, output_path)
            
        except Exception as e:
            print(f"❌ خطأ في توليد الفيديو: {str(e)}")
            return None
    
    def _generate_animated_image(self, prompt, duration, output_path):
        """توليد صورة متحركة كبديل لـ Veo"""
        try:
            # إنشاء إطارات متحركة بناءً على الـ prompt
            frames = []
            fps = 24
            total_frames = int(duration * fps)
            
            # ألوان ديناميكية
            colors = [
                (135, 206, 250),  # أزرق سماوي
                (255, 182, 193),  # وردي
                (144, 238, 144),  # أخضر فاتح
                (255, 218, 185),  # خوخي
            ]
            
            for i in range(total_frames):
                # تأثير تدرج الألوان
                color_idx = int((i / total_frames) * len(colors))
                color_idx = min(color_idx, len(colors) - 1)
                
                frame = self.create_enhanced_cartoon_frame(
                    prompt,
                    i,
                    total_frames,
                    bg_color=colors[color_idx]
                )
                frames.append(frame)
            
            # إنشاء فيديو من الإطارات
            clip = ImageSequenceClip(frames, fps=fps)
            clip.write_videofile(output_path, codec='libx264', audio=False)
            
            return output_path
            
        except Exception as e:
            print(f"❌ خطأ في توليد الصورة المتحركة: {str(e)}")
            return None
    
    def create_enhanced_cartoon_frame(self, text, frame_num, total_frames, 
                                     bg_color=(135, 206, 250)):
        """إنشاء إطار رسوم متحركة محسّن"""
        width, height = 1080, 1920
        img = Image.new('RGB', (width, height), bg_color)
        draw = ImageDraw.Draw(img)
        
        # محاولة تحميل خط عربي أفضل
        try:
            font_large = ImageFont.truetype("arial.ttf", 70)
            font_medium = ImageFont.truetype("arial.ttf", 50)
            font_small = ImageFont.truetype("arial.ttf", 35)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # رسم إطار زخرفي متحرك
        border_width = 20
        animation_offset = int((frame_num / total_frames) * 50)
        
        draw.rectangle(
            [(border_width + animation_offset, border_width + animation_offset), 
             (width - border_width - animation_offset, height - border_width - animation_offset)],
            outline=(255, 215, 0),
            width=15
        )
        
        # رسم شخصيات محسّنة
        center_y = height // 3
        
        # تأثير حركة بسيط
        bounce = int(np.sin(frame_num / total_frames * 2 * np.pi) * 20)
        
        if "trump" in text.lower() or "ترامب" in text:
            # شخصية ترامب محسّنة
            x, y = 200, center_y + bounce
            # الرأس
            draw.ellipse([(x, y), (x+200, y+200)], fill=(255, 140, 0))
            # الشعر
            draw.ellipse([(x+20, y-30), (x+180, y+50)], fill=(255, 200, 0))
            # العيون
            draw.ellipse([(x+50, y+70), (x+80, y+100)], fill=(255, 255, 255))
            draw.ellipse([(x+120, y+70), (x+150, y+100)], fill=(255, 255, 255))
            draw.ellipse([(x+60, y+80), (x+70, y+90)], fill=(0, 0, 0))
            draw.ellipse([(x+130, y+80), (x+140, y+90)], fill=(0, 0, 0))
            # الفم
            draw.arc([(x+60, y+120), (x+140, y+160)], 0, 180, fill=(0, 0, 0), width=5)
            # ربطة العنق
            draw.polygon([(x+90, y+200), (x+110, y+200), (x+100, y+280)], fill=(255, 0, 0))
        
        if "macron" in text.lower() or "ماكرون" in text:
            # شخصية ماكرون محسّنة
            x, y = 680, center_y - bounce
            # الرأس
            draw.ellipse([(x, y), (x+200, y+200)], fill=(255, 220, 177))
            # الشعر
            draw.ellipse([(x+30, y-20), (x+170, y+60)], fill=(101, 67, 33))
            # العيون
            draw.ellipse([(x+50, y+70), (x+80, y+100)], fill=(255, 255, 255))
            draw.ellipse([(x+120, y+70), (x+150, y+100)], fill=(255, 255, 255))
            draw.ellipse([(x+60, y+80), (x+70, y+90)], fill=(0, 100, 200))
            draw.ellipse([(x+130, y+80), (x+140, y+90)], fill=(0, 100, 200))
            # الابتسامة
            draw.arc([(x+60, y+120), (x+140, y+160)], 0, 180, fill=(200, 0, 0), width=5)
            # البدلة
            draw.rectangle([(x+50, y+200), (x+150, y+300)], fill=(0, 0, 100))
        
        # إضافة النص مع تأثيرات
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            current_line.append(word)
            test_line = ' '.join(current_line)
            bbox = draw.textbbox((0, 0), test_line, font=font_medium)
            if bbox[2] - bbox[0] > width - 100:
                current_line.pop()
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # رسم النص في الأسفل مع تأثير ظل
        y_text = height - 450
        for line in lines[:3]:  # حد أقصى 3 أسطر
            bbox = draw.textbbox((0, 0), line, font=font_medium)
            text_width = bbox[2] - bbox[0]
            x_text = (width - text_width) // 2
            
            # ظل متعدد الطبقات
            for offset in range(5, 0, -1):
                shadow_alpha = int(255 * (offset / 5))
                draw.text((x_text + offset, y_text + offset), line, 
                         fill=(0, 0, 0, shadow_alpha), font=font_medium)
            
            # النص الأصلي
            draw.text((x_text, y_text), line, fill=(255, 255, 255), font=font_medium)
            y_text += 70
        
        # إضافة عناصر ديكور
        # نجوم متلألئة
        for _ in range(5):
            star_x = np.random.randint(50, width - 50)
            star_y = np.random.randint(50, 300)
            star_size = np.random.randint(10, 30)
            alpha = int(np.sin(frame_num / total_frames * 4 * np.pi + _) * 127 + 128)
            draw.ellipse(
                [(star_x, star_y), (star_x + star_size, star_y + star_size)],
                fill=(255, 255, 0, alpha)
            )
        
        return np.array(img)
    
    def create_video_from_script(self, script_text, duration_per_scene=5, audio_path=None):
        """
        إنشاء فيديو من السيناريو مع دعم الصوت
        
        Args:
            script_text: نص السيناريو
            duration_per_scene: مدة كل مشهد
            audio_path: مسار الملف الصوتي (اختياري)
        """
        try:
            # تقسيم السيناريو إلى مشاهد
            scenes = self._parse_script(script_text)
            
            if not scenes:
                scenes = ["فيديو مضحك عن ترامب وماكرون! 🎭"]
            
            print(f"📹 إنشاء فيديو من {len(scenes)} مشهد...")
            
            # إنشاء مقاطع الفيديو
            clips = []
            
            for i, scene in enumerate(scenes):
                print(f"🎬 المشهد {i+1}/{len(scenes)}: {scene[:50]}...")
                
                # محاولة استخدام Veo إذا كان متاحاً
                if self.veo_available and len(scene) > 20:
                    veo_clip_path = self.generate_video_with_veo(
                        scene,
                        duration=duration_per_scene
                    )
                    if veo_clip_path:
                        clip = VideoFileClip(veo_clip_path)
                        clips.append(clip)
                        continue
                
                # استخدام الرسوم المتحركة المحسّنة
                frames = []
                fps = 24
                total_frames = int(duration_per_scene * fps)
                
                for frame_num in range(total_frames):
                    frame = self.create_enhanced_cartoon_frame(
                        scene,
                        frame_num,
                        total_frames,
                        bg_color=self._get_scene_color(i)
                    )
                    frames.append(frame)
                
                clip = ImageSequenceClip(frames, fps=fps)
                clips.append(clip)
            
            # دمج المقاطع
            final_video = concatenate_videoclips(clips, method="compose")
            
            # إضافة الصوت إذا كان متاحاً
            if audio_path and os.path.exists(audio_path):
                print("🎵 إضافة التعليق الصوتي...")
                audio = AudioFileClip(audio_path)
                # قص الصوت أو الفيديو ليتطابقا
                if audio.duration > final_video.duration:
                    audio = audio.subclip(0, final_video.duration)
                elif audio.duration < final_video.duration:
                    final_video = final_video.subclip(0, audio.duration)
                
                final_video = final_video.set_audio(audio)
            
            # حفظ الفيديو
            output_path = os.path.join(self.output_dir, "funny_video.mp4")
            print(f"💾 حفظ الفيديو النهائي...")
            
            final_video.write_videofile(
                output_path,
                fps=24,
                codec='libx264',
                audio_codec='aac' if audio_path else None,
                preset='medium',
                bitrate='5000k'
            )
            
            print(f"✅ تم إنشاء الفيديو: {output_path}")
            return output_path
        
        except Exception as e:
            print(f"❌ خطأ في إنشاء الفيديو: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
    
    def _parse_script(self, script_text):
        """تقسيم السيناريو إلى مشاهد"""
        scenes = []
        current_scene = []
        
        for line in script_text.split('\n'):
            line = line.strip()
            if line.startswith('SCENE:') or line.startswith('مشهد:') or line.startswith('🎬'):
                if current_scene:
                    scenes.append(' '.join(current_scene))
                current_scene = [line.replace('SCENE:', '').replace('مشهد:', '').replace('🎬', '').strip()]
            elif line and not line.startswith('#') and not line.startswith('//'):
                current_scene.append(line)
        
        if current_scene:
            scenes.append(' '.join(current_scene))
        
        # إذا لم يتم العثور على مشاهد، قسّم حسب الفقرات
        if not scenes:
            paragraphs = [p.strip() for p in script_text.split('\n\n') if p.strip()]
            scenes = paragraphs[:8]  # حد أقصى 8 مشاهد
        
        return scenes
    
    def _get_scene_color(self, scene_index):
        """الحصول على لون المشهد"""
        colors = [
            (135, 206, 250),  # أزرق سماوي
            (255, 182, 193),  # وردي
            (144, 238, 144),  # أخضر فاتح
            (255, 218, 185),  # خوخي
            (221, 160, 221),  # بنفسجي فاتح
            (255, 228, 181),  # موكاسين
            (176, 224, 230),  # أزرق باودر
            (255, 240, 245),  # وردي لافندر
        ]
        return colors[scene_index % len(colors)]
