#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تصور تحليل أس ليابونوف
Lyapunov Exponent Analysis Visualization
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

plt.rcParams['figure.figsize'] = (16, 12)
plt.rcParams['figure.dpi'] = 100

def load_data(filename='lyapunov_analysis.csv'):
    """تحميل بيانات تحليل ليابونوف"""
    if not os.path.exists(filename):
        print(f"❌ Error: File '{filename}' not found!")
        print("Please run lyapunov_analysis first.")
        return None
    
    df = pd.read_csv(filename)
    print(f"✅ Loaded {len(df)} data points from {filename}")
    return df

def plot_distance_evolution(df):
    """رسم تطور المسافة عبر الزمن"""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 10))
    
    # المقياس اللوغاريتمي
    ax1.semilogy(df['Time'], df['AvgDistance'], linewidth=2, color='blue', label='Average Distance')
    ax1.fill_between(df['Time'], df['MinDistance'], df['MaxDistance'], 
                      alpha=0.3, color='blue', label='Min-Max Range')
    
    ax1.set_xlabel('Time (s)', fontsize=14)
    ax1.set_ylabel('Distance in Phase Space (log scale)', fontsize=14)
    ax1.set_title('Evolution of Distance Between Trajectories - تطور المسافة بين المسارات', 
                  fontsize=16, fontweight='bold')
    ax1.grid(True, alpha=0.3, which='both')
    ax1.legend(fontsize=12)
    
    # المقياس الخطي
    ax2.plot(df['Time'], df['AvgDistance'], linewidth=2, color='red', label='Average Distance')
    ax2.fill_between(df['Time'], df['AvgDistance'] - df['StdDevDistance'], 
                      df['AvgDistance'] + df['StdDevDistance'],
                      alpha=0.3, color='red', label='±1 Std Dev')
    
    ax2.set_xlabel('Time (s)', fontsize=14)
    ax2.set_ylabel('Distance in Phase Space', fontsize=14)
    ax2.set_title('Distance Evolution (Linear Scale) - تطور المسافة (مقياس خطي)', 
                  fontsize=16, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=12)
    
    plt.tight_layout()
    plt.savefig('lyapunov_distance_evolution.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: lyapunov_distance_evolution.png")
    plt.show()

def plot_lyapunov_exponent(df):
    """رسم أس ليابونوف عبر الزمن"""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 10))
    
    # أس ليابونوف عبر الزمن
    ax1.plot(df['Time'], df['LyapunovExponent'], linewidth=2, color='darkgreen')
    ax1.axhline(y=0, color='black', linestyle='--', linewidth=1, alpha=0.5)
    
    # حساب المتوسط المتحرك
    window = min(50, len(df) // 10)
    if window > 1:
        moving_avg = df['LyapunovExponent'].rolling(window=window, center=True).mean()
        ax1.plot(df['Time'], moving_avg, linewidth=3, color='red', 
                label=f'Moving Average (window={window})', alpha=0.8)
    
    ax1.set_xlabel('Time (s)', fontsize=14)
    ax1.set_ylabel('Lyapunov Exponent λ (1/s)', fontsize=14)
    ax1.set_title('Lyapunov Exponent Over Time - أس ليابونوف عبر الزمن', 
                  fontsize=16, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=12)
    
    # لوغاريتم المسافة vs الزمن (للانحدار الخطي)
    log_distance = np.log(df['AvgDistance'] / 1e-15)  # نسبة إلى الاضطراب الابتدائي
    
    ax2.plot(df['Time'], log_distance, linewidth=1, color='blue', alpha=0.6, label='ln(d(t)/d₀)')
    
    # الانحدار الخطي
    valid_idx = ~np.isnan(log_distance) & ~np.isinf(log_distance)
    if np.sum(valid_idx) > 10:
        time_valid = df['Time'][valid_idx].values
        log_dist_valid = log_distance[valid_idx].values
        
        # استخدام النصف الأول من البيانات للانحدار (قبل التشبع)
        mid_point = len(time_valid) // 2
        coeffs = np.polyfit(time_valid[:mid_point], log_dist_valid[:mid_point], 1)
        fit_line = np.poly1d(coeffs)
        
        ax2.plot(df['Time'], fit_line(df['Time']), 'r--', linewidth=2, 
                label=f'Linear Fit: λ = {coeffs[0]:.4f} /s')
        
        # إضافة معلومات إحصائية
        textstr = f'Lyapunov Exponent:\nλ = {coeffs[0]:.6f} /s\n'
        textstr += f'Doubling Time:\nτ = {np.log(2)/coeffs[0]:.4f} s'
        ax2.text(0.02, 0.98, textstr, transform=ax2.transAxes, fontsize=12,
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    ax2.set_xlabel('Time (s)', fontsize=14)
    ax2.set_ylabel('ln(d(t)/d₀)', fontsize=14)
    ax2.set_title('Logarithmic Distance Growth - النمو اللوغاريتمي للمسافة', 
                  fontsize=16, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=12)
    
    plt.tight_layout()
    plt.savefig('lyapunov_exponent.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: lyapunov_exponent.png")
    plt.show()

def plot_chaos_transition(df):
    """رسم الانتقال إلى الفوضى"""
    fig = plt.figure(figsize=(18, 12))
    gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)
    
    # 1. المسافة (لوغاريتمي)
    ax1 = fig.add_subplot(gs[0, :])
    ax1.semilogy(df['Time'], df['AvgDistance'], linewidth=2, color='blue')
    ax1.set_xlabel('Time (s)', fontsize=12)
    ax1.set_ylabel('Average Distance (log)', fontsize=12)
    ax1.set_title('Distance Evolution', fontweight='bold')
    ax1.grid(True, alpha=0.3, which='both')
    
    # 2. أس ليابونوف
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.plot(df['Time'], df['LyapunovExponent'], linewidth=2, color='green')
    ax2.axhline(y=0, color='black', linestyle='--', linewidth=1)
    ax2.set_xlabel('Time (s)', fontsize=12)
    ax2.set_ylabel('λ (1/s)', fontsize=12)
    ax2.set_title('Lyapunov Exponent', fontweight='bold')
    ax2.grid(True, alpha=0.3)
    
    # 3. الانحراف المعياري
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.plot(df['Time'], df['StdDevDistance'], linewidth=2, color='orange')
    ax3.set_xlabel('Time (s)', fontsize=12)
    ax3.set_ylabel('Std Dev', fontsize=12)
    ax3.set_title('Standard Deviation', fontweight='bold')
    ax3.grid(True, alpha=0.3)
    
    # 4. توزيع المسافات في أوقات مختلفة
    ax4 = fig.add_subplot(gs[2, :])
    
    # اختيار 5 نقاط زمنية
    time_points = [0.1, 0.5, 1.0, 2.0, 5.0]
    colors = ['blue', 'green', 'orange', 'red', 'purple']
    
    for t, color in zip(time_points, colors):
        idx = (df['Time'] - t).abs().idxmin()
        if idx < len(df):
            avg = df.loc[idx, 'AvgDistance']
            std = df.loc[idx, 'StdDevDistance']
            ax4.axvline(avg, color=color, linewidth=2, alpha=0.7, 
                       label=f't = {t:.1f}s (avg = {avg:.2e})')
    
    ax4.set_xlabel('Distance', fontsize=12)
    ax4.set_ylabel('Density', fontsize=12)
    ax4.set_title('Distance Distribution at Different Times', fontweight='bold')
    ax4.set_xscale('log')
    ax4.legend(fontsize=10)
    ax4.grid(True, alpha=0.3)
    
    fig.suptitle('Chaos Transition Analysis - تحليل الانتقال إلى الفوضى', 
                 fontsize=18, fontweight='bold', y=0.995)
    
    plt.savefig('chaos_transition.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: chaos_transition.png")
    plt.show()

def calculate_statistics(df):
    """حساب وطباعة الإحصائيات"""
    print("\n" + "="*70)
    print("📊 LYAPUNOV ANALYSIS STATISTICS - إحصائيات تحليل ليابونوف")
    print("="*70)
    
    # أس ليابونوف النهائي
    final_lyapunov = df['LyapunovExponent'].iloc[-1]
    
    # حساب أس ليابونوف من الانحدار الخطي
    log_distance = np.log(df['AvgDistance'] / 1e-15)
    valid_idx = ~np.isnan(log_distance) & ~np.isinf(log_distance)
    
    if np.sum(valid_idx) > 10:
        time_valid = df['Time'][valid_idx].values
        log_dist_valid = log_distance[valid_idx].values
        
        # استخدام النصف الأول للانحدار
        mid_point = len(time_valid) // 2
        coeffs = np.polyfit(time_valid[:mid_point], log_dist_valid[:mid_point], 1)
        lyapunov_from_regression = coeffs[0]
        
        print(f"\n📈 Lyapunov Exponent (from linear regression):")
        print(f"   λ = {lyapunov_from_regression:.8f} /s")
        
        if lyapunov_from_regression > 0:
            doubling_time = np.log(2) / lyapunov_from_regression
            print(f"\n⏱️  Doubling Time:")
            print(f"   τ = {doubling_time:.6f} seconds")
            print(f"   (Time for initial difference to double)")
            
            # حساب عدد المضاعفات
            final_time = df['Time'].iloc[-1]
            num_doublings = final_time / doubling_time
            print(f"\n🔢 Number of Doublings in simulation:")
            print(f"   {num_doublings:.2f} doublings")
            print(f"   Expected distance growth: 2^{num_doublings:.2f} = {2**num_doublings:.2e}")
    
    # تحليل المسافة
    print(f"\n📏 Distance Analysis:")
    print(f"   Initial Distance: {df['AvgDistance'].iloc[0]:.6e}")
    print(f"   Final Distance: {df['AvgDistance'].iloc[-1]:.6e}")
    print(f"   Growth Factor: {df['AvgDistance'].iloc[-1] / df['AvgDistance'].iloc[0]:.2e}")
    
    # تحديد اللحظة التي تصبح فيها المسافة كبيرة
    threshold = 0.1  # عتبة "فوضى كاملة"
    chaos_idx = df[df['AvgDistance'] > threshold].index
    if len(chaos_idx) > 0:
        chaos_time = df.loc[chaos_idx[0], 'Time']
        print(f"\n🌀 Transition to Full Chaos:")
        print(f"   Time when distance > {threshold}: {chaos_time:.4f} seconds")
        print(f"   (This is when trajectories become completely different)")
    
    # تفسير النتيجة
    print(f"\n🔍 Interpretation:")
    if lyapunov_from_regression > 0.1:
        print("   ✅ System is HIGHLY CHAOTIC (λ > 0.1)")
        print("   ✅ النظام فوضوي بشكل كبير")
    elif lyapunov_from_regression > 0.01:
        print("   ⚠️  System is MODERATELY CHAOTIC (0.01 < λ < 0.1)")
        print("   ⚠️  النظام فوضوي بشكل معتدل")
    elif lyapunov_from_regression > 0:
        print("   ℹ️  System is WEAKLY CHAOTIC (λ > 0 but small)")
        print("   ℹ️  النظام فوضوي بشكل ضعيف")
    else:
        print("   ❌ System is NOT CHAOTIC (λ ≤ 0)")
        print("   ❌ النظام غير فوضوي")
    
    print("\n" + "="*70 + "\n")

def main():
    """الدالة الرئيسية"""
    print("\n" + "="*70)
    print("🌀 LYAPUNOV EXPONENT VISUALIZATION")
    print("   تصور أس ليابونوف")
    print("="*70 + "\n")
    
    # تحميل البيانات
    df = load_data()
    if df is None:
        return
    
    # حساب الإحصائيات
    calculate_statistics(df)
    
    # إنشاء الرسوم البيانية
    print("📈 Generating visualizations...\n")
    
    try:
        plot_distance_evolution(df)
        plot_lyapunov_exponent(df)
        plot_chaos_transition(df)
        
        print("\n✅ All visualizations completed successfully!")
        print("\nGenerated files:")
        print("  - lyapunov_distance_evolution.png")
        print("  - lyapunov_exponent.png")
        print("  - chaos_transition.png")
        
    except Exception as e:
        print(f"\n❌ Error during visualization: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
