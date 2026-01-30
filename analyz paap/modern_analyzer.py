"""
Lab Results Analyzer - Modern Desktop App
تطبيق محلل نتائج المختبر - تصميم عصري
Built with CustomTkinter for beautiful modern UI
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.dates as mdates
from datetime import datetime
import os

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class ModernLabAnalyzer(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("Lab Results Analyzer - محلل نتائج المختبر")
        self.geometry("1400x900")
        self.minsize(1200, 800)
        
        # Color palette
        self.colors = {
            'primary': '#6366f1',
            'primary_dark': '#4f46e5',
            'secondary': '#06b6d4',
            'success': '#10b981',
            'warning': '#f59e0b',
            'danger': '#ef4444',
            'bg_dark': '#0f172a',
            'bg_card': '#1e293b',
            'bg_hover': '#334155',
            'text': '#f8fafc',
            'text_dim': '#94a3b8',
            'border': '#475569',
            'chart_colors': ['#6366f1', '#06b6d4', '#10b981', '#f59e0b', '#ef4444']
        }
        
        # Configure appearance
        self.configure(fg_color=self.colors['bg_dark'])
        
        # Data storage
        self.df = None
        self.current_file = None
        self.figures = []
        self.chart_frames = []
        
        # Build UI
        self.create_ui()
        
        # Auto-load default file
        base_path = os.path.dirname(os.path.abspath(__file__))
        default_file = os.path.join(base_path, "g.csv")
        if os.path.exists(default_file):
            self.load_csv(default_file)
            
        # Set window icon
        icon_path = os.path.join(base_path, "icon.png")
        if os.path.exists(icon_path):
            try:
                from PIL import Image, ImageTk
                img = Image.open(icon_path)
                photo = ImageTk.PhotoImage(img)
                self.wm_iconphoto(True, photo)
            except Exception:
                pass
    
    def create_ui(self):
        """Create the main user interface"""
        # Main container
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        self.create_header()
        
        # Stats cards
        self.create_stats_cards()
        
        # Tab view
        self.create_tabs()
    
    def create_header(self):
        """Create the header section"""
        header = ctk.CTkFrame(self.main_container, fg_color=self.colors['bg_card'], 
                             corner_radius=15, height=100)
        header.pack(fill="x", pady=(0, 20))
        header.pack_propagate(False)
        
        # Left side - Logo and title
        left_frame = ctk.CTkFrame(header, fg_color="transparent")
        left_frame.pack(side="left", padx=25, pady=20)
        
        # Logo icon
        logo_frame = ctk.CTkFrame(left_frame, fg_color=self.colors['primary'],
                                  corner_radius=12, width=50, height=50)
        logo_frame.pack(side="left", padx=(0, 15))
        logo_frame.pack_propagate(False)
        
        logo_label = ctk.CTkLabel(logo_frame, text="🔬", font=ctk.CTkFont(size=24))
        logo_label.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        title_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
        title_frame.pack(side="left")
        
        title = ctk.CTkLabel(title_frame, text="Lab Results Analyzer",
                            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
                            text_color=self.colors['text'])
        title.pack(anchor="w")
        
        subtitle = ctk.CTkLabel(title_frame, text="محلل نتائج التحاليل الطبية",
                               font=ctk.CTkFont(family="Segoe UI", size=13),
                               text_color=self.colors['text_dim'])
        subtitle.pack(anchor="w")
        
        # Right side - Actions
        right_frame = ctk.CTkFrame(header, fg_color="transparent")
        right_frame.pack(side="right", padx=25, pady=20)
        
        # File info
        self.file_label = ctk.CTkLabel(right_frame, text="📄 No file loaded",
                                       font=ctk.CTkFont(size=12),
                                       text_color=self.colors['text_dim'])
        self.file_label.pack(side="left", padx=15)
        
        # Load button
        load_btn = ctk.CTkButton(right_frame, text="📂  Load CSV",
                                font=ctk.CTkFont(size=13, weight="bold"),
                                fg_color=self.colors['primary'],
                                hover_color=self.colors['primary_dark'],
                                corner_radius=10,
                                height=40, width=140,
                                command=self.browse_file)
        load_btn.pack(side="left", padx=5)
        
        # Export button
        export_btn = ctk.CTkButton(right_frame, text="💾  Export",
                                  font=ctk.CTkFont(size=13, weight="bold"),
                                  fg_color=self.colors['bg_hover'],
                                  hover_color=self.colors['border'],
                                  corner_radius=10,
                                  height=40, width=120,
                                  command=self.export_charts)
        export_btn.pack(side="left", padx=5)
    
    def create_stats_cards(self):
        """Create statistics cards"""
        stats_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        stats_frame.pack(fill="x", pady=(0, 20))
        
        # Configure grid
        for i in range(4):
            stats_frame.grid_columnconfigure(i, weight=1)
        
        # Card data
        cards_data = [
            ("📅", "نطاق التاريخ", "--", self.colors['primary']),
            ("📈", "إجمالي السجلات", "0", self.colors['secondary']),
            ("✅", "نتائج طبيعية", "--", self.colors['success']),
            ("⚠️", "نتائج غير طبيعية", "--", self.colors['warning'])
        ]
        
        self.stat_labels = []
        
        for i, (icon, label, value, color) in enumerate(cards_data):
            card = ctk.CTkFrame(stats_frame, fg_color=self.colors['bg_card'],
                               corner_radius=15, height=100)
            card.grid(row=0, column=i, sticky="nsew", padx=8, pady=5)
            card.grid_propagate(False)
            
            # Accent bar (using label as colored bar)
            accent = ctk.CTkLabel(card, text="", fg_color=color, width=4, height=60, corner_radius=2)
            accent.place(x=8, y=20)
            
            # Content
            content = ctk.CTkFrame(card, fg_color="transparent")
            content.place(relx=0.55, rely=0.5, anchor="center")
            
            # Icon
            icon_label = ctk.CTkLabel(content, text=icon, font=ctk.CTkFont(size=28))
            icon_label.pack(side="left", padx=(0, 15))
            
            # Text
            text_frame = ctk.CTkFrame(content, fg_color="transparent")
            text_frame.pack(side="left")
            
            label_widget = ctk.CTkLabel(text_frame, text=label,
                                       font=ctk.CTkFont(size=12),
                                       text_color=self.colors['text_dim'])
            label_widget.pack(anchor="w")
            
            value_widget = ctk.CTkLabel(text_frame, text=value,
                                       font=ctk.CTkFont(size=20, weight="bold"),
                                       text_color=self.colors['text'])
            value_widget.pack(anchor="w")
            
            self.stat_labels.append(value_widget)
    
    def create_tabs(self):
        """Create tab view"""
        self.tabview = ctk.CTkTabview(self.main_container,
                                      fg_color=self.colors['bg_card'],
                                      segmented_button_fg_color=self.colors['bg_hover'],
                                      segmented_button_selected_color=self.colors['primary'],
                                      segmented_button_selected_hover_color=self.colors['primary_dark'],
                                      segmented_button_unselected_color=self.colors['bg_hover'],
                                      segmented_button_unselected_hover_color=self.colors['border'],
                                      corner_radius=15)
        self.tabview.pack(fill="both", expand=True)
        
        # Add tabs
        self.tab_charts = self.tabview.add("📈 الرسوم البيانية")
        self.tab_table = self.tabview.add("📊 جدول البيانات")
        self.tab_stats = self.tabview.add("📋 الإحصائيات")
        
        self.tabview.set("📈 الرسوم البيانية")
        
        # Create tab contents
        self.create_charts_tab()
        self.create_table_tab()
        self.create_stats_tab()
    
    def create_charts_tab(self):
        """Create charts tab content"""
        # Scrollable frame for charts
        self.charts_scroll = ctk.CTkScrollableFrame(self.tab_charts,
                                                    fg_color="transparent",
                                                    scrollbar_button_color=self.colors['border'],
                                                    scrollbar_button_hover_color=self.colors['primary'])
        self.charts_scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Empty state
        self.charts_empty = ctk.CTkFrame(self.charts_scroll, fg_color="transparent")
        self.charts_empty.pack(fill="both", expand=True, pady=100)
        
        empty_icon = ctk.CTkLabel(self.charts_empty, text="📊",
                                  font=ctk.CTkFont(size=60))
        empty_icon.pack()
        
        empty_text = ctk.CTkLabel(self.charts_empty, text="لا توجد بيانات",
                                  font=ctk.CTkFont(size=20, weight="bold"),
                                  text_color=self.colors['text'])
        empty_text.pack(pady=(20, 5))
        
        empty_desc = ctk.CTkLabel(self.charts_empty, 
                                  text="قم بتحميل ملف CSV لعرض الرسوم البيانية",
                                  font=ctk.CTkFont(size=14),
                                  text_color=self.colors['text_dim'])
        empty_desc.pack()
    
    def create_table_tab(self):
        """Create table tab content"""
        # Container
        container = ctk.CTkFrame(self.tab_table, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Table header
        header_frame = ctk.CTkFrame(container, fg_color=self.colors['bg_hover'],
                                   corner_radius=10, height=50)
        header_frame.pack(fill="x", pady=(0, 2))
        header_frame.pack_propagate(False)
        
        headers = ["التاريخ", "WBC", "Hb", "PLT", "CRP", "LDH"]
        for i, header in enumerate(headers):
            header_frame.grid_columnconfigure(i, weight=1)
            lbl = ctk.CTkLabel(header_frame, text=header,
                              font=ctk.CTkFont(size=13, weight="bold"),
                              text_color=self.colors['text'])
            lbl.grid(row=0, column=i, sticky="nsew", padx=10, pady=15)
        
        # Scrollable table body
        self.table_scroll = ctk.CTkScrollableFrame(container,
                                                   fg_color="transparent",
                                                   scrollbar_button_color=self.colors['border'],
                                                   scrollbar_button_hover_color=self.colors['primary'])
        self.table_scroll.pack(fill="both", expand=True)
        
        for i in range(6):
            self.table_scroll.grid_columnconfigure(i, weight=1)
        
        # Reference card
        ref_frame = ctk.CTkFrame(container, fg_color=self.colors['bg_hover'],
                                corner_radius=10)
        ref_frame.pack(fill="x", pady=(15, 0))
        
        ref_title = ctk.CTkLabel(ref_frame, text="📌 المعدلات الطبيعية (Reference Ranges)",
                                font=ctk.CTkFont(size=14, weight="bold"),
                                text_color=self.colors['text'])
        ref_title.pack(anchor="w", padx=20, pady=(15, 10))
        
        refs = [
            ("WBC", "4.5 - 11.0 × 10³/µL"),
            ("Hb", "12.0 - 17.5 g/dL"),
            ("PLT", "150 - 400 × 10³/µL"),
            ("CRP", "< 10 mg/L"),
            ("LDH", "140 - 280 U/L")
        ]
        
        refs_container = ctk.CTkFrame(ref_frame, fg_color="transparent")
        refs_container.pack(fill="x", padx=20, pady=(0, 15))
        
        for i, (name, range_val) in enumerate(refs):
            refs_container.grid_columnconfigure(i, weight=1)
            
            ref_item = ctk.CTkFrame(refs_container, fg_color=self.colors['bg_card'],
                                   corner_radius=8)
            ref_item.grid(row=0, column=i, sticky="ew", padx=5, pady=5)
            
            name_lbl = ctk.CTkLabel(ref_item, text=name,
                                   font=ctk.CTkFont(size=12, weight="bold"),
                                   text_color=self.colors['secondary'])
            name_lbl.pack(pady=(8, 2))
            
            range_lbl = ctk.CTkLabel(ref_item, text=range_val,
                                    font=ctk.CTkFont(size=11),
                                    text_color=self.colors['text_dim'])
            range_lbl.pack(pady=(0, 8))
    
    def create_stats_tab(self):
        """Create statistics tab content"""
        self.stats_scroll = ctk.CTkScrollableFrame(self.tab_stats,
                                                   fg_color="transparent",
                                                   scrollbar_button_color=self.colors['border'],
                                                   scrollbar_button_hover_color=self.colors['primary'])
        self.stats_scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Empty state
        self.stats_empty = ctk.CTkFrame(self.stats_scroll, fg_color="transparent")
        self.stats_empty.pack(fill="both", expand=True, pady=100)
        
        empty_icon = ctk.CTkLabel(self.stats_empty, text="📋",
                                  font=ctk.CTkFont(size=60))
        empty_icon.pack()
        
        empty_text = ctk.CTkLabel(self.stats_empty, text="لا توجد إحصائيات",
                                  font=ctk.CTkFont(size=20, weight="bold"),
                                  text_color=self.colors['text'])
        empty_text.pack(pady=(20, 5))
    
    def browse_file(self):
        """Open file browser"""
        filename = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.load_csv(filename)
    
    def load_csv(self, filepath):
        """Load CSV file"""
        try:
            self.df = pd.read_csv(filepath)
            self.current_file = filepath
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            self.df = self.df.sort_values('Date')
            
            self.file_label.configure(text=f"📄 {os.path.basename(filepath)}")
            
            self.update_stats_cards()
            self.update_charts()
            self.update_table()
            self.update_statistics()
            
            pass
            
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل تحميل الملف:\n{str(e)}")
    
    def update_stats_cards(self):
        """Update statistics cards"""
        if self.df is None:
            return
        
        # Date range
        date_range = f"{self.df['Date'].min().strftime('%Y-%m')} → {self.df['Date'].max().strftime('%Y-%m')}"
        self.stat_labels[0].configure(text=date_range)
        
        # Total records
        self.stat_labels[1].configure(text=str(len(self.df)))
        
        # Calculate normal/abnormal (simplified)
        normal_count = 0
        abnormal_count = 0
        
        ranges = {
            'WBC (10*3/uL)': (4.5, 11.0),
            'Hb (g/dL)': (12.0, 17.5),
            'PLT (10*3/uL)': (150, 400),
            'CRP (mg/L)': (0, 10),
            'LDH (U/L)': (140, 280)
        }
        
        for col, (low, high) in ranges.items():
            valid = self.df[col].dropna()
            normal_count += len(valid[(valid >= low) & (valid <= high)])
            abnormal_count += len(valid[(valid < low) | (valid > high)])
        
        total = normal_count + abnormal_count
        if total > 0:
            self.stat_labels[2].configure(text=f"{normal_count/total*100:.0f}%")
            self.stat_labels[3].configure(text=f"{abnormal_count/total*100:.0f}%")
    
    def update_charts(self):
        """Update all charts"""
        # Clear existing
        self.charts_empty.destroy()
        for frame in self.chart_frames:
            frame.destroy()
        self.chart_frames = []
        self.figures = []
        
        if self.df is None:
            return
        
        # Chart configs
        configs = [
            ('WBC (10*3/uL)', 'White Blood Cells (WBC)', '10³/µL', (4.5, 11.0), 0),
            ('Hb (g/dL)', 'Hemoglobin (Hb)', 'g/dL', (12.0, 17.5), 1),
            ('PLT (10*3/uL)', 'Platelets (PLT)', '10³/µL', (150, 400), 2),
            ('CRP (mg/L)', 'C-Reactive Protein (CRP)', 'mg/L', (0, 10), 3),
            ('LDH (U/L)', 'Lactate Dehydrogenase (LDH)', 'U/L', (140, 280), 4)
        ]
        
        for col, title, unit, normal_range, idx in configs:
            self.create_chart(col, title, unit, normal_range, idx)
    
    def create_chart(self, column, title, unit, normal_range, color_idx):
        """Create a single chart"""
        valid_data = self.df[['Date', column]].dropna()
        
        if len(valid_data) == 0:
            return
        
        # Chart frame
        chart_frame = ctk.CTkFrame(self.charts_scroll, fg_color=self.colors['bg_hover'],
                                   corner_radius=15)
        chart_frame.pack(fill="x", pady=10, padx=5)
        self.chart_frames.append(chart_frame)
        
        # Title
        title_label = ctk.CTkLabel(chart_frame, text=f"📊 {title}",
                                   font=ctk.CTkFont(size=16, weight="bold"),
                                   text_color=self.colors['text'])
        title_label.pack(anchor="w", padx=20, pady=(15, 5))
        
        # Create figure
        fig = Figure(figsize=(12, 3.5), dpi=100, facecolor='#334155')
        ax = fig.add_subplot(111)
        
        color = self.colors['chart_colors'][color_idx]
        
        # Style
        ax.set_facecolor('#1e293b')
        ax.tick_params(colors='#94a3b8', labelsize=9)
        ax.spines['bottom'].set_color('#475569')
        ax.spines['left'].set_color('#475569')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        # Plot
        dates = valid_data['Date']
        values = valid_data[column]
        
        ax.plot(dates, values, color=color, linewidth=2.5, marker='o',
                markersize=8, markerfacecolor='white', markeredgecolor=color,
                markeredgewidth=2, zorder=5)
        ax.fill_between(dates, values, alpha=0.15, color=color)
        
        # Normal range
        ax.axhspan(normal_range[0], normal_range[1], alpha=0.1,
                  color='#10b981', zorder=1)
        ax.axhline(y=normal_range[0], color='#10b981', linestyle='--',
                  alpha=0.4, linewidth=1)
        ax.axhline(y=normal_range[1], color='#10b981', linestyle='--',
                  alpha=0.4, linewidth=1)
        
        # Annotations
        for x, y in zip(dates, values):
            ax.annotate(f'{y:.1f}', (x, y), textcoords="offset points",
                       xytext=(0, 10), ha='center', fontsize=8,
                       color='#f8fafc', fontweight='bold')
        
        ax.set_xlabel('Date', fontsize=10, color='#94a3b8')
        ax.set_ylabel(unit, fontsize=10, color='#94a3b8')
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        ax.grid(True, alpha=0.15, color='#475569')
        fig.autofmt_xdate()
        fig.tight_layout()
        
        # Canvas
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # Store original limits
        orig_xlim = ax.get_xlim()
        orig_ylim = ax.get_ylim()
        
        # Drag state for pan functionality
        drag_state = {'active': False, 'start_x': None, 'start_y': None, 'start_xlim': None, 'start_ylim': None}
        
        def on_press(event):
            """Mouse press - start dragging"""
            if event.inaxes == ax and event.button == 1:  # Left click
                drag_state['active'] = True
                drag_state['start_x'] = event.x
                drag_state['start_y'] = event.y
                drag_state['start_xlim'] = ax.get_xlim()
                drag_state['start_ylim'] = ax.get_ylim()
                canvas.get_tk_widget().config(cursor="fleur")  # Move cursor
        
        def on_release(event):
            """Mouse release - stop dragging"""
            drag_state['active'] = False
            canvas.get_tk_widget().config(cursor="")  # Reset cursor
        
        def on_motion(event):
            """Mouse motion - drag to pan (Google Maps style)"""
            if drag_state['active'] and event.x is not None and event.y is not None:
                # Calculate the pixel displacement
                dx_pix = event.x - drag_state['start_x']
                dy_pix = event.y - drag_state['start_y']
                
                # Get the pixel width/height of the axes
                bbox = ax.get_window_extent()
                width = bbox.width
                height = bbox.height
                
                # Calculate how many data units per pixel
                x_range = drag_state['start_xlim'][1] - drag_state['start_xlim'][0]
                y_range = drag_state['start_ylim'][1] - drag_state['start_ylim'][0]
                
                dx_data = (dx_pix / width) * x_range
                dy_data = (dy_pix / height) * y_range
                
                # Set new limits based on the initial state and displacement
                ax.set_xlim(drag_state['start_xlim'][0] - dx_data, drag_state['start_xlim'][1] - dx_data)
                ax.set_ylim(drag_state['start_ylim'][0] - dy_data, drag_state['start_ylim'][1] - dy_data)
                canvas.draw_idle()
        
        def on_scroll(event):
            """Mouse scroll - zoom in/out smoothly toward cursor"""
            if event.inaxes == ax:
                # Determine zoom factor (smaller = smoother)
                base_scale = 1.15 if event.button == 'down' else 0.85
                
                # Get current view
                cur_xlim = ax.get_xlim()
                cur_ylim = ax.get_ylim()
                
                # Get cursor position in data coordinates
                xdata = event.xdata
                ydata = event.ydata
                
                if xdata is None or ydata is None: return
                
                # Distance from cursor to boundaries
                x_left = xdata - cur_xlim[0]
                x_right = cur_xlim[1] - xdata
                y_bottom = ydata - cur_ylim[0]
                y_top = cur_ylim[1] - ydata
                
                # Apply scaling
                ax.set_xlim([xdata - x_left * base_scale, xdata + x_right * base_scale])
                ax.set_ylim([ydata - y_bottom * base_scale, ydata + y_top * base_scale])
                canvas.draw_idle()
        
        # Connect mouse events
        canvas.mpl_connect('button_press_event', on_press)
        canvas.mpl_connect('button_release_event', on_release)
        canvas.mpl_connect('motion_notify_event', on_motion)
        canvas.mpl_connect('scroll_event', on_scroll)
        
        # Zoom controls
        controls = ctk.CTkFrame(chart_frame, fg_color="transparent")
        controls.pack(fill="x", padx=20, pady=(0, 15))
        
        def zoom_in():
            xlim = ax.get_xlim()
            ylim = ax.get_ylim()
            ax.set_xlim((xlim[0] + xlim[1])/2 - (xlim[1]-xlim[0])*0.35,
                       (xlim[0] + xlim[1])/2 + (xlim[1]-xlim[0])*0.35)
            ax.set_ylim((ylim[0] + ylim[1])/2 - (ylim[1]-ylim[0])*0.35,
                       (ylim[0] + ylim[1])/2 + (ylim[1]-ylim[0])*0.35)
            canvas.draw()
        
        def zoom_out():
            xlim = ax.get_xlim()
            ylim = ax.get_ylim()
            ax.set_xlim((xlim[0] + xlim[1])/2 - (xlim[1]-xlim[0])*0.65,
                       (xlim[0] + xlim[1])/2 + (xlim[1]-xlim[0])*0.65)
            ax.set_ylim((ylim[0] + ylim[1])/2 - (ylim[1]-ylim[0])*0.65,
                       (ylim[0] + ylim[1])/2 + (ylim[1]-ylim[0])*0.65)
            canvas.draw()
        
        def reset():
            ax.set_xlim(orig_xlim)
            ax.set_ylim(orig_ylim)
            canvas.draw()
        
        # Action Buttons
        ctk.CTkButton(controls, text="🔍+ تكبير", width=100, height=32,
                     fg_color=self.colors['bg_card'], hover_color=self.colors['primary'],
                     corner_radius=8, command=zoom_in).pack(side="left", padx=5)
        
        ctk.CTkButton(controls, text="🔍- تصغير", width=100, height=32,
                     fg_color=self.colors['bg_card'], hover_color=self.colors['primary'],
                     corner_radius=8, command=zoom_out).pack(side="left", padx=5)
        
        ctk.CTkButton(controls, text="↺ إعادة الضبط", width=120, height=32,
                     fg_color=self.colors['bg_hover'], hover_color=self.colors['border'],
                     corner_radius=8, command=reset).pack(side="left", padx=5)
        
        # Interaction Hint
        hint_label = ctk.CTkLabel(controls, 
                                 text="💡 نصيحة: يمكنك سحب الرسم للتحريك ↔️ واستخدام عجلة الماوس للزوم 🔍",
                                 font=ctk.CTkFont(size=12),
                                 text_color=self.colors['text_dim'])
        hint_label.pack(side="right", padx=10)
        
        self.figures.append((fig, title))
    
    def update_table(self):
        """Update data table"""
        # Clear existing rows
        for widget in self.table_scroll.winfo_children():
            widget.destroy()
        
        if self.df is None:
            return
        
        for row_idx, (_, row) in enumerate(self.df.iterrows()):
            row_color = self.colors['bg_card'] if row_idx % 2 == 0 else self.colors['bg_hover']
            
            row_frame = ctk.CTkFrame(self.table_scroll, fg_color=row_color,
                                     corner_radius=0, height=45)
            row_frame.pack(fill="x", pady=1)
            row_frame.pack_propagate(False)
            
            for i in range(6):
                row_frame.grid_columnconfigure(i, weight=1)
            
            values = [
                row['Date'].strftime('%Y-%m-%d'),
                f"{row['WBC (10*3/uL)']:.2f}" if pd.notna(row['WBC (10*3/uL)']) else "—",
                f"{row['Hb (g/dL)']:.2f}" if pd.notna(row['Hb (g/dL)']) else "—",
                f"{row['PLT (10*3/uL)']:.2f}" if pd.notna(row['PLT (10*3/uL)']) else "—",
                f"{row['CRP (mg/L)']:.2f}" if pd.notna(row['CRP (mg/L)']) else "—",
                f"{row['LDH (U/L)']:.2f}" if pd.notna(row['LDH (U/L)']) else "—"
            ]
            
            for col_idx, val in enumerate(values):
                lbl = ctk.CTkLabel(row_frame, text=val,
                                  font=ctk.CTkFont(size=12),
                                  text_color=self.colors['text'])
                lbl.grid(row=0, column=col_idx, sticky="nsew", padx=10, pady=12)
    
    def update_statistics(self):
        """Update statistics tab"""
        self.stats_empty.destroy()
        
        for widget in self.stats_scroll.winfo_children():
            widget.destroy()
        
        if self.df is None:
            return
        
        configs = [
            ('WBC (10*3/uL)', 'White Blood Cells (WBC)', '10³/µL', (4.5, 11.0)),
            ('Hb (g/dL)', 'Hemoglobin (Hb)', 'g/dL', (12.0, 17.5)),
            ('PLT (10*3/uL)', 'Platelets (PLT)', '10³/µL', (150, 400)),
            ('CRP (mg/L)', 'C-Reactive Protein (CRP)', 'mg/L', (0, 10)),
            ('LDH (U/L)', 'Lactate Dehydrogenase (LDH)', 'U/L', (140, 280))
        ]
        
        for col, name, unit, normal_range in configs:
            valid_data = self.df[col].dropna()
            if len(valid_data) == 0:
                continue
            
            # Stat card
            card = ctk.CTkFrame(self.stats_scroll, fg_color=self.colors['bg_hover'],
                               corner_radius=15)
            card.pack(fill="x", pady=8, padx=5)
            
            # Title
            title = ctk.CTkLabel(card, text=f"🔬 {name}",
                                font=ctk.CTkFont(size=16, weight="bold"),
                                text_color=self.colors['text'])
            title.pack(anchor="w", padx=20, pady=(15, 5))
            
            ref_label = ctk.CTkLabel(card, text=f"المعدل الطبيعي: {normal_range[0]} - {normal_range[1]} {unit}",
                                    font=ctk.CTkFont(size=12),
                                    text_color=self.colors['text_dim'])
            ref_label.pack(anchor="w", padx=20, pady=(0, 10))
            
            # Stats grid
            grid = ctk.CTkFrame(card, fg_color="transparent")
            grid.pack(fill="x", padx=20, pady=(0, 15))
            
            stats = [
                ("العدد", f"{len(valid_data)}"),
                ("الأدنى", f"{valid_data.min():.2f}"),
                ("الأقصى", f"{valid_data.max():.2f}"),
                ("المتوسط", f"{valid_data.mean():.2f}"),
                ("الوسيط", f"{valid_data.median():.2f}")
            ]
            
            for i in range(5):
                grid.grid_columnconfigure(i, weight=1)
            
            for i, (label, value) in enumerate(stats):
                stat_frame = ctk.CTkFrame(grid, fg_color=self.colors['bg_card'],
                                         corner_radius=10)
                stat_frame.grid(row=0, column=i, sticky="ew", padx=5, pady=5)
                
                ctk.CTkLabel(stat_frame, text=value,
                            font=ctk.CTkFont(size=18, weight="bold"),
                            text_color=self.colors['secondary']).pack(pady=(10, 2))
                ctk.CTkLabel(stat_frame, text=label,
                            font=ctk.CTkFont(size=11),
                            text_color=self.colors['text_dim']).pack(pady=(0, 10))
    
    def export_charts(self):
        """Export charts as images"""
        if not self.figures:
            messagebox.showwarning("تنبيه", "لا توجد رسوم بيانية للتصدير")
            return
        
        export_dir = filedialog.askdirectory(title="اختر مجلد التصدير")
        if not export_dir:
            return
        
        try:
            for fig, title in self.figures:
                filename = title.replace(' ', '_').replace('(', '').replace(')', '')
                fig.savefig(os.path.join(export_dir, f"{filename}.png"),
                           dpi=150, bbox_inches='tight', facecolor='#334155')
            messagebox.showinfo("نجاح", f"تم تصدير {len(self.figures)} رسم بياني")
        except Exception as e:
            messagebox.showerror("خطأ", f"فشل التصدير:\n{str(e)}")


if __name__ == "__main__":
    app = ModernLabAnalyzer()
    app.mainloop()
