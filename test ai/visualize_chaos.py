#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
تصور النظام الفيزيائي الفوضوي
Chaotic Physical System Visualization
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle
import os

# إعدادات matplotlib للغة العربية (اختياري)
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['figure.dpi'] = 100

def load_data(filename='chaotic_system_output.csv'):
    """تحميل بيانات المحاكاة"""
    if not os.path.exists(filename):
        print(f"❌ Error: File '{filename}' not found!")
        print("Please run the C++ simulation first.")
        return None
    
    df = pd.read_csv(filename)
    print(f"✅ Loaded {len(df)} data points from {filename}")
    return df

def plot_trajectory(df):
    """رسم مسار البندول المزدوج"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
    
    # مسار البندول الأول
    ax1.plot(df['X1'], df['Y1'], linewidth=0.5, alpha=0.6, color='blue', label='Pendulum 1')
    ax1.scatter(df['X1'].iloc[0], df['Y1'].iloc[0], color='green', s=100, zorder=5, label='Start')
    ax1.scatter(df['X1'].iloc[-1], df['Y1'].iloc[-1], color='red', s=100, zorder=5, label='End')
    ax1.set_xlabel('X Position (m)', fontsize=12)
    ax1.set_ylabel('Y Position (m)', fontsize=12)
    ax1.set_title('Pendulum 1 Trajectory - مسار البندول الأول', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.axis('equal')
    ax1.legend()
    
    # مسار البندول الثاني
    ax2.plot(df['X2'], df['Y2'], linewidth=0.5, alpha=0.6, color='red', label='Pendulum 2')
    ax2.scatter(df['X2'].iloc[0], df['Y2'].iloc[0], color='green', s=100, zorder=5, label='Start')
    ax2.scatter(df['X2'].iloc[-1], df['Y2'].iloc[-1], color='darkred', s=100, zorder=5, label='End')
    ax2.set_xlabel('X Position (m)', fontsize=12)
    ax2.set_ylabel('Y Position (m)', fontsize=12)
    ax2.set_title('Pendulum 2 Trajectory - مسار البندول الثاني', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.axis('equal')
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('trajectory.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: trajectory.png")
    plt.show()

def plot_phase_space(df):
    """رسم فضاء الطور (Phase Space)"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
    
    # فضاء الطور للبندول الأول
    scatter1 = ax1.scatter(df['Theta1'], df['Omega1'], c=df['Time'], 
                          cmap='viridis', s=1, alpha=0.6)
    ax1.set_xlabel('θ₁ (rad)', fontsize=12)
    ax1.set_ylabel('ω₁ (rad/s)', fontsize=12)
    ax1.set_title('Phase Space: Pendulum 1 - فضاء الطور: البندول الأول', 
                  fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    cbar1 = plt.colorbar(scatter1, ax=ax1)
    cbar1.set_label('Time (s)', fontsize=10)
    
    # فضاء الطور للبندول الثاني
    scatter2 = ax2.scatter(df['Theta2'], df['Omega2'], c=df['Time'], 
                          cmap='plasma', s=1, alpha=0.6)
    ax2.set_xlabel('θ₂ (rad)', fontsize=12)
    ax2.set_ylabel('ω₂ (rad/s)', fontsize=12)
    ax2.set_title('Phase Space: Pendulum 2 - فضاء الطور: البندول الثاني', 
                  fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    cbar2 = plt.colorbar(scatter2, ax=ax2)
    cbar2.set_label('Time (s)', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('phase_space.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: phase_space.png")
    plt.show()

def plot_energy_conservation(df):
    """رسم الحفاظ على الطاقة"""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # الطاقة عبر الزمن
    ax1.plot(df['Time'], df['Energy'], linewidth=1.5, color='darkblue')
    ax1.set_xlabel('Time (s)', fontsize=12)
    ax1.set_ylabel('Total Energy (J)', fontsize=12)
    ax1.set_title('Energy Conservation - الحفاظ على الطاقة', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    
    # حساب الانحراف عن الطاقة الابتدائية
    initial_energy = df['Energy'].iloc[0]
    energy_drift = df['Energy'] - initial_energy
    
    ax2.plot(df['Time'], energy_drift * 100 / initial_energy, 
             linewidth=1.5, color='red', label='Energy Drift')
    ax2.axhline(y=0, color='black', linestyle='--', linewidth=1, alpha=0.5)
    ax2.set_xlabel('Time (s)', fontsize=12)
    ax2.set_ylabel('Energy Drift (%)', fontsize=12)
    ax2.set_title('Energy Drift from Initial Value - انحراف الطاقة', 
                  fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    
    # إضافة إحصائيات
    max_drift = np.max(np.abs(energy_drift))
    avg_drift = np.mean(np.abs(energy_drift))
    textstr = f'Max Drift: {max_drift:.6e} J ({max_drift/initial_energy*100:.4f}%)\n'
    textstr += f'Avg Drift: {avg_drift:.6e} J ({avg_drift/initial_energy*100:.4f}%)'
    ax2.text(0.02, 0.98, textstr, transform=ax2.transAxes, fontsize=10,
             verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('energy_conservation.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: energy_conservation.png")
    plt.show()

def plot_angular_velocities(df):
    """رسم السرعات الزاوية"""
    fig, ax = plt.subplots(figsize=(14, 6))
    
    ax.plot(df['Time'], df['Omega1'], linewidth=1, alpha=0.7, 
            color='blue', label='ω₁ (Pendulum 1)')
    ax.plot(df['Time'], df['Omega2'], linewidth=1, alpha=0.7, 
            color='red', label='ω₂ (Pendulum 2)')
    
    ax.set_xlabel('Time (s)', fontsize=12)
    ax.set_ylabel('Angular Velocity (rad/s)', fontsize=12)
    ax.set_title('Angular Velocities - السرعات الزاوية', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=11)
    
    plt.tight_layout()
    plt.savefig('angular_velocities.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: angular_velocities.png")
    plt.show()

def plot_angles(df):
    """رسم الزوايا"""
    fig, ax = plt.subplots(figsize=(14, 6))
    
    ax.plot(df['Time'], np.degrees(df['Theta1']), linewidth=1, alpha=0.7, 
            color='blue', label='θ₁ (Pendulum 1)')
    ax.plot(df['Time'], np.degrees(df['Theta2']), linewidth=1, alpha=0.7, 
            color='red', label='θ₂ (Pendulum 2)')
    
    ax.set_xlabel('Time (s)', fontsize=12)
    ax.set_ylabel('Angle (degrees)', fontsize=12)
    ax.set_title('Angles Over Time - الزوايا عبر الزمن', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=11)
    
    plt.tight_layout()
    plt.savefig('angles.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: angles.png")
    plt.show()

def create_summary_plot(df):
    """إنشاء رسم ملخص شامل"""
    fig = plt.figure(figsize=(18, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    
    # 1. مسار البندول الثاني
    ax1 = fig.add_subplot(gs[0:2, 0:2])
    ax1.plot(df['X2'], df['Y2'], linewidth=0.5, alpha=0.6, color='red')
    ax1.scatter(df['X2'].iloc[0], df['Y2'].iloc[0], color='green', s=100, zorder=5)
    ax1.scatter(df['X2'].iloc[-1], df['Y2'].iloc[-1], color='darkred', s=100, zorder=5)
    ax1.set_xlabel('X (m)')
    ax1.set_ylabel('Y (m)')
    ax1.set_title('Trajectory', fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.axis('equal')
    
    # 2. فضاء الطور
    ax2 = fig.add_subplot(gs[0, 2])
    scatter = ax2.scatter(df['Theta1'], df['Omega1'], c=df['Time'], 
                         cmap='viridis', s=2, alpha=0.6)
    ax2.set_xlabel('θ₁ (rad)')
    ax2.set_ylabel('ω₁ (rad/s)')
    ax2.set_title('Phase Space', fontweight='bold')
    ax2.grid(True, alpha=0.3)
    
    # 3. الطاقة
    ax3 = fig.add_subplot(gs[1, 2])
    ax3.plot(df['Time'], df['Energy'], linewidth=1, color='darkblue')
    ax3.set_xlabel('Time (s)')
    ax3.set_ylabel('Energy (J)')
    ax3.set_title('Energy', fontweight='bold')
    ax3.grid(True, alpha=0.3)
    
    # 4. الزوايا
    ax4 = fig.add_subplot(gs[2, 0])
    ax4.plot(df['Time'], np.degrees(df['Theta1']), linewidth=1, alpha=0.7, label='θ₁')
    ax4.plot(df['Time'], np.degrees(df['Theta2']), linewidth=1, alpha=0.7, label='θ₂')
    ax4.set_xlabel('Time (s)')
    ax4.set_ylabel('Angle (°)')
    ax4.set_title('Angles', fontweight='bold')
    ax4.grid(True, alpha=0.3)
    ax4.legend()
    
    # 5. السرعات الزاوية
    ax5 = fig.add_subplot(gs[2, 1])
    ax5.plot(df['Time'], df['Omega1'], linewidth=1, alpha=0.7, label='ω₁')
    ax5.plot(df['Time'], df['Omega2'], linewidth=1, alpha=0.7, label='ω₂')
    ax5.set_xlabel('Time (s)')
    ax5.set_ylabel('ω (rad/s)')
    ax5.set_title('Angular Velocities', fontweight='bold')
    ax5.grid(True, alpha=0.3)
    ax5.legend()
    
    # 6. إحصائيات
    ax6 = fig.add_subplot(gs[2, 2])
    ax6.axis('off')
    
    stats_text = "📊 Simulation Statistics\n"
    stats_text += "=" * 30 + "\n\n"
    stats_text += f"Duration: {df['Time'].iloc[-1]:.2f} s\n"
    stats_text += f"Data Points: {len(df)}\n"
    stats_text += f"Time Step: {df['Time'].iloc[1]:.4f} s\n\n"
    stats_text += f"Initial Energy: {df['Energy'].iloc[0]:.6f} J\n"
    stats_text += f"Final Energy: {df['Energy'].iloc[-1]:.6f} J\n"
    energy_drift = df['Energy'].iloc[-1] - df['Energy'].iloc[0]
    stats_text += f"Energy Drift: {energy_drift:.6e} J\n"
    stats_text += f"Relative Error: {abs(energy_drift)/df['Energy'].iloc[0]*100:.4f}%\n\n"
    stats_text += f"θ₁ Range: [{np.degrees(df['Theta1'].min()):.1f}°, {np.degrees(df['Theta1'].max()):.1f}°]\n"
    stats_text += f"θ₂ Range: [{np.degrees(df['Theta2'].min()):.1f}°, {np.degrees(df['Theta2'].max()):.1f}°]\n"
    
    ax6.text(0.1, 0.9, stats_text, transform=ax6.transAxes, fontsize=9,
             verticalalignment='top', fontfamily='monospace',
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
    
    fig.suptitle('Chaotic Double Pendulum - Complete Analysis', 
                 fontsize=16, fontweight='bold', y=0.98)
    
    plt.savefig('summary_analysis.png', dpi=300, bbox_inches='tight')
    print("✅ Saved: summary_analysis.png")
    plt.show()

def print_statistics(df):
    """طباعة إحصائيات مفصلة"""
    print("\n" + "="*60)
    print("📊 DETAILED STATISTICS - إحصائيات مفصلة")
    print("="*60)
    
    print(f"\n⏱️  Time Information:")
    print(f"   Duration: {df['Time'].iloc[-1]:.4f} seconds")
    print(f"   Data Points: {len(df)}")
    print(f"   Average Time Step: {df['Time'].diff().mean():.6f} s")
    
    print(f"\n⚡ Energy Analysis:")
    initial_energy = df['Energy'].iloc[0]
    final_energy = df['Energy'].iloc[-1]
    energy_drift = final_energy - initial_energy
    print(f"   Initial Energy: {initial_energy:.10f} J")
    print(f"   Final Energy: {final_energy:.10f} J")
    print(f"   Energy Drift: {energy_drift:.10e} J")
    print(f"   Relative Error: {abs(energy_drift)/initial_energy*100:.6f}%")
    print(f"   Max Energy: {df['Energy'].max():.10f} J")
    print(f"   Min Energy: {df['Energy'].min():.10f} J")
    
    print(f"\n📐 Angle Statistics (Pendulum 1):")
    print(f"   Range: [{np.degrees(df['Theta1'].min()):.2f}°, {np.degrees(df['Theta1'].max()):.2f}°]")
    print(f"   Mean: {np.degrees(df['Theta1'].mean()):.2f}°")
    print(f"   Std Dev: {np.degrees(df['Theta1'].std()):.2f}°")
    
    print(f"\n📐 Angle Statistics (Pendulum 2):")
    print(f"   Range: [{np.degrees(df['Theta2'].min()):.2f}°, {np.degrees(df['Theta2'].max()):.2f}°]")
    print(f"   Mean: {np.degrees(df['Theta2'].mean()):.2f}°")
    print(f"   Std Dev: {np.degrees(df['Theta2'].std()):.2f}°")
    
    print(f"\n🔄 Angular Velocity Statistics (Pendulum 1):")
    print(f"   Range: [{df['Omega1'].min():.4f}, {df['Omega1'].max():.4f}] rad/s")
    print(f"   Mean: {df['Omega1'].mean():.4f} rad/s")
    print(f"   Std Dev: {df['Omega1'].std():.4f} rad/s")
    
    print(f"\n🔄 Angular Velocity Statistics (Pendulum 2):")
    print(f"   Range: [{df['Omega2'].min():.4f}, {df['Omega2'].max():.4f}] rad/s")
    print(f"   Mean: {df['Omega2'].mean():.4f} rad/s")
    print(f"   Std Dev: {df['Omega2'].std():.4f} rad/s")
    
    print("\n" + "="*60 + "\n")

def main():
    """الدالة الرئيسية"""
    print("\n" + "="*60)
    print("🌀 CHAOTIC SYSTEM VISUALIZATION")
    print("   تصور النظام الفيزيائي الفوضوي")
    print("="*60 + "\n")
    
    # تحميل البيانات
    df = load_data()
    if df is None:
        return
    
    # طباعة الإحصائيات
    print_statistics(df)
    
    # إنشاء الرسوم البيانية
    print("📈 Generating visualizations...\n")
    
    try:
        create_summary_plot(df)
        plot_trajectory(df)
        plot_phase_space(df)
        plot_energy_conservation(df)
        plot_angular_velocities(df)
        plot_angles(df)
        
        print("\n✅ All visualizations completed successfully!")
        print("\nGenerated files:")
        print("  - summary_analysis.png")
        print("  - trajectory.png")
        print("  - phase_space.png")
        print("  - energy_conservation.png")
        print("  - angular_velocities.png")
        print("  - angles.png")
        
    except Exception as e:
        print(f"\n❌ Error during visualization: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
