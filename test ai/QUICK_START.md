# 🚀 دليل البدء السريع - Quick Start Guide

## 📦 المتطلبات / Requirements

### للتجميع والتشغيل:
- ✅ **مترجم C++17** أو أحدث:
  - **Windows**: MinGW-w64 أو MSVC (Visual Studio)
  - **Linux**: GCC 7+ أو Clang 5+
  - **macOS**: Clang (Xcode Command Line Tools)

### للتصور (اختياري):
- ✅ **Python 3.7+**
- ✅ **المكتبات**:
  ```bash
  pip install pandas matplotlib numpy
  ```

---

## ⚡ البدء السريع / Quick Start

### الطريقة 1️⃣: استخدام Batch Script (Windows)

```cmd
compile_and_run.bat
```

### الطريقة 2️⃣: استخدام Makefile

```bash
# تجميع وتشغيل
make run

# سير العمل الكامل (تجميع + تشغيل + تصور)
make complete
```

### الطريقة 3️⃣: يدوياً

#### Windows (MinGW):
```cmd
g++ -std=c++17 -O3 -Wall chaotic_system.cpp -o chaotic_system.exe
chaotic_system.exe
```

#### Windows (MSVC):
```cmd
cl /std:c++17 /O2 /EHsc chaotic_system.cpp
chaotic_system.exe
```

#### Linux/macOS:
```bash
g++ -std=c++17 -O3 -Wall chaotic_system.cpp -o chaotic_system
./chaotic_system
```

---

## 📊 تصور النتائج / Visualize Results

بعد تشغيل المحاكاة:

```bash
python visualize_chaos.py
```

سيتم إنشاء:
- ✅ `summary_analysis.png` - تحليل شامل
- ✅ `trajectory.png` - مسار البندول
- ✅ `phase_space.png` - فضاء الطور
- ✅ `energy_conservation.png` - الحفاظ على الطاقة
- ✅ `angular_velocities.png` - السرعات الزاوية
- ✅ `angles.png` - الزوايا عبر الزمن

---

## 🎮 تخصيص المحاكاة / Customize Simulation

### تغيير الشروط الابتدائية:

افتح `chaotic_system.cpp` وعدّل:

```cpp
// السطر ~370
long double theta1_initial = M_PI / 2.0L;    // 90 درجة
long double theta2_initial = M_PI / 2.0L;    // 90 درجة

// جرب قيم مختلفة:
// M_PI / 4.0L   = 45 درجة
// M_PI / 3.0L   = 60 درجة
// M_PI          = 180 درجة
```

### تغيير معاملات المحاكاة:

```cpp
// السطر ~375
const long double dt = 0.001L;           // خطوة زمنية (أصغر = أدق)
const long double totalTime = 20.0L;     // مدة المحاكاة (بالثواني)
const int outputInterval = 100;          // تكرار الحفظ
```

### تغيير معاملات الموائع:

```cpp
// في class Parameters (السطر ~80)
rho(1.225L)    // كثافة الهواء (جرب 1000.0L للماء!)
Cd(0.47L)      // معامل السحب (جرب 2.0L لمقاومة أعلى)
mu(1.81e-5L)   // اللزوجة (جرب 1e-3L للماء)
```

---

## 🧪 تجارب مقترحة / Suggested Experiments

### 1. اختبار الحساسية للشروط الابتدائية

قم بتشغيل المحاكاة مرتين بفرق صغير جداً:

**المحاكاة الأولى:**
```cpp
system.initialize(M_PI / 2.0L, M_PI / 2.0L);
```

**المحاكاة الثانية:**
```cpp
system.initialize(M_PI / 2.0L + 1e-10L, M_PI / 2.0L);
```

احفظ المخرجات بأسماء مختلفة وقارن المسارات!

### 2. محاكاة في وسط مختلف

**في الهواء (الافتراضي):**
```cpp
rho(1.225L)    // كثافة الهواء
mu(1.81e-5L)   // لزوجة الهواء
```

**في الماء:**
```cpp
rho(1000.0L)   // كثافة الماء
mu(1e-3L)      // لزوجة الماء
```

### 3. مقارنة دقة الخطوات الزمنية

| dt | الدقة | السرعة | الاستخدام |
|----|-------|--------|-----------|
| 0.1 | منخفضة | سريع جداً | اختبار سريع |
| 0.01 | متوسطة | سريع | عام |
| 0.001 | عالية | متوسط | **موصى به** |
| 0.0001 | عالية جداً | بطيء | دقة قصوى |

---

## 📈 فهم المخرجات / Understanding Output

### ملف CSV:

```csv
Time,Theta1,Theta2,Omega1,Omega2,X1,Y1,X2,Y2,Energy
0.000,1.571,1.571,0.000,0.000,1.000,0.000,2.000,0.000,19.620
```

- **Time**: الوقت (ثانية)
- **Theta1, Theta2**: الزوايا (راديان)
- **Omega1, Omega2**: السرعات الزاوية (راديان/ثانية)
- **X1, Y1**: إحداثيات البندول الأول
- **X2, Y2**: إحداثيات البندول الثاني
- **Energy**: الطاقة الكلية (جول)

### مخرجات الشاشة:

```
Time: 0.0000000000 s
θ₁: 1.5707963268 rad, θ₂: 1.5707963268 rad
ω₁: 0.0000000000 rad/s, ω₂: 0.0000000000 rad/s
Total Energy: 19.6200000000 J
```

---

## 🐛 حل المشاكل / Troubleshooting

### ❌ "g++ is not recognized"

**الحل:**
1. قم بتثبيت MinGW-w64: https://www.mingw-w64.org/
2. أو استخدم MSVC من Visual Studio
3. أو استخدم مترجم عبر الإنترنت: https://godbolt.org/

### ❌ "Python not found"

**الحل:**
1. قم بتثبيت Python: https://www.python.org/
2. تأكد من إضافة Python إلى PATH
3. أو استخدم Anaconda: https://www.anaconda.com/

### ❌ "ModuleNotFoundError: No module named 'matplotlib'"

**الحل:**
```bash
pip install matplotlib pandas numpy
```

### ❌ "chaotic_system_output.csv not found"

**الحل:**
قم بتشغيل المحاكاة أولاً:
```bash
./chaotic_system
```

---

## 📚 الملفات في المشروع / Project Files

```
test ai/
├── chaotic_system.cpp          # الكود الرئيسي
├── README.md                   # الوثائق الشاملة
├── FLOATING_POINT_GUIDE.md     # شرح تفصيلي للأخطاء العائمة
├── QUICK_START.md              # هذا الملف
├── compile_and_run.bat         # سكريبت Windows
├── Makefile                    # للتجميع الآلي
├── visualize_chaos.py          # تصور النتائج
├── chaotic_system_output.csv   # البيانات (يُنشأ بعد التشغيل)
└── *.png                       # الرسوم البيانية (تُنشأ بعد التصور)
```

---

## 🎯 الخطوات التالية / Next Steps

1. ✅ **اقرأ** `README.md` لفهم النظام بالكامل
2. ✅ **اقرأ** `FLOATING_POINT_GUIDE.md` لفهم معالجة الأخطاء
3. ✅ **جرب** تغيير المعاملات وشاهد التأثير
4. ✅ **قارن** نتائج مختلفة
5. ✅ **تعلم** المزيد عن الأنظمة الفوضوية

---

## 💡 نصائح / Tips

- 🔹 ابدأ بمحاكاة قصيرة (5-10 ثواني) للاختبار
- 🔹 استخدم `dt = 0.001` للتوازن بين الدقة والسرعة
- 🔹 راقب `Energy Drift` - يجب أن يكون صغيراً جداً (<0.01%)
- 🔹 جرب شروط ابتدائية مختلفة لرؤية السلوك الفوضوي
- 🔹 استخدم التصور لفهم النتائج بشكل أفضل

---

## 📞 الدعم / Support

إذا واجهت مشاكل:
1. تحقق من قسم "حل المشاكل" أعلاه
2. اقرأ الوثائق في `README.md`
3. تأكد من تثبيت جميع المتطلبات

---

## 🎓 تعلم المزيد / Learn More

- **نظرية الفوضى**: https://en.wikipedia.org/wiki/Chaos_theory
- **البندول المزدوج**: https://en.wikipedia.org/wiki/Double_pendulum
- **RK4**: https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods
- **Floating Point**: https://floating-point-gui.de/

---

**استمتع بالفوضى! 🌀**
