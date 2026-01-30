"""
Lab Results Analyzer - تحليل نتائج المختبر
A beautiful GUI application to visualize medical lab test results over time.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import matplotlib.dates as mdates
from datetime import datetime
import os

# Configure matplotlib for Arabic text support
plt.rcParams['font.family'] = ['Segoe UI', 'Arial', 'sans-serif']
plt.rcParams['axes.unicode_minus'] = False

class LabAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔬 Lab Results Analyzer - محلل نتائج المختبر")
        self.root.geometry("1400x900")
        self.root.minsize(1200, 800)
        
        # Color scheme - Modern dark theme
        self.colors = {
            'bg_dark': '#1a1a2e',
            'bg_medium': '#16213e',
            'bg_light': '#0f3460',
            'accent': '#e94560',
            'accent2': '#00d9ff',
            'text': '#ffffff',
            'text_dim': '#a0a0a0',
            'success': '#00ff88',
            'warning': '#ffc107',
            'chart_colors': ['#e94560', '#00d9ff', '#00ff88', '#ffc107', '#9b59b6']
        }
        
        # Configure root
        self.root.configure(bg=self.colors['bg_dark'])
        
        # Configure styles
        self.setup_styles()
        
        # Data storage
        self.df = None
        self.current_file = None
        
        # Create UI
        self.create_ui()
        
        # Auto-load the default file if exists
        default_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "g.csv")
        if os.path.exists(default_file):
            self.load_csv(default_file)
    
    def setup_styles(self):
        """Setup ttk styles for modern look"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure Treeview
        style.configure("Custom.Treeview",
                       background=self.colors['bg_medium'],
                       foreground=self.colors['text'],
                       fieldbackground=self.colors['bg_medium'],
                       borderwidth=0,
                       font=('Segoe UI', 10))
        
        style.configure("Custom.Treeview.Heading",
                       background=self.colors['bg_light'],
                       foreground=self.colors['accent2'],
                       font=('Segoe UI', 11, 'bold'),
                       borderwidth=0)
        
        style.map("Custom.Treeview",
                 background=[('selected', self.colors['accent'])],
                 foreground=[('selected', self.colors['text'])])
        
        # Configure Notebook
        style.configure("Custom.TNotebook",
                       background=self.colors['bg_dark'],
                       borderwidth=0)
        
        style.configure("Custom.TNotebook.Tab",
                       background=self.colors['bg_medium'],
                       foreground=self.colors['text'],
                       padding=[20, 10],
                       font=('Segoe UI', 11, 'bold'))
        
        style.map("Custom.TNotebook.Tab",
                 background=[('selected', self.colors['accent'])],
                 foreground=[('selected', self.colors['text'])])
    
    def create_ui(self):
        """Create the main user interface"""
        # Header
        self.create_header()
        
        # Main content area
        self.main_frame = tk.Frame(self.root, bg=self.colors['bg_dark'])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.main_frame, style="Custom.TNotebook")
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Tab 1: Data Table
        self.table_frame = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(self.table_frame, text="📊 Data Table - جدول البيانات")
        
        # Tab 2: Charts
        self.charts_frame = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(self.charts_frame, text="📈 Charts - الرسوم البيانية")
        
        # Tab 3: Statistics
        self.stats_frame = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(self.stats_frame, text="📋 Statistics - الإحصائيات")
        
        # Create table view
        self.create_table_view()
        
        # Create charts view
        self.create_charts_view()
        
        # Create statistics view
        self.create_stats_view()
    
    def create_header(self):
        """Create the header with title and controls"""
        header = tk.Frame(self.root, bg=self.colors['bg_medium'], height=80)
        header.pack(fill=tk.X, padx=20, pady=20)
        header.pack_propagate(False)
        
        # Title
        title_frame = tk.Frame(header, bg=self.colors['bg_medium'])
        title_frame.pack(side=tk.LEFT, padx=20, pady=10)
        
        title = tk.Label(title_frame, 
                        text="🔬 Lab Results Analyzer",
                        font=('Segoe UI', 24, 'bold'),
                        fg=self.colors['accent2'],
                        bg=self.colors['bg_medium'])
        title.pack(anchor='w')
        
        subtitle = tk.Label(title_frame,
                           text="محلل نتائج التحاليل الطبية",
                           font=('Segoe UI', 12),
                           fg=self.colors['text_dim'],
                           bg=self.colors['bg_medium'])
        subtitle.pack(anchor='w')
        
        # Buttons frame
        btn_frame = tk.Frame(header, bg=self.colors['bg_medium'])
        btn_frame.pack(side=tk.RIGHT, padx=20, pady=15)
        
        # Load file button
        self.load_btn = tk.Button(btn_frame,
                                  text="📂 Load CSV",
                                  font=('Segoe UI', 11, 'bold'),
                                  fg=self.colors['text'],
                                  bg=self.colors['accent'],
                                  activebackground=self.colors['accent2'],
                                  activeforeground=self.colors['text'],
                                  border=0,
                                  padx=20,
                                  pady=8,
                                  cursor='hand2',
                                  command=self.browse_file)
        self.load_btn.pack(side=tk.LEFT, padx=5)
        
        # Export button
        self.export_btn = tk.Button(btn_frame,
                                    text="💾 Export Charts",
                                    font=('Segoe UI', 11, 'bold'),
                                    fg=self.colors['text'],
                                    bg=self.colors['bg_light'],
                                    activebackground=self.colors['accent2'],
                                    activeforeground=self.colors['text'],
                                    border=0,
                                    padx=20,
                                    pady=8,
                                    cursor='hand2',
                                    command=self.export_charts)
        self.export_btn.pack(side=tk.LEFT, padx=5)
        
        # File info label
        self.file_label = tk.Label(header,
                                   text="No file loaded",
                                   font=('Segoe UI', 10),
                                   fg=self.colors['text_dim'],
                                   bg=self.colors['bg_medium'])
        self.file_label.pack(side=tk.RIGHT, padx=20)
    
    def create_table_view(self):
        """Create the data table view"""
        # Container with border effect
        container = tk.Frame(self.table_frame, bg=self.colors['bg_light'], padx=2, pady=2)
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        inner = tk.Frame(container, bg=self.colors['bg_medium'])
        inner.pack(fill=tk.BOTH, expand=True)
        
        # Treeview for data
        columns = ('Date', 'WBC', 'Hb', 'PLT', 'CRP', 'LDH')
        self.tree = ttk.Treeview(inner, columns=columns, show='headings', 
                                 style="Custom.Treeview", height=20)
        
        # Configure columns
        col_widths = {'Date': 150, 'WBC': 120, 'Hb': 120, 'PLT': 120, 'CRP': 120, 'LDH': 120}
        col_labels = {
            'Date': 'Date\nالتاريخ',
            'WBC': 'WBC\n(10³/µL)',
            'Hb': 'Hemoglobin\n(g/dL)',
            'PLT': 'Platelets\n(10³/µL)',
            'CRP': 'CRP\n(mg/L)',
            'LDH': 'LDH\n(U/L)'
        }
        
        for col in columns:
            self.tree.heading(col, text=col_labels[col], anchor='center')
            self.tree.column(col, width=col_widths[col], anchor='center')
        
        # Scrollbars
        y_scroll = ttk.Scrollbar(inner, orient=tk.VERTICAL, command=self.tree.yview)
        x_scroll = ttk.Scrollbar(inner, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        y_scroll.grid(row=0, column=1, sticky='ns')
        x_scroll.grid(row=1, column=0, sticky='ew')
        
        inner.grid_rowconfigure(0, weight=1)
        inner.grid_columnconfigure(0, weight=1)
        
        # Legend frame
        legend_frame = tk.Frame(self.table_frame, bg=self.colors['bg_dark'])
        legend_frame.pack(fill=tk.X, padx=10, pady=10)
        
        legend_text = """
        📌 Reference Ranges (Normal Values):
        • WBC (White Blood Cells): 4.5 - 11.0 × 10³/µL
        • Hb (Hemoglobin): 12.0 - 17.5 g/dL (varies by sex)
        • PLT (Platelets): 150 - 400 × 10³/µL
        • CRP (C-Reactive Protein): < 10 mg/L (normal < 3 mg/L)
        • LDH (Lactate Dehydrogenase): 140 - 280 U/L
        """
        
        legend = tk.Label(legend_frame,
                         text=legend_text,
                         font=('Consolas', 10),
                         fg=self.colors['text_dim'],
                         bg=self.colors['bg_dark'],
                         justify=tk.LEFT)
        legend.pack(anchor='w')
    
    def create_charts_view(self):
        """Create the charts view with all analysis graphs"""
        # Create scrollable canvas for charts
        canvas = tk.Canvas(self.charts_frame, bg=self.colors['bg_dark'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.charts_frame, orient="vertical", command=canvas.yview)
        self.scrollable_charts = tk.Frame(canvas, bg=self.colors['bg_dark'])
        
        self.scrollable_charts.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_charts, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Enable mouse wheel scrolling
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        
        # Placeholder for charts
        self.chart_container = self.scrollable_charts
    
    def create_stats_view(self):
        """Create the statistics view"""
        # Container
        container = tk.Frame(self.stats_frame, bg=self.colors['bg_dark'])
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Stats text widget
        self.stats_text = tk.Text(container,
                                  font=('Consolas', 11),
                                  fg=self.colors['text'],
                                  bg=self.colors['bg_medium'],
                                  insertbackground=self.colors['text'],
                                  selectbackground=self.colors['accent'],
                                  border=0,
                                  padx=20,
                                  pady=20,
                                  wrap=tk.WORD)
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        stats_scroll = ttk.Scrollbar(self.stats_text, command=self.stats_text.yview)
        stats_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.stats_text.configure(yscrollcommand=stats_scroll.set)
    
    def browse_file(self):
        """Open file browser to select CSV file"""
        filename = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.load_csv(filename)
    
    def load_csv(self, filepath):
        """Load and process CSV file"""
        try:
            # Read CSV
            self.df = pd.read_csv(filepath)
            self.current_file = filepath
            
            # Parse dates
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            self.df = self.df.sort_values('Date')
            
            # Update file label
            self.file_label.config(text=f"📄 {os.path.basename(filepath)}")
            
            # Update views
            self.update_table()
            self.update_charts()
            self.update_stats()
            
            pass
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file:\n{str(e)}")
    
    def update_table(self):
        """Update the data table with loaded data"""
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if self.df is None:
            return
        
        # Insert data
        for idx, row in self.df.iterrows():
            values = [
                row['Date'].strftime('%Y-%m-%d'),
                f"{row['WBC (10*3/uL)']:.2f}" if pd.notna(row['WBC (10*3/uL)']) else "—",
                f"{row['Hb (g/dL)']:.2f}" if pd.notna(row['Hb (g/dL)']) else "—",
                f"{row['PLT (10*3/uL)']:.2f}" if pd.notna(row['PLT (10*3/uL)']) else "—",
                f"{row['CRP (mg/L)']:.2f}" if pd.notna(row['CRP (mg/L)']) else "—",
                f"{row['LDH (U/L)']:.2f}" if pd.notna(row['LDH (U/L)']) else "—"
            ]
            self.tree.insert('', 'end', values=values)
    
    def update_charts(self):
        """Update all charts with loaded data"""
        # Clear existing charts
        for widget in self.chart_container.winfo_children():
            widget.destroy()
        
        if self.df is None:
            return
        
        # Chart configurations
        chart_configs = [
            ('WBC (10*3/uL)', 'White Blood Cells (WBC)', '10³/µL', self.colors['chart_colors'][0], (4.5, 11.0)),
            ('Hb (g/dL)', 'Hemoglobin (Hb)', 'g/dL', self.colors['chart_colors'][1], (12.0, 17.5)),
            ('PLT (10*3/uL)', 'Platelets (PLT)', '10³/µL', self.colors['chart_colors'][2], (150, 400)),
            ('CRP (mg/L)', 'C-Reactive Protein (CRP)', 'mg/L', self.colors['chart_colors'][3], (0, 10)),
            ('LDH (U/L)', 'Lactate Dehydrogenase (LDH)', 'U/L', self.colors['chart_colors'][4], (140, 280))
        ]
        
        for i, (col, title, unit, color, normal_range) in enumerate(chart_configs):
            self.create_single_chart(col, title, unit, color, normal_range, i)
    
    def create_single_chart(self, column, title, unit, color, normal_range, index):
        """Create a single chart for a specific test with zoom functionality"""
        # Main frame for chart
        chart_frame = tk.Frame(self.chart_container, bg=self.colors['bg_medium'], padx=10, pady=10)
        chart_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Filter valid data
        valid_data = self.df[['Date', column]].dropna()
        
        if len(valid_data) == 0:
            no_data = tk.Label(chart_frame,
                              text=f"No data available for {title}",
                              font=('Segoe UI', 12),
                              fg=self.colors['text_dim'],
                              bg=self.colors['bg_medium'])
            no_data.pack(pady=50)
            return
        
        # Create figure
        fig = Figure(figsize=(12, 4), dpi=100, facecolor=self.colors['bg_medium'])
        ax = fig.add_subplot(111)
        
        # Store original limits for reset
        original_xlim = None
        original_ylim = None
        
        # Style the axes
        ax.set_facecolor(self.colors['bg_dark'])
        ax.tick_params(colors=self.colors['text'], labelsize=9)
        ax.spines['bottom'].set_color(self.colors['text_dim'])
        ax.spines['left'].set_color(self.colors['text_dim'])
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        # Plot data
        dates = valid_data['Date']
        values = valid_data[column]
        
        # Line plot with markers
        ax.plot(dates, values, color=color, linewidth=2.5, marker='o', 
                markersize=8, markerfacecolor='white', markeredgecolor=color, 
                markeredgewidth=2, label=title, zorder=5)
        
        # Fill area under curve
        ax.fill_between(dates, values, alpha=0.2, color=color)
        
        # Add normal range shading
        if normal_range:
            ax.axhspan(normal_range[0], normal_range[1], alpha=0.15, 
                      color=self.colors['success'], label='Normal Range', zorder=1)
            ax.axhline(y=normal_range[0], color=self.colors['success'], 
                      linestyle='--', alpha=0.5, linewidth=1)
            ax.axhline(y=normal_range[1], color=self.colors['success'], 
                      linestyle='--', alpha=0.5, linewidth=1)
        
        # Add value annotations
        for x, y in zip(dates, values):
            ax.annotate(f'{y:.1f}', (x, y), textcoords="offset points", 
                       xytext=(0, 12), ha='center', fontsize=8, 
                       color=self.colors['text'], fontweight='bold')
        
        # Formatting
        ax.set_title(f'{title}', fontsize=14, fontweight='bold', 
                    color=self.colors['text'], pad=15)
        ax.set_xlabel('Date', fontsize=10, color=self.colors['text_dim'])
        ax.set_ylabel(f'{unit}', fontsize=10, color=self.colors['text_dim'])
        
        # Format dates
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        fig.autofmt_xdate()
        
        # Grid
        ax.grid(True, alpha=0.2, color=self.colors['text_dim'])
        
        # Legend
        ax.legend(loc='upper right', facecolor=self.colors['bg_medium'], 
                 edgecolor=self.colors['text_dim'], fontsize=9,
                 labelcolor=self.colors['text'])
        
        fig.tight_layout()
        
        # Embed canvas in tkinter
        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        
        # Store original limits after drawing
        original_xlim = ax.get_xlim()
        original_ylim = ax.get_ylim()
        
        # Create toolbar frame with custom zoom buttons
        toolbar_frame = tk.Frame(chart_frame, bg=self.colors['bg_light'])
        toolbar_frame.pack(fill=tk.X, pady=(5, 0))
        
        # Zoom state
        zoom_state = {'pan_mode': False, 'press_event': None}
        
        def zoom_in():
            """Zoom in by 20%"""
            xlim = ax.get_xlim()
            ylim = ax.get_ylim()
            x_center = (xlim[0] + xlim[1]) / 2
            y_center = (ylim[0] + ylim[1]) / 2
            x_range = (xlim[1] - xlim[0]) * 0.4  # Reduce range by 20%
            y_range = (ylim[1] - ylim[0]) * 0.4
            ax.set_xlim(x_center - x_range, x_center + x_range)
            ax.set_ylim(y_center - y_range, y_center + y_range)
            canvas.draw()
        
        def zoom_out():
            """Zoom out by 20%"""
            xlim = ax.get_xlim()
            ylim = ax.get_ylim()
            x_center = (xlim[0] + xlim[1]) / 2
            y_center = (ylim[0] + ylim[1]) / 2
            x_range = (xlim[1] - xlim[0]) * 0.6  # Increase range by 20%
            y_range = (ylim[1] - ylim[0]) * 0.6
            ax.set_xlim(x_center - x_range, x_center + x_range)
            ax.set_ylim(y_center - y_range, y_center + y_range)
            canvas.draw()
        
        def reset_zoom():
            """Reset to original view"""
            ax.set_xlim(original_xlim)
            ax.set_ylim(original_ylim)
            canvas.draw()
        
        def toggle_pan():
            """Toggle pan mode"""
            zoom_state['pan_mode'] = not zoom_state['pan_mode']
            if zoom_state['pan_mode']:
                pan_btn.config(bg=self.colors['accent'], text="Pan: ON")
            else:
                pan_btn.config(bg=self.colors['bg_medium'], text="Pan")
        
        # Connect scroll event for zoom
        def on_scroll(event):
            """Mouse scroll - zoom in/out smoothly toward cursor"""
            if event.inaxes == ax:
                base_scale = 1.15 if event.button == 'down' else 0.85
                cur_xlim = ax.get_xlim()
                cur_ylim = ax.get_ylim()
                xdata, ydata = event.xdata, event.ydata
                if xdata is None or ydata is None: return
                x_left = xdata - cur_xlim[0]
                x_right = cur_xlim[1] - xdata
                y_bottom = ydata - cur_ylim[0]
                y_top = cur_ylim[1] - ydata
                ax.set_xlim([xdata - x_left * base_scale, xdata + x_right * base_scale])
                ax.set_ylim([ydata - y_bottom * base_scale, ydata + y_top * base_scale])
                canvas.draw_idle()

        def on_press(event):
            """Mouse press for panning"""
            if zoom_state['pan_mode'] and event.inaxes == ax and event.button == 1:
                zoom_state['press_event'] = event
                zoom_state['start_xlim'] = ax.get_xlim()
                zoom_state['start_ylim'] = ax.get_ylim()
                zoom_state['start_x'] = event.x
                zoom_state['start_y'] = event.y

        def on_motion(event):
            """Mouse motion for smooth panning"""
            if zoom_state['pan_mode'] and zoom_state.get('press_event') and event.x is not None and event.y is not None:
                dx_pix = event.x - zoom_state['start_x']
                dy_pix = event.y - zoom_state['start_y']
                
                bbox = ax.get_window_extent()
                width, height = bbox.width, bbox.height
                
                x_range = zoom_state['start_xlim'][1] - zoom_state['start_xlim'][0]
                y_range = zoom_state['start_ylim'][1] - zoom_state['start_ylim'][0]
                
                dx_data = (dx_pix / width) * x_range
                dy_data = (dy_pix / height) * y_range
                
                ax.set_xlim(zoom_state['start_xlim'][0] - dx_data, zoom_state['start_xlim'][1] - dx_data)
                ax.set_ylim(zoom_state['start_ylim'][0] - dy_data, zoom_state['start_ylim'][1] - dy_data)
                canvas.draw_idle()

        canvas.mpl_connect('scroll_event', on_scroll)
        canvas.mpl_connect('button_press_event', on_press)
        canvas.mpl_connect('button_release_event', on_release)
        canvas.mpl_connect('motion_notify_event', on_motion)
        
        # Button style
        btn_style = {
            'font': ('Segoe UI', 10, 'bold'),
            'fg': self.colors['text'],
            'bg': self.colors['bg_medium'],
            'activebackground': self.colors['accent'],
            'activeforeground': self.colors['text'],
            'border': 0,
            'padx': 15,
            'pady': 5,
            'cursor': 'hand2'
        }
        
        # Toolbar label
        toolbar_label = tk.Label(toolbar_frame, 
                                text="Zoom Controls:",
                                font=('Segoe UI', 10),
                                fg=self.colors['text_dim'],
                                bg=self.colors['bg_light'])
        toolbar_label.pack(side=tk.LEFT, padx=10)
        
        # Zoom In button
        zoom_in_btn = tk.Button(toolbar_frame, text="+ Zoom In", command=zoom_in, **btn_style)
        zoom_in_btn.pack(side=tk.LEFT, padx=3)
        
        # Zoom Out button
        zoom_out_btn = tk.Button(toolbar_frame, text="- Zoom Out", command=zoom_out, **btn_style)
        zoom_out_btn.pack(side=tk.LEFT, padx=3)
        
        # Pan button
        pan_btn = tk.Button(toolbar_frame, text="Pan", command=toggle_pan, **btn_style)
        pan_btn.pack(side=tk.LEFT, padx=3)
        
        # Reset button
        reset_btn = tk.Button(toolbar_frame, text="Reset View", command=reset_zoom, **btn_style)
        reset_btn.pack(side=tk.LEFT, padx=3)
        
        # Hint label
        hint_label = tk.Label(toolbar_frame,
                             text="(Use mouse wheel to zoom, drag to pan when Pan mode is ON)",
                             font=('Segoe UI', 9),
                             fg=self.colors['text_dim'],
                             bg=self.colors['bg_light'])
        hint_label.pack(side=tk.RIGHT, padx=10)
        
        # Pack canvas widget
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Store figure reference for export
        if not hasattr(self, 'figures'):
            self.figures = []
        self.figures.append((fig, title))
    
    def update_stats(self):
        """Update statistics view"""
        self.stats_text.delete(1.0, tk.END)
        
        if self.df is None:
            self.stats_text.insert(tk.END, "No data loaded. Please load a CSV file.")
            return
        
        # Build statistics text
        stats = []
        stats.append("=" * 70)
        stats.append("📊 LABORATORY TEST STATISTICS - إحصائيات التحاليل المخبرية")
        stats.append("=" * 70)
        stats.append(f"\n📅 Date Range: {self.df['Date'].min().strftime('%Y-%m-%d')} to {self.df['Date'].max().strftime('%Y-%m-%d')}")
        stats.append(f"📈 Total Records: {len(self.df)}\n")
        
        # Statistics for each test
        test_configs = [
            ('WBC (10*3/uL)', 'White Blood Cells (WBC)', '10³/µL', (4.5, 11.0)),
            ('Hb (g/dL)', 'Hemoglobin (Hb)', 'g/dL', (12.0, 17.5)),
            ('PLT (10*3/uL)', 'Platelets (PLT)', '10³/µL', (150, 400)),
            ('CRP (mg/L)', 'C-Reactive Protein (CRP)', 'mg/L', (0, 10)),
            ('LDH (U/L)', 'Lactate Dehydrogenase (LDH)', 'U/L', (140, 280))
        ]
        
        for col, name, unit, normal_range in test_configs:
            valid_data = self.df[col].dropna()
            
            if len(valid_data) == 0:
                continue
            
            stats.append("-" * 70)
            stats.append(f"\n🔬 {name}")
            stats.append(f"   Reference Range: {normal_range[0]} - {normal_range[1]} {unit}\n")
            stats.append(f"   📊 Count:     {len(valid_data)} measurements")
            stats.append(f"   📉 Minimum:   {valid_data.min():.2f} {unit}")
            stats.append(f"   📈 Maximum:   {valid_data.max():.2f} {unit}")
            stats.append(f"   📐 Mean:      {valid_data.mean():.2f} {unit}")
            stats.append(f"   📏 Median:    {valid_data.median():.2f} {unit}")
            stats.append(f"   📊 Std Dev:   {valid_data.std():.2f} {unit}")
            
            # Check for abnormal values
            low_count = len(valid_data[valid_data < normal_range[0]])
            high_count = len(valid_data[valid_data > normal_range[1]])
            normal_count = len(valid_data) - low_count - high_count
            
            stats.append(f"\n   ✅ Normal:    {normal_count} ({normal_count/len(valid_data)*100:.1f}%)")
            stats.append(f"   ⬇️  Low:       {low_count} ({low_count/len(valid_data)*100:.1f}%)")
            stats.append(f"   ⬆️  High:      {high_count} ({high_count/len(valid_data)*100:.1f}%)")
            
            # Trend analysis
            if len(valid_data) >= 2:
                first_val = valid_data.iloc[0]
                last_val = valid_data.iloc[-1]
                change = ((last_val - first_val) / first_val) * 100
                trend = "📈 Increasing" if change > 5 else "📉 Decreasing" if change < -5 else "➡️ Stable"
                stats.append(f"\n   📊 Trend:     {trend} ({change:+.1f}% change)")
            
            stats.append("")
        
        stats.append("=" * 70)
        stats.append("📝 Note: This analysis is for informational purposes only.")
        stats.append("   Always consult with a healthcare professional for medical advice.")
        stats.append("=" * 70)
        
        # Insert text
        self.stats_text.insert(tk.END, '\n'.join(stats))
    
    def export_charts(self):
        """Export all charts as PNG images"""
        if not hasattr(self, 'figures') or not self.figures:
            messagebox.showwarning("Warning", "No charts to export. Please load data first.")
            return
        
        # Ask for directory
        export_dir = filedialog.askdirectory(title="Select Export Directory")
        if not export_dir:
            return
        
        try:
            for fig, title in self.figures:
                # Clean filename
                filename = title.replace(' ', '_').replace('/', '_').replace('(', '').replace(')', '')
                filepath = os.path.join(export_dir, f"{filename}.png")
                fig.savefig(filepath, dpi=150, bbox_inches='tight', 
                           facecolor=self.colors['bg_medium'], edgecolor='none')
            
            messagebox.showinfo("Success", f"Exported {len(self.figures)} charts to:\n{export_dir}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export charts:\n{str(e)}")


def main():
    root = tk.Tk()
    app = LabAnalyzerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
