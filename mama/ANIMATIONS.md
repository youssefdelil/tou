# 🎨 دليل الأنيميشن - موقع MAMA

## الأنيميشن المضافة ✨

### 1. **أنيميشن الدخول (Entrance Animations)**

#### Hero Section
- ✅ **Navbar**: ينزلق من الأعلى (fadeInDown)
- ✅ **Hero Content**: يدخل من اليسار (fadeInLeft)
- ✅ **Hero Image**: يدخل من اليمين (fadeInRight)
- ✅ **العنوان**: يظهر تدريجياً من الأسفل
- ✅ **الأزرار**: تظهر بتأخير متتابع

#### Features Section
- ✅ **البطاقات**: تظهر بحركة Scale In
- ✅ **الأيقونات**: تدور أثناء الظهور (rotateIn)
- ✅ **تأخير متتابع**: كل بطاقة تظهر بعد الأخرى

#### Products Section
- ✅ **العنوان**: يظهر من الأعلى
- ✅ **أزرار الفلترة**: تقفز للظهور (bounceIn)
- ✅ **بطاقات المنتجات**: تظهر بتأخير متتابع

### 2. **أنيميشن التفاعل (Hover Animations)**

#### الأزرار
```css
- تأثير Ripple عند الضغط
- تكبير وارتفاع عند التمرير
- توهج متحرك (Pulse Glow)
- تدرج لوني متحرك
```

#### بطاقات المنتجات
```css
- ارتفاع 15px عند التمرير
- تكبير بنسبة 1.02
- تأثير overlay ملون
- تكبير الصورة بالداخل
```

#### الأيقونات
```css
- تكبير وتدوير عند التمرير
- الأيقونات الاجتماعية تدور 360°
- تأثير Bounce على الضغط
```

### 3. **أنيميشن الحركة المستمرة (Continuous Animations)**

#### WhatsApp Button
```css
- حركة طفو (Floating) مستمرة
- توهج نابض (Pulse Glow)
- ظهور بحركة Bounce
```

#### الخلفية
```css
- تدرج لوني متحرك
- جزيئات عائمة
- أشكال نابضة
```

#### النصوص
```css
- تدرج لوني متحرك للعناوين
- تأثير Shimmer على الروابط
```

### 4. **أنيميشن التمرير (Scroll Animations)**

```javascript
// العناصر تظهر عند التمرير إليها
- Scroll Reveal للأقسام
- تحديث شريط التنقل السفلي
- تفعيل الأنيميشن بالتدريج
```

### 5. **أنيميشن الهاتف المحمول**

#### Bottom Navigation
```css
- يظهر من الأسفل (slideInUp)
- تأثير Heartbeat عند التفعيل
- تأثير Scale عند الضغط
```

#### Modal
```css
- يظهر بحركة Zoom In
- يخرج من الأسفل على الهاتف
- حركة سلسة للإغلاق
```

### 6. **أنيميشن خاصة**

#### Toast Notifications
```css
- يظهر من الأسفل
- يختفي تلقائياً بعد 3 ثوان
- تأثير Fade Out
```

#### Loading States
```css
- Skeleton Shimmer للتحميل
- Spinner دوار
- Progress Bar متحرك
```

#### Success States
```css
- Checkmark متحرك
- Confetti effect
- تأثير احتفالي
```

## 🎯 التوقيتات (Timing)

### سرعة الأنيميشن
```css
- سريع: 0.3s (للتفاعلات)
- متوسط: 0.6s (للدخول)
- بطيء: 1s+ (للحركات المستمرة)
```

### التأخير (Delays)
```css
- عناصر Hero: 0.2s - 0.7s
- بطاقات Features: 0.1s - 0.3s
- بطاقات Products: 0.1s - 0.6s
```

### Easing Functions
```css
- ease-out: للدخول
- ease-in-out: للحركات المستمرة
- cubic-bezier: للحركات المخصصة
```

## 📱 التوافق

### المتصفحات
- ✅ Chrome/Edge (Chromium)
- ✅ Firefox
- ✅ Safari
- ✅ Opera

### الأجهزة
- ✅ Desktop
- ✅ Tablet
- ✅ Mobile
- ✅ Touch Devices

## ♿ إمكانية الوصول

### Reduced Motion
```css
@media (prefers-reduced-motion: reduce) {
    /* جميع الأنيميشن تتوقف تلقائياً */
    /* للمستخدمين الذين يفضلون تقليل الحركة */
}
```

## 🎨 التخصيص

### تغيير السرعة
```css
/* في style.css */
:root {
    --animation-speed: 0.6s; /* غيّر هذه القيمة */
}
```

### تعطيل أنيميشن معينة
```css
/* أزل أو علّق على السطر */
.element {
    /* animation: fadeIn 0.6s; */
}
```

### إضافة أنيميشن جديدة
```css
@keyframes myAnimation {
    from { /* حالة البداية */ }
    to { /* حالة النهاية */ }
}

.my-element {
    animation: myAnimation 1s ease-out;
}
```

## 🚀 الأداء

### تحسينات
- ✅ استخدام `transform` بدلاً من `position`
- ✅ استخدام `opacity` للشفافية
- ✅ تفعيل GPU acceleration
- ✅ تقليل عدد الأنيميشن المتزامنة

### نصائح
```css
/* استخدم will-change للعناصر المتحركة */
.animated-element {
    will-change: transform, opacity;
}

/* أزل will-change بعد انتهاء الأنيميشن */
.animated-element.done {
    will-change: auto;
}
```

## 📊 قائمة الأنيميشن الكاملة

### Keyframes المتوفرة
1. fadeInUp
2. fadeInDown
3. fadeInLeft
4. fadeInRight
5. scaleIn
6. rotateIn
7. bounceIn
8. shake
9. pulseGlow
10. gradientShift
11. floating
12. slideInLeft
13. slideInRight
14. zoomIn
15. flipIn
16. shimmer
17. heartbeat
18. spin
19. confetti-fall
20. neonFlicker

### Classes المتوفرة
- `.scroll-reveal` - للظهور عند التمرير
- `.stagger-fade` - للظهور المتتابع
- `.neon-glow` - للتوهج النيوني
- `.loading-spinner` - للتحميل
- `.success-checkmark` - لعلامة النجاح

## 🎬 أمثلة الاستخدام

### مثال 1: إضافة أنيميشن لعنصر جديد
```html
<div class="my-card" style="animation: fadeInUp 0.6s ease-out;">
    المحتوى
</div>
```

### مثال 2: أنيميشن عند التمرير
```html
<div class="scroll-reveal">
    سيظهر عند التمرير إليه
</div>
```

### مثال 3: قائمة متتابعة
```html
<ul class="stagger-fade">
    <li>عنصر 1</li>
    <li>عنصر 2</li>
    <li>عنصر 3</li>
</ul>
```

---

**✨ استمتع بالأنيميشن الجميلة!**

للمزيد من التخصيص، راجع ملف `css/style.css` و `css/customer.css`
