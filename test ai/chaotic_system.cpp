/*
 * نظام فيزيائي فوضوي: بندول مزدوج مع ديناميكا الموائع
 * Chaotic Physical System: Double Pendulum with Fluid Dynamics
 *
 * يجمع هذا النظام بين:
 * 1. الجاذبية (Gravity)
 * 2. ميكانيكا الموائع (Fluid Dynamics) - مقاومة الهواء والاحتكاك
 * 3. معالجة أخطاء الفاصلة العائمة (Floating Point Error Handling)
 */

#include <algorithm>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>


// تعريف π للتوافق مع جميع المترجمات
// Define π for compatibility with all compilers
#ifndef M_PI
#define M_PI 3.14159265358979323846L
#endif

// ============================================================================
// استراتيجيات تجنب أخطاء الفاصلة العائمة
// Floating Point Error Mitigation Strategies
// ============================================================================

class FloatingPointHandler {
public:
  // 1. استخدام دقة مزدوجة ممتدة (Extended Precision)
  using Precision = long double;

  // 2. حد أدنى للقيم لتجنب القسمة على صفر
  static constexpr Precision EPSILON = 1e-15L;

  // 3. تطبيع الأرقام الصغيرة جداً (Denormalization Prevention)
  static Precision normalize(Precision value) {
    if (std::abs(value) < EPSILON) {
      return 0.0L;
    }
    return value;
  }

  // 4. جمع كاهان (Kahan Summation) - لتقليل أخطاء التراكم
  static Precision kahanSum(const std::vector<Precision> &values) {
    Precision sum = 0.0L;
    Precision compensation = 0.0L;

    for (const auto &value : values) {
      Precision y = value - compensation;
      Precision t = sum + y;
      compensation = (t - sum) - y;
      sum = t;
    }

    return sum;
  }

  // 5. مقارنة آمنة للأرقام العائمة
  static bool isEqual(Precision a, Precision b, Precision tolerance = EPSILON) {
    return std::abs(a - b) < tolerance;
  }

  // 6. تطبيع الزوايا للبقاء في نطاق [-π, π]
  static Precision normalizeAngle(Precision angle) {
    while (angle > M_PI)
      angle -= 2.0L * M_PI;
    while (angle < -M_PI)
      angle += 2.0L * M_PI;
    return angle;
  }
};

// ============================================================================
// نظام البندول المزدوج مع ديناميكا الموائع
// Double Pendulum with Fluid Dynamics System
// ============================================================================

class ChaoticSystem {
private:
  using Precision = FloatingPointHandler::Precision;

  // المعاملات الفيزيائية (Physical Parameters)
  struct Parameters {
    // البندول الأول
    Precision m1; // الكتلة
    Precision L1; // الطول

    // البندول الثاني
    Precision m2; // الكتلة
    Precision L2; // الطول

    // الجاذبية
    Precision g; // تسارع الجاذبية

    // معاملات ميكانيكا الموائع
    Precision rho; // كثافة الهواء
    Precision Cd;  // معامل السحب (Drag Coefficient)
    Precision A;   // مساحة المقطع العرضي
    Precision mu;  // معامل اللزوجة الديناميكية

    Parameters()
        : m1(1.0L), L1(1.0L), m2(1.0L), L2(1.0L), g(9.81L),
          rho(1.225L) // كثافة الهواء عند مستوى سطح البحر
          ,
          Cd(0.47L) // معامل سحب للكرة
          ,
          A(0.01L) // مساحة مقطع عرضي صغيرة
          ,
          mu(1.81e-5L) // لزوجة الهواء
    {}
  };

  // حالة النظام (System State)
  struct State {
    Precision theta1; // زاوية البندول الأول
    Precision theta2; // زاوية البندول الثاني
    Precision omega1; // السرعة الزاوية للبندول الأول
    Precision omega2; // السرعة الزاوية للبندول الثاني
    Precision time;   // الوقت الحالي
    Precision energy; // الطاقة الكلية

    State() : theta1(0), theta2(0), omega1(0), omega2(0), time(0), energy(0) {}
  };

  Parameters params;
  State currentState;

  // 7. استخدام طريقة Runge-Kutta من الرتبة الرابعة (RK4)
  // لتقليل أخطاء التكامل العددي
  struct Derivative {
    Precision dtheta1, dtheta2, domega1, domega2;
  };

  // حساب قوة السحب (Drag Force) من ميكانيكا الموائع
  Precision calculateDragForce(Precision velocity) const {
    // قانون السحب: F_d = 0.5 * ρ * v² * C_d * A
    return 0.5L * params.rho * velocity * std::abs(velocity) * params.Cd *
           params.A;
  }

  // حساب قوة اللزوجة (Viscous Force) - قانون ستوكس
  Precision calculateViscousForce(Precision velocity, Precision radius) const {
    // قانون ستوكس: F_v = 6πμrv
    return 6.0L * M_PI * params.mu * radius * velocity;
  }

  // حساب المشتقات (Derivatives) - معادلات الحركة
  Derivative calculateDerivatives(const State &state) const {
    Derivative deriv;

    // تطبيع الزوايا
    Precision th1 = FloatingPointHandler::normalizeAngle(state.theta1);
    Precision th2 = FloatingPointHandler::normalizeAngle(state.theta2);
    Precision dth = th2 - th1;

    // حساب المعاملات المشتركة
    Precision m1 = params.m1;
    Precision m2 = params.m2;
    Precision L1 = params.L1;
    Precision L2 = params.L2;
    Precision g = params.g;

    // السرعات الزاوية
    deriv.dtheta1 = state.omega1;
    deriv.dtheta2 = state.omega2;

    // حساب المقام المشترك (تجنب القسمة على صفر)
    Precision denominator = (2.0L * m1 + m2 - m2 * std::cos(2.0L * dth));
    denominator = std::max(denominator, FloatingPointHandler::EPSILON);

    // حساب قوى السحب واللزوجة
    Precision v1 = state.omega1 * L1; // السرعة الخطية للبندول الأول
    Precision v2 = state.omega2 * L2; // السرعة الخطية للبندول الثاني

    Precision dragTorque1 = calculateDragForce(v1) * L1 / m1;
    Precision dragTorque2 = calculateDragForce(v2) * L2 / m2;

    Precision viscousTorque1 = calculateViscousForce(v1, 0.05L) * L1 / m1;
    Precision viscousTorque2 = calculateViscousForce(v2, 0.05L) * L2 / m2;

    // معادلات الحركة للبندول المزدوج مع تأثيرات الموائع
    Precision num1_gravity = -g * (2.0L * m1 + m2) * std::sin(th1);
    Precision num1_coupling = -m2 * g * std::sin(th1 - 2.0L * th2);
    Precision num1_centrifugal =
        -2.0L * std::sin(dth) * m2 *
        (state.omega2 * state.omega2 * L2 +
         state.omega1 * state.omega1 * L1 * std::cos(dth));

    // إضافة تأثيرات الموائع (السحب واللزوجة)
    Precision num1_fluid = -(dragTorque1 + viscousTorque1) * (2.0L * m1 + m2);

    deriv.domega1 =
        (num1_gravity + num1_coupling + num1_centrifugal + num1_fluid) /
        (L1 * denominator);

    Precision num2_gravity = 2.0L * std::sin(dth);
    Precision num2_term =
        (state.omega1 * state.omega1 * L1 * (m1 + m2) +
         g * (m1 + m2) * std::cos(th1) +
         state.omega2 * state.omega2 * L2 * m2 * std::cos(dth));

    // إضافة تأثيرات الموائع
    Precision num2_fluid = -(dragTorque2 + viscousTorque2) * 2.0L;

    deriv.domega2 =
        (num2_gravity * num2_term + num2_fluid) / (L2 * denominator);

    // تطبيع المشتقات
    deriv.domega1 = FloatingPointHandler::normalize(deriv.domega1);
    deriv.domega2 = FloatingPointHandler::normalize(deriv.domega2);

    return deriv;
  }

  // حساب الطاقة الكلية للنظام
  Precision calculateTotalEnergy(const State &state) const {
    // الطاقة الحركية
    Precision v1_sq = params.L1 * params.L1 * state.omega1 * state.omega1;
    Precision v2_sq = params.L2 * params.L2 * state.omega2 * state.omega2 +
                      v1_sq +
                      2.0L * params.L1 * params.L2 * state.omega1 *
                          state.omega2 * std::cos(state.theta1 - state.theta2);

    Precision KE = 0.5L * params.m1 * v1_sq + 0.5L * params.m2 * v2_sq;

    // الطاقة الكامنة
    Precision y1 = -params.L1 * std::cos(state.theta1);
    Precision y2 = y1 - params.L2 * std::cos(state.theta2);

    Precision PE = params.m1 * params.g * y1 + params.m2 * params.g * y2;

    return KE + PE;
  }

public:
  ChaoticSystem() {}

  // تهيئة النظام بشروط ابتدائية
  void initialize(Precision theta1_0, Precision theta2_0,
                  Precision omega1_0 = 0.0L, Precision omega2_0 = 0.0L) {
    currentState.theta1 = FloatingPointHandler::normalizeAngle(theta1_0);
    currentState.theta2 = FloatingPointHandler::normalizeAngle(theta2_0);
    currentState.omega1 = omega1_0;
    currentState.omega2 = omega2_0;
    currentState.time = 0.0L;
    currentState.energy = calculateTotalEnergy(currentState);
  }

  // تطوير النظام باستخدام RK4
  void step(Precision dt) {
    // طريقة Runge-Kutta من الرتبة الرابعة (RK4)
    // هذه الطريقة توفر دقة عالية وتقلل من أخطاء التكامل

    State k1_state = currentState;
    Derivative k1 = calculateDerivatives(k1_state);

    State k2_state = currentState;
    k2_state.theta1 += 0.5L * dt * k1.dtheta1;
    k2_state.theta2 += 0.5L * dt * k1.dtheta2;
    k2_state.omega1 += 0.5L * dt * k1.domega1;
    k2_state.omega2 += 0.5L * dt * k1.domega2;
    Derivative k2 = calculateDerivatives(k2_state);

    State k3_state = currentState;
    k3_state.theta1 += 0.5L * dt * k2.dtheta1;
    k3_state.theta2 += 0.5L * dt * k2.dtheta2;
    k3_state.omega1 += 0.5L * dt * k2.domega1;
    k3_state.omega2 += 0.5L * dt * k2.domega2;
    Derivative k3 = calculateDerivatives(k3_state);

    State k4_state = currentState;
    k4_state.theta1 += dt * k3.dtheta1;
    k4_state.theta2 += dt * k3.dtheta2;
    k4_state.omega1 += dt * k3.domega1;
    k4_state.omega2 += dt * k3.domega2;
    Derivative k4 = calculateDerivatives(k4_state);

    // استخدام جمع كاهان لتقليل أخطاء التراكم
    std::vector<Precision> theta1_increments = {
        dt * k1.dtheta1 / 6.0L, dt * k2.dtheta1 / 3.0L, dt * k3.dtheta1 / 3.0L,
        dt * k4.dtheta1 / 6.0L};

    std::vector<Precision> theta2_increments = {
        dt * k1.dtheta2 / 6.0L, dt * k2.dtheta2 / 3.0L, dt * k3.dtheta2 / 3.0L,
        dt * k4.dtheta2 / 6.0L};

    std::vector<Precision> omega1_increments = {
        dt * k1.domega1 / 6.0L, dt * k2.domega1 / 3.0L, dt * k3.domega1 / 3.0L,
        dt * k4.domega1 / 6.0L};

    std::vector<Precision> omega2_increments = {
        dt * k1.domega2 / 6.0L, dt * k2.domega2 / 3.0L, dt * k3.domega2 / 3.0L,
        dt * k4.domega2 / 6.0L};

    currentState.theta1 += FloatingPointHandler::kahanSum(theta1_increments);
    currentState.theta2 += FloatingPointHandler::kahanSum(theta2_increments);
    currentState.omega1 += FloatingPointHandler::kahanSum(omega1_increments);
    currentState.omega2 += FloatingPointHandler::kahanSum(omega2_increments);

    // تطبيع الزوايا
    currentState.theta1 =
        FloatingPointHandler::normalizeAngle(currentState.theta1);
    currentState.theta2 =
        FloatingPointHandler::normalizeAngle(currentState.theta2);

    // تحديث الوقت والطاقة
    currentState.time += dt;
    currentState.energy = calculateTotalEnergy(currentState);
  }

  // الحصول على الحالة الحالية
  const State &getState() const { return currentState; }

  // حساب إحداثيات الديكارتية للبندولين
  void getCartesianCoordinates(Precision &x1, Precision &y1, Precision &x2,
                               Precision &y2) const {
    x1 = params.L1 * std::sin(currentState.theta1);
    y1 = -params.L1 * std::cos(currentState.theta1);

    x2 = x1 + params.L2 * std::sin(currentState.theta2);
    y2 = y1 - params.L2 * std::cos(currentState.theta2);
  }

  // طباعة معلومات النظام
  void printInfo() const {
    std::cout << std::fixed << std::setprecision(10);
    std::cout << "Time: " << currentState.time << " s\n";
    std::cout << "θ₁: " << currentState.theta1 << " rad, ";
    std::cout << "θ₂: " << currentState.theta2 << " rad\n";
    std::cout << "ω₁: " << currentState.omega1 << " rad/s, ";
    std::cout << "ω₂: " << currentState.omega2 << " rad/s\n";
    std::cout << "Total Energy: " << currentState.energy << " J\n";
    std::cout << "----------------------------------------\n";
  }
};

// ============================================================================
// البرنامج الرئيسي
// Main Program
// ============================================================================

int main() {
  std::cout << "=================================================\n";
  std::cout << "نظام فيزيائي فوضوي: بندول مزدوج مع ديناميكا الموائع\n";
  std::cout << "Chaotic Physical System: Double Pendulum with Fluid Dynamics\n";
  std::cout << "=================================================\n\n";

  // إنشاء النظام
  ChaoticSystem system;

  // شروط ابتدائية (حساسة جداً - سمة الأنظمة الفوضوية!)
  // Initial conditions (very sensitive - characteristic of chaotic systems!)
  long double theta1_initial = M_PI / 2.0L; // 90 درجة
  long double theta2_initial = M_PI / 2.0L; // 90 درجة

  system.initialize(theta1_initial, theta2_initial);

  // معاملات المحاكاة
  const long double dt = 0.001L;       // خطوة زمنية صغيرة للدقة
  const long double totalTime = 20.0L; // وقت المحاكاة الكلي
  const int outputInterval = 100;      // طباعة كل 100 خطوة

  // فتح ملف لحفظ البيانات
  std::ofstream dataFile("chaotic_system_output.csv");
  dataFile << std::fixed << std::setprecision(15);
  dataFile << "Time,Theta1,Theta2,Omega1,Omega2,X1,Y1,X2,Y2,Energy\n";

  std::cout << "بدء المحاكاة...\n";
  std::cout << "Starting simulation...\n\n";

  int step = 0;
  long double initialEnergy = system.getState().energy;

  // حلقة المحاكاة الرئيسية
  while (system.getState().time < totalTime) {
    // تطوير النظام
    system.step(dt);

    // طباعة وحفظ البيانات بشكل دوري
    if (step % outputInterval == 0) {
      const auto &state = system.getState();

      // حساب الإحداثيات الديكارتية
      long double x1, y1, x2, y2;
      system.getCartesianCoordinates(x1, y1, x2, y2);

      // حفظ في الملف
      dataFile << state.time << "," << state.theta1 << "," << state.theta2
               << "," << state.omega1 << "," << state.omega2 << "," << x1 << ","
               << y1 << "," << x2 << "," << y2 << "," << state.energy << "\n";

      // طباعة على الشاشة
      if (step % (outputInterval * 10) == 0) {
        system.printInfo();
      }
    }

    step++;
  }

  dataFile.close();

  // تحليل الحفاظ على الطاقة
  long double finalEnergy = system.getState().energy;
  long double energyDrift = std::abs(finalEnergy - initialEnergy);
  long double relativeError = energyDrift / initialEnergy * 100.0L;

  std::cout << "\n=================================================\n";
  std::cout << "تحليل النتائج / Results Analysis\n";
  std::cout << "=================================================\n";
  std::cout << std::fixed << std::setprecision(15);
  std::cout << "Initial Energy: " << initialEnergy << " J\n";
  std::cout << "Final Energy: " << finalEnergy << " J\n";
  std::cout << "Energy Drift: " << energyDrift << " J\n";
  std::cout << "Relative Error: " << relativeError << " %\n";
  std::cout << "\nعدد الخطوات / Total Steps: " << step << "\n";
  std::cout
      << "البيانات محفوظة في / Data saved to: chaotic_system_output.csv\n";

  return 0;
}
