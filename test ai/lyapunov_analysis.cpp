/*
 * تحليل أس ليابونوف للنظام الفوضوي
 * Lyapunov Exponent Analysis for Chaotic System
 *
 * محاكاة 10,000 بندول مزدوج مع اختلافات ضئيلة جداً (10^-15)
 * لحساب أس ليابونوف وتحديد اللحظة الدقيقة للانتقال إلى الفوضى
 */

#include <algorithm>
#include <chrono>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <thread>
#include <vector>


// تعريف π للتوافق مع جميع المترجمات
// Define π for compatibility with all compilers
#ifndef M_PI
#define M_PI 3.14159265358979323846L
#endif

// ============================================================================
// معالج أخطاء الفاصلة العائمة (مبسط)
// ============================================================================

class FloatingPointHandler {
public:
  using Precision = long double;
  static constexpr Precision EPSILON = 1e-15L;

  static Precision normalize(Precision value) {
    return (std::abs(value) < EPSILON) ? 0.0L : value;
  }

  static Precision normalizeAngle(Precision angle) {
    while (angle > M_PI)
      angle -= 2.0L * M_PI;
    while (angle < -M_PI)
      angle += 2.0L * M_PI;
    return angle;
  }
};

// ============================================================================
// نظام البندول المزدوج المحسّن للأداء
// ============================================================================

class DoublePendulum {
private:
  using Precision = FloatingPointHandler::Precision;

  // حالة النظام
  Precision theta1, theta2, omega1, omega2;

  // المعاملات الفيزيائية (ثابتة لجميع البندولات)
  static constexpr Precision m1 = 1.0L;
  static constexpr Precision m2 = 1.0L;
  static constexpr Precision L1 = 1.0L;
  static constexpr Precision L2 = 1.0L;
  static constexpr Precision g = 9.81L;

public:
  DoublePendulum(Precision th1, Precision th2, Precision w1 = 0.0L,
                 Precision w2 = 0.0L)
      : theta1(th1), theta2(th2), omega1(w1), omega2(w2) {}

  // حساب المشتقات (معادلات الحركة)
  void calculateDerivatives(Precision &dth1, Precision &dth2, Precision &dw1,
                            Precision &dw2) const {
    Precision th1 = FloatingPointHandler::normalizeAngle(theta1);
    Precision th2 = FloatingPointHandler::normalizeAngle(theta2);
    Precision dth = th2 - th1;

    // حساب المقام المشترك
    Precision denominator = (2.0L * m1 + m2 - m2 * std::cos(2.0L * dth));
    denominator = std::max(denominator, FloatingPointHandler::EPSILON);

    // السرعات الزاوية
    dth1 = omega1;
    dth2 = omega2;

    // التسارعات الزاوية (معادلات البندول المزدوج)
    Precision num1 = -g * (2.0L * m1 + m2) * std::sin(th1);
    num1 += -m2 * g * std::sin(th1 - 2.0L * th2);
    num1 += -2.0L * std::sin(dth) * m2 *
            (omega2 * omega2 * L2 + omega1 * omega1 * L1 * std::cos(dth));

    dw1 = num1 / (L1 * denominator);

    Precision num2 = 2.0L * std::sin(dth);
    num2 *= (omega1 * omega1 * L1 * (m1 + m2) + g * (m1 + m2) * std::cos(th1) +
             omega2 * omega2 * L2 * m2 * std::cos(dth));

    dw2 = num2 / (L2 * denominator);
  }

  // خطوة RK4 واحدة
  void stepRK4(Precision dt) {
    Precision dth1_1, dth2_1, dw1_1, dw2_1;
    Precision dth1_2, dth2_2, dw1_2, dw2_2;
    Precision dth1_3, dth2_3, dw1_3, dw2_3;
    Precision dth1_4, dth2_4, dw1_4, dw2_4;

    // k1
    calculateDerivatives(dth1_1, dth2_1, dw1_1, dw2_1);

    // k2
    DoublePendulum temp2(
        theta1 + 0.5L * dt * dth1_1, theta2 + 0.5L * dt * dth2_1,
        omega1 + 0.5L * dt * dw1_1, omega2 + 0.5L * dt * dw2_1);
    temp2.calculateDerivatives(dth1_2, dth2_2, dw1_2, dw2_2);

    // k3
    DoublePendulum temp3(
        theta1 + 0.5L * dt * dth1_2, theta2 + 0.5L * dt * dth2_2,
        omega1 + 0.5L * dt * dw1_2, omega2 + 0.5L * dt * dw2_2);
    temp3.calculateDerivatives(dth1_3, dth2_3, dw1_3, dw2_3);

    // k4
    DoublePendulum temp4(theta1 + dt * dth1_3, theta2 + dt * dth2_3,
                         omega1 + dt * dw1_3, omega2 + dt * dw2_3);
    temp4.calculateDerivatives(dth1_4, dth2_4, dw1_4, dw2_4);

    // تحديث الحالة
    theta1 += dt * (dth1_1 + 2.0L * dth1_2 + 2.0L * dth1_3 + dth1_4) / 6.0L;
    theta2 += dt * (dth2_1 + 2.0L * dth2_2 + 2.0L * dth2_3 + dth2_4) / 6.0L;
    omega1 += dt * (dw1_1 + 2.0L * dw1_2 + 2.0L * dw1_3 + dw1_4) / 6.0L;
    omega2 += dt * (dw2_1 + 2.0L * dw2_2 + 2.0L * dw2_3 + dw2_4) / 6.0L;

    // تطبيع الزوايا
    theta1 = FloatingPointHandler::normalizeAngle(theta1);
    theta2 = FloatingPointHandler::normalizeAngle(theta2);
  }

  // حساب المسافة في فضاء الطور
  Precision distanceInPhaseSpace(const DoublePendulum &other) const {
    Precision dth1 =
        FloatingPointHandler::normalizeAngle(theta1 - other.theta1);
    Precision dth2 =
        FloatingPointHandler::normalizeAngle(theta2 - other.theta2);
    Precision dw1 = omega1 - other.omega1;
    Precision dw2 = omega2 - other.omega2;

    return std::sqrt(dth1 * dth1 + dth2 * dth2 + dw1 * dw1 + dw2 * dw2);
  }

  // الحصول على الحالة
  void getState(Precision &th1, Precision &th2, Precision &w1,
                Precision &w2) const {
    th1 = theta1;
    th2 = theta2;
    w1 = omega1;
    w2 = omega2;
  }
};

// ============================================================================
// محلل أس ليابونوف
// ============================================================================

class LyapunovAnalyzer {
private:
  using Precision = FloatingPointHandler::Precision;

  int numPendulums;
  std::vector<DoublePendulum> pendulums;

  Precision baseTheta1, baseTheta2;
  Precision perturbation;

public:
  LyapunovAnalyzer(int n, Precision th1, Precision th2, Precision pert = 1e-15L)
      : numPendulums(n), baseTheta1(th1), baseTheta2(th2), perturbation(pert) {

    std::cout << "تهيئة " << numPendulums << " بندول...\n";
    std::cout << "Initializing " << numPendulums << " pendulums...\n";

    pendulums.reserve(numPendulums);

    // البندول المرجعي
    pendulums.emplace_back(baseTheta1, baseTheta2);

    // البندولات المضطربة
    for (int i = 1; i < numPendulums; i++) {
      Precision delta = perturbation * i;
      pendulums.emplace_back(baseTheta1 + delta, baseTheta2);
    }

    std::cout << "✅ تم تهيئة " << pendulums.size() << " بندول\n\n";
  }

  // محاكاة وحساب أس ليابونوف
  void simulate(Precision dt, Precision totalTime,
                const std::string &outputFile) {
    std::ofstream file(outputFile);
    file << std::fixed << std::setprecision(15);
    file << "Time,MinDistance,MaxDistance,AvgDistance,StdDevDistance,"
            "LyapunovExponent\n";

    std::cout << "بدء المحاكاة...\n";
    std::cout << "Starting simulation...\n";
    std::cout << "dt = " << dt << ", Total Time = " << totalTime << " s\n\n";

    auto startTime = std::chrono::high_resolution_clock::now();

    Precision time = 0.0L;
    int step = 0;
    const int outputInterval = 10;

    std::vector<Precision> distances(numPendulums - 1);
    std::vector<Precision> logDistances;
    logDistances.reserve(
        static_cast<size_t>(totalTime / (dt * outputInterval)));

    while (time < totalTime) {
      // تطوير جميع البندولات
      for (auto &pendulum : pendulums) {
        pendulum.stepRK4(dt);
      }

      time += dt;
      step++;

      // حساب المسافات وأس ليابونوف
      if (step % outputInterval == 0) {
        // حساب المسافات من البندول المرجعي
        for (int i = 1; i < numPendulums; i++) {
          distances[i - 1] = pendulums[0].distanceInPhaseSpace(pendulums[i]);
        }

        // إحصائيات المسافات
        Precision minDist =
            *std::min_element(distances.begin(), distances.end());
        Precision maxDist =
            *std::max_element(distances.begin(), distances.end());

        Precision avgDist = 0.0L;
        for (const auto &d : distances) {
          avgDist += d;
        }
        avgDist /= distances.size();

        Precision stdDev = 0.0L;
        for (const auto &d : distances) {
          stdDev += (d - avgDist) * (d - avgDist);
        }
        stdDev = std::sqrt(stdDev / distances.size());

        // حساب أس ليابونوف (متوسط معدل النمو الأسي)
        Precision lyapunovExp = 0.0L;
        if (avgDist > perturbation && time > 0.0L) {
          logDistances.push_back(std::log(avgDist / perturbation));

          // أس ليابونوف = (1/t) * ln(d(t)/d(0))
          lyapunovExp = std::log(avgDist / perturbation) / time;
        }

        // حفظ البيانات
        file << time << "," << minDist << "," << maxDist << "," << avgDist
             << "," << stdDev << "," << lyapunovExp << "\n";

        // طباعة التقدم
        if (step % (outputInterval * 100) == 0) {
          std::cout << std::fixed << std::setprecision(6);
          std::cout << "t = " << std::setw(8) << time << " s | ";
          std::cout << "Avg Distance = " << std::scientific << avgDist << " | ";
          std::cout << "λ = " << std::fixed << lyapunovExp << "\n";
        }
      }
    }

    file.close();

    auto endTime = std::chrono::high_resolution_clock::now();
    auto duration =
        std::chrono::duration_cast<std::chrono::seconds>(endTime - startTime);

    std::cout << "\n✅ المحاكاة اكتملت!\n";
    std::cout << "✅ Simulation completed!\n";
    std::cout << "⏱️  الوقت المستغرق / Time elapsed: " << duration.count()
              << " seconds\n";
    std::cout << "📊 البيانات محفوظة في / Data saved to: " << outputFile
              << "\n\n";

    // تحليل نهائي
    analyzeLyapunovExponent(logDistances, dt * outputInterval);
  }

private:
  void analyzeLyapunovExponent(const std::vector<Precision> &logDistances,
                               Precision dt) {
    if (logDistances.size() < 10) {
      std::cout << "⚠️  بيانات غير كافية للتحليل\n";
      return;
    }

    std::cout << "=" << std::string(70, '=') << "\n";
    std::cout << "تحليل أس ليابونوف / Lyapunov Exponent Analysis\n";
    std::cout << "=" << std::string(70, '=') << "\n\n";

    // حساب أس ليابونوف من الانحدار الخطي
    size_t n = logDistances.size();
    Precision sumX = 0.0L, sumY = 0.0L, sumXY = 0.0L, sumX2 = 0.0L;

    for (size_t i = 0; i < n; i++) {
      Precision x = i * dt;
      Precision y = logDistances[i];
      sumX += x;
      sumY += y;
      sumXY += x * y;
      sumX2 += x * x;
    }

    // معادلة الانحدار: y = mx + b
    // أس ليابونوف = m (الميل)
    Precision slope = (n * sumXY - sumX * sumY) / (n * sumX2 - sumX * sumX);
    Precision intercept = (sumY - slope * sumX) / n;

    std::cout << std::fixed << std::setprecision(10);
    std::cout << "📈 أس ليابونوف (من الانحدار الخطي):\n";
    std::cout << "   Lyapunov Exponent (from linear regression):\n";
    std::cout << "   λ = " << slope << " /s\n\n";

    // تفسير النتيجة
    std::cout << "🔍 التفسير / Interpretation:\n";
    if (slope > 0.1L) {
      std::cout << "   ✅ النظام فوضوي بشكل واضح (λ > 0.1)\n";
      std::cout << "   ✅ System is clearly chaotic (λ > 0.1)\n";
    } else if (slope > 0.01L) {
      std::cout << "   ⚠️  النظام فوضوي معتدل (0.01 < λ < 0.1)\n";
      std::cout << "   ⚠️  System is moderately chaotic (0.01 < λ < 0.1)\n";
    } else if (slope > 0.0L) {
      std::cout << "   ℹ️  النظام فوضوي ضعيف (λ > 0 صغير)\n";
      std::cout << "   ℹ️  System is weakly chaotic (small λ > 0)\n";
    } else {
      std::cout << "   ❌ النظام غير فوضوي (λ ≤ 0)\n";
      std::cout << "   ❌ System is not chaotic (λ ≤ 0)\n";
    }

    // زمن ليابونوف (الوقت اللازم لمضاعفة المسافة)
    if (slope > 0.0L) {
      Precision lyapunovTime = std::log(2.0L) / slope;
      std::cout << "\n⏱️  زمن ليابونوف (وقت المضاعفة):\n";
      std::cout << "   Lyapunov Time (doubling time):\n";
      std::cout << "   τ = " << lyapunovTime << " seconds\n";
      std::cout << "   (الوقت اللازم لمضاعفة الاختلاف الابتدائي)\n";
      std::cout << "   (Time needed to double the initial difference)\n";
    }

    std::cout << "\n" << std::string(70, '=') << "\n\n";
  }
};

// ============================================================================
// البرنامج الرئيسي
// ============================================================================

int main() {
  std::cout << "\n";
  std::cout << "╔══════════════════════════════════════════════════════════════"
               "══════╗\n";
  std::cout << "║  تحليل أس ليابونوف للنظام الفوضوي                            "
               "    ║\n";
  std::cout << "║  Lyapunov Exponent Analysis for Chaotic System               "
               "     ║\n";
  std::cout << "╚══════════════════════════════════════════════════════════════"
               "══════╝\n";
  std::cout << "\n";

  // المعاملات
  const int NUM_PENDULUMS = 10000;
  const long double INITIAL_THETA1 = M_PI / 2.0L; // 90 درجة
  const long double INITIAL_THETA2 = M_PI / 2.0L; // 90 درجة
  const long double PERTURBATION = 1e-15L;        // اضطراب ضئيل جداً

  const long double DT = 0.001L;        // خطوة زمنية
  const long double TOTAL_TIME = 10.0L; // وقت المحاكاة

  std::cout << "⚙️  معاملات المحاكاة / Simulation Parameters:\n";
  std::cout << "   عدد البندولات / Number of Pendulums: " << NUM_PENDULUMS
            << "\n";
  std::cout << "   الشروط الابتدائية / Initial Conditions: θ₁ = θ₂ = 90°\n";
  std::cout << std::scientific << std::setprecision(3);
  std::cout << "   الاضطراب / Perturbation: " << PERTURBATION << " rad\n";
  std::cout << std::fixed << std::setprecision(4);
  std::cout << "   الخطوة الزمنية / Time Step: " << DT << " s\n";
  std::cout << "   الوقت الكلي / Total Time: " << TOTAL_TIME << " s\n\n";

  // إنشاء المحلل
  LyapunovAnalyzer analyzer(NUM_PENDULUMS, INITIAL_THETA1, INITIAL_THETA2,
                            PERTURBATION);

  // تشغيل المحاكاة
  analyzer.simulate(DT, TOTAL_TIME, "lyapunov_analysis.csv");

  std::cout << "💡 نصيحة / Tip:\n";
  std::cout << "   استخدم visualize_lyapunov.py لتصور النتائج\n";
  std::cout << "   Use visualize_lyapunov.py to visualize the results\n\n";

  return 0;
}
