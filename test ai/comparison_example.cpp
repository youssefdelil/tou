/*
 * مثال مقارنة: تأثير معالجة أخطاء الفاصلة العائمة
 * Comparison Example: Impact of Floating Point Error Handling
 *
 * هذا المثال يقارن بين:
 * 1. الجمع العادي vs جمع كاهان
 * 2. float vs double vs long double
 * 3. طريقة أويلر vs RK4
 */

#include <chrono>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>


// تعريف π للتوافق مع جميع المترجمات
// Define π for compatibility with all compilers
#ifndef M_PI
#define M_PI 3.14159265358979323846L
#endif

// ============================================================================
// 1. مقارنة الجمع العادي مع جمع كاهان
// ============================================================================

double normalSum(const std::vector<double> &values) {
  double sum = 0.0;
  for (const auto &value : values) {
    sum += value;
  }
  return sum;
}

double kahanSum(const std::vector<double> &values) {
  double sum = 0.0;
  double compensation = 0.0;

  for (const auto &value : values) {
    double y = value - compensation;
    double t = sum + y;
    compensation = (t - sum) - y;
    sum = t;
  }

  return sum;
}

void compareSummation() {
  std::cout << "=" << std::string(70, '=') << "\n";
  std::cout << "1. مقارنة الجمع / Summation Comparison\n";
  std::cout << "=" << std::string(70, '=') << "\n\n";

  // جمع 10 مليون رقم صغير
  const int N = 10000000;
  std::vector<double> values(N, 0.1);

  std::cout << "جمع " << N << " من الرقم 0.1\n";
  std::cout << "Summing " << N << " instances of 0.1\n\n";

  // القيمة المتوقعة
  double expected = N * 0.1;

  // الجمع العادي
  auto start = std::chrono::high_resolution_clock::now();
  double normal_result = normalSum(values);
  auto end = std::chrono::high_resolution_clock::now();
  auto normal_time =
      std::chrono::duration_cast<std::chrono::microseconds>(end - start)
          .count();

  // جمع كاهان
  start = std::chrono::high_resolution_clock::now();
  double kahan_result = kahanSum(values);
  end = std::chrono::high_resolution_clock::now();
  auto kahan_time =
      std::chrono::duration_cast<std::chrono::microseconds>(end - start)
          .count();

  // النتائج
  std::cout << std::fixed << std::setprecision(15);
  std::cout << "القيمة المتوقعة / Expected:     " << expected << "\n\n";

  std::cout << "الجمع العادي / Normal Sum:\n";
  std::cout << "  النتيجة / Result:             " << normal_result << "\n";
  std::cout << "  الخطأ / Error:                "
            << std::abs(normal_result - expected) << "\n";
  std::cout << "  الوقت / Time:                 " << normal_time << " μs\n\n";

  std::cout << "جمع كاهان / Kahan Sum:\n";
  std::cout << "  النتيجة / Result:             " << kahan_result << "\n";
  std::cout << "  الخطأ / Error:                "
            << std::abs(kahan_result - expected) << "\n";
  std::cout << "  الوقت / Time:                 " << kahan_time << " μs\n\n";

  double improvement =
      std::abs(normal_result - expected) / std::abs(kahan_result - expected);
  std::cout << "🎯 التحسن في الدقة / Accuracy Improvement: " << improvement
            << "x\n";
  std::cout << "⏱️  التكلفة الزمنية / Time Overhead: "
            << (double)kahan_time / normal_time << "x\n\n";
}

// ============================================================================
// 2. مقارنة أنواع البيانات (float vs double vs long double)
// ============================================================================

template <typename T> void testPrecision(const std::string &type_name) {
  std::cout << "\n" << type_name << ":\n";
  std::cout << "  الحجم / Size: " << sizeof(T) << " bytes\n";

  // اختبار 1: جمع متكرر
  T sum = 0;
  for (int i = 0; i < 1000000; i++) {
    sum += static_cast<T>(0.1);
  }

  std::cout << std::fixed << std::setprecision(20);
  std::cout << "  جمع 1M × 0.1 = " << sum << "\n";
  std::cout << "  الخطأ / Error = " << std::abs(sum - 100000.0) << "\n";

  // اختبار 2: دقة التمثيل
  T pi = static_cast<T>(M_PI);
  std::cout << "  π = " << pi << "\n";
}

void comparePrecision() {
  std::cout << "=" << std::string(70, '=') << "\n";
  std::cout << "2. مقارنة الدقة / Precision Comparison\n";
  std::cout << "=" << std::string(70, '=') << "\n";

  testPrecision<float>("float (32-bit)");
  testPrecision<double>("double (64-bit)");
  testPrecision<long double>("long double (80-bit)");

  std::cout << "\n";
}

// ============================================================================
// 3. مقارنة طرق التكامل (Euler vs RK4)
// ============================================================================

// معادلة بسيطة: dy/dt = -y (الحل التحليلي: y = e^(-t))
double derivative(double t, double y) {
  (void)t; // unused
  return -y;
}

double exactSolution(double t) { return std::exp(-t); }

// طريقة أويلر
double eulerMethod(double y0, double dt, double t_final) {
  double y = y0;
  double t = 0.0;

  while (t < t_final) {
    y = y + dt * derivative(t, y);
    t += dt;
  }

  return y;
}

// طريقة RK4
double rk4Method(double y0, double dt, double t_final) {
  double y = y0;
  double t = 0.0;

  while (t < t_final) {
    double k1 = derivative(t, y);
    double k2 = derivative(t + dt / 2, y + dt * k1 / 2);
    double k3 = derivative(t + dt / 2, y + dt * k2 / 2);
    double k4 = derivative(t + dt, y + dt * k3);

    y = y + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0;
    t += dt;
  }

  return y;
}

void compareIntegration() {
  std::cout << "=" << std::string(70, '=') << "\n";
  std::cout << "3. مقارنة طرق التكامل / Integration Methods Comparison\n";
  std::cout << "=" << std::string(70, '=') << "\n\n";

  std::cout << "حل المعادلة: dy/dt = -y, y(0) = 1\n";
  std::cout << "Solving: dy/dt = -y, y(0) = 1\n";
  std::cout << "الحل التحليلي / Analytical: y(t) = e^(-t)\n\n";

  double y0 = 1.0;
  double t_final = 5.0;
  double exact = exactSolution(t_final);

  std::cout << std::fixed << std::setprecision(10);
  std::cout << "الحل الدقيق عند t=5 / Exact at t=5: " << exact << "\n\n";

  std::vector<double> step_sizes = {0.1, 0.01, 0.001};

  std::cout << std::setw(12) << "dt" << std::setw(18) << "Euler"
            << std::setw(18) << "RK4" << std::setw(18) << "Euler Error"
            << std::setw(18) << "RK4 Error" << "\n";
  std::cout << std::string(84, '-') << "\n";

  for (double dt : step_sizes) {
    double euler_result = eulerMethod(y0, dt, t_final);
    double rk4_result = rk4Method(y0, dt, t_final);

    double euler_error = std::abs(euler_result - exact);
    double rk4_error = std::abs(rk4_result - exact);

    std::cout << std::setw(12) << dt << std::setw(18) << euler_result
              << std::setw(18) << rk4_result << std::setw(18) << euler_error
              << std::setw(18) << rk4_error << "\n";
  }

  std::cout << "\n🎯 ملاحظة: RK4 أدق بكثير من أويلر بنفس الخطوة الزمنية!\n";
  std::cout << "🎯 Note: RK4 is much more accurate than Euler with the same "
               "time step!\n\n";
}

// ============================================================================
// 4. مثال على مشكلة الإلغاء (Cancellation Error)
// ============================================================================

void demonstrateCancellation() {
  std::cout << "=" << std::string(70, '=') << "\n";
  std::cout << "4. مثال على خطأ الإلغاء / Cancellation Error Example\n";
  std::cout << "=" << std::string(70, '=') << "\n\n";

  std::cout << "حساب: (1 + 1e-15) - 1\n";
  std::cout << "Computing: (1 + 1e-15) - 1\n\n";

  // float
  float f1 = 1.0f;
  float f2 = 1e-15f;
  float f_result = (f1 + f2) - f1;

  // double
  double d1 = 1.0;
  double d2 = 1e-15;
  double d_result = (d1 + d2) - d1;

  // long double
  long double ld1 = 1.0L;
  long double ld2 = 1e-15L;
  long double ld_result = (ld1 + ld2) - ld1;

  std::cout << std::scientific << std::setprecision(20);
  std::cout << "القيمة المتوقعة / Expected: " << 1e-15 << "\n\n";
  std::cout << "float:        " << f_result << " ❌ (فُقدت تماماً!)\n";
  std::cout << "double:       " << d_result << " ✅ (محفوظة)\n";
  std::cout << "long double:  " << ld_result << " ✅ (محفوظة)\n\n";
}

// ============================================================================
// البرنامج الرئيسي
// ============================================================================

int main() {
  std::cout << "\n";
  std::cout << "╔══════════════════════════════════════════════════════════════"
               "══════╗\n";
  std::cout << "║  مقارنة معالجة أخطاء الفاصلة العائمة                         "
               "     ║\n";
  std::cout << "║  Floating Point Error Handling Comparison                    "
               "     ║\n";
  std::cout << "╚══════════════════════════════════════════════════════════════"
               "══════╝\n";
  std::cout << "\n";

  // تشغيل جميع المقارنات
  compareSummation();
  comparePrecision();
  compareIntegration();
  demonstrateCancellation();

  std::cout << "=" << std::string(70, '=') << "\n";
  std::cout << "✅ جميع المقارنات اكتملت!\n";
  std::cout << "✅ All comparisons completed!\n";
  std::cout << "=" << std::string(70, '=') << "\n\n";

  std::cout << "📚 الخلاصة / Summary:\n";
  std::cout << "  1. جمع كاهان أدق بكثير لكن أبطأ قليلاً\n";
  std::cout
      << "     Kahan summation is much more accurate but slightly slower\n\n";
  std::cout << "  2. long double يوفر دقة أعلى من double و float\n";
  std::cout
      << "     long double provides higher precision than double and float\n\n";
  std::cout << "  3. RK4 أدق بكثير من طريقة أويلر\n";
  std::cout << "     RK4 is much more accurate than Euler method\n\n";
  std::cout << "  4. خطأ الإلغاء يمكن أن يفقد الدقة تماماً مع float\n";
  std::cout
      << "     Cancellation error can completely lose precision with float\n\n";

  return 0;
}
