import pandas as pd
import numpy as np
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import seaborn as sns
import io
from datetime import datetime, timedelta

class PandasDataManipulationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pandas Data Manipulation Toolkit")
        self.root.geometry("1400x900")
        self.root.configure(bg='#f5f5f5')
        
        # Initialize data
        self.df = None
        self.df_backup = None
        self.current_figure = None
        
        # Setup the UI
        self.setup_ui()
        
        # Load sample data
        self.load_sample_data()
        
    def setup_ui(self):
        # Create main frames
        control_frame = tk.Frame(self.root, bg='#2c3e50', width=300)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)
        control_frame.pack_propagate(False)
        
        display_frame = tk.Frame(self.root, bg='#ecf0f1')
        display_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(control_frame, text="Pandas Data Manipulation", 
                              font=('Arial', 16, 'bold'), bg='#2c3e50', fg='white')
        title_label.pack(pady=20)
        
        # Data control section
        self.setup_data_control(control_frame)
        
        # Data manipulation operations
        self.setup_manipulation_operations(control_frame)
        
        # Display area
        self.setup_display_area(display_frame)
        
    def setup_data_control(self, parent):
        data_frame = tk.LabelFrame(parent, text="Data Control", 
                                  font=('Arial', 12, 'bold'), bg='#2c3e50', fg='white')
        data_frame.pack(pady=10, padx=15, fill=tk.X)
        
        tk.Button(data_frame, text="📁 Load CSV", command=self.load_csv, 
                 bg='#3498db', fg='white', font=('Arial', 10), 
                 relief=tk.FLAT, padx=10, pady=8).pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(data_frame, text="📊 Sample Data", command=self.load_sample_data, 
                 bg='#2ecc71', fg='white', font=('Arial', 10), 
                 relief=tk.FLAT, padx=10, pady=8).pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(data_frame, text="💾 Save Data", command=self.save_data, 
                 bg='#9b59b6', fg='white', font=('Arial', 10), 
                 relief=tk.FLAT, padx=10, pady=8).pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(data_frame, text="↩️ Reset Data", command=self.reset_data, 
                 bg='#e74c3c', fg='white', font=('Arial', 10), 
                 relief=tk.FLAT, padx=10, pady=8).pack(pady=5, padx=10, fill=tk.X)
        
        # Data info
        self.data_info_label = tk.Label(data_frame, text="No data loaded", 
                                       font=('Arial', 9), bg='#2c3e50', fg='#bdc3c7')
        self.data_info_label.pack(pady=10)
        
    def setup_manipulation_operations(self, parent):
        # Create notebook for different operation categories
        ops_notebook = ttk.Notebook(parent)
        ops_notebook.pack(pady=10, padx=15, fill=tk.BOTH, expand=True)
        
        # Basic Operations Tab
        basic_tab = ttk.Frame(ops_notebook)
        ops_notebook.add(basic_tab, text="Basic Operations")
        
        # Data Cleaning Tab
        cleaning_tab = ttk.Frame(ops_notebook)
        ops_notebook.add(cleaning_tab, text="Data Cleaning")
        
        # Transformation Tab
        transform_tab = ttk.Frame(ops_notebook)
        ops_notebook.add(transform_tab, text="Transformations")
        
        # Advanced Tab
        advanced_tab = ttk.Frame(ops_notebook)
        ops_notebook.add(advanced_tab, text="Advanced")
        
        # Setup each tab
        self.setup_basic_operations(basic_tab)
        self.setup_cleaning_operations(cleaning_tab)
        self.setup_transformation_operations(transform_tab)
        self.setup_advanced_operations(advanced_tab)
        
    def setup_basic_operations(self, parent):
        # Filtering
        filter_frame = tk.LabelFrame(parent, text="Filtering & Selection", 
                                    font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        filter_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(filter_frame, text="Filter Rows", command=self.filter_rows, 
                 bg='#1abc9c', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(filter_frame, text="Select Columns", command=self.select_columns, 
                 bg='#1abc9c', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(filter_frame, text="Query Data", command=self.query_data, 
                 bg='#1abc9c', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        # Sorting
        sort_frame = tk.LabelFrame(parent, text="Sorting", 
                                  font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        sort_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(sort_frame, text="Sort by Column", command=self.sort_data, 
                 bg='#3498db', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        # Aggregation
        agg_frame = tk.LabelFrame(parent, text="Aggregation", 
                                 font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        agg_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(agg_frame, text="GroupBy Operations", command=self.groupby_operation, 
                 bg='#9b59b6', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(agg_frame, text="Pivot Table", command=self.pivot_table, 
                 bg='#9b59b6', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
    def setup_cleaning_operations(self, parent):
        # Missing Data
        missing_frame = tk.LabelFrame(parent, text="Missing Data", 
                                     font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        missing_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(missing_frame, text="Find Missing Values", command=self.find_missing, 
                 bg='#e74c3c', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(missing_frame, text="Drop Missing Values", command=self.drop_missing, 
                 bg='#e74c3c', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(missing_frame, text="Fill Missing Values", command=self.fill_missing, 
                 bg='#e74c3c', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        # Data Types
        dtype_frame = tk.LabelFrame(parent, text="Data Types", 
                                   font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        dtype_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(dtype_frame, text="Check Data Types", command=self.check_dtypes, 
                 bg='#f39c12', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(dtype_frame, text="Convert Data Types", command=self.convert_dtypes, 
                 bg='#f39c12', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        # Duplicates
        dup_frame = tk.LabelFrame(parent, text="Duplicates", 
                                 font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        dup_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(dup_frame, text="Find Duplicates", command=self.find_duplicates, 
                 bg='#d35400', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(dup_frame, text="Drop Duplicates", command=self.drop_duplicates, 
                 bg='#d35400', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
    def setup_transformation_operations(self, parent):
        # New Columns
        newcol_frame = tk.LabelFrame(parent, text="New Columns", 
                                    font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        newcol_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(newcol_frame, text="Add Calculated Column", command=self.add_calculated_column, 
                 bg='#27ae60', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(newcol_frame, text="Apply Function to Column", command=self.apply_function, 
                 bg='#27ae60', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        # Reshaping
        reshape_frame = tk.LabelFrame(parent, text="Reshaping", 
                                     font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        reshape_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(reshape_frame, text="Melt Data", command=self.melt_data, 
                 bg='#8e44ad', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        tk.Button(reshape_frame, text="Pivot Data", command=self.pivot_data, 
                 bg='#8e44ad', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
    def setup_advanced_operations(self, parent):
        # Merging
        merge_frame = tk.LabelFrame(parent, text="Merging & Joining", 
                                   font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        merge_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(merge_frame, text="Merge DataFrames", command=self.merge_dataframes, 
                 bg='#e67e22', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
        # DateTime
        date_frame = tk.LabelFrame(parent, text="DateTime Operations", 
                                  font=('Arial', 10, 'bold'), bg='#34495e', fg='white')
        date_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Button(date_frame, text="Extract Date Parts", command=self.extract_date_parts, 
                 bg='#16a085', fg='white', font=('Arial', 9), 
                 relief=tk.FLAT, pady=3).pack(pady=2, padx=5, fill=tk.X)
        
    def setup_display_area(self, parent):
        # Create notebook for different display views
        display_notebook = ttk.Notebook(parent)
        display_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Data View Tab
        data_tab = ttk.Frame(display_notebook)
        display_notebook.add(data_tab, text="Data View")
        
        # Statistics Tab
        stats_tab = ttk.Frame(display_notebook)
        display_notebook.add(stats_tab, text="Statistics")
        
        # Visualization Tab
        viz_tab = ttk.Frame(display_notebook)
        display_notebook.add(viz_tab, text="Visualization")
        
        # Setup each tab
        self.setup_data_view(data_tab)
        self.setup_stats_view(stats_tab)
        self.setup_viz_view(viz_tab)
        
    def setup_data_view(self, parent):
        # Create treeview for data display
        self.tree = ttk.Treeview(parent)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(parent, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(parent, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        v_scrollbar.grid(row=0, column=1, sticky='ns')
        h_scrollbar.grid(row=1, column=0, sticky='ew')
        
        parent.grid_rowconfigure(0, weight=1)
        parent.grid_columnconfigure(0, weight=1)
        
    def setup_stats_view(self, parent):
        self.stats_text = scrolledtext.ScrolledText(parent, width=80, height=20, font=('Courier', 10))
        self.stats_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def setup_viz_view(self, parent):
        self.viz_frame = tk.Frame(parent, bg='white')
        self.viz_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if file_path:
            try:
                self.df = pd.read_csv(file_path)
                self.df_backup = self.df.copy()
                self.update_display()
                messagebox.showinfo("Success", f"Data loaded successfully!\nShape: {self.df.shape}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load CSV file: {str(e)}")
    
    def load_sample_data(self):
        # Create comprehensive sample data
        np.random.seed(42)
        n = 1000
        
        # Generate sample data with various data types and patterns
        dates = pd.date_range('2023-01-01', periods=n, freq='D')
        
        self.df = pd.DataFrame({
            'Date': dates,
            'Product_ID': np.random.choice(['P001', 'P002', 'P003', 'P004', 'P005'], n),
            'Category': np.random.choice(['Electronics', 'Clothing', 'Food', 'Books'], n),
            'Region': np.random.choice(['North', 'South', 'East', 'West'], n),
            'Sales': np.random.normal(1000, 300, n),
            'Quantity': np.random.randint(1, 100, n),
            'Price': np.random.uniform(10, 500, n),
            'Customer_Age': np.random.randint(18, 70, n),
            'Rating': np.random.randint(1, 6, n),
            'Profit': np.random.normal(200, 50, n)
        })
        
        # Add some missing values
        mask = np.random.random(n) < 0.05  # 5% missing values
        self.df.loc[mask, 'Sales'] = np.nan
        self.df.loc[mask, 'Rating'] = np.nan
        
        # Add some duplicates
        self.df = pd.concat([self.df, self.df.sample(50)], ignore_index=True)
        
        self.df_backup = self.df.copy()
        self.update_display()
        messagebox.showinfo("Sample Data", "Sample dataset loaded successfully!")
    
    def save_data(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data to save!")
            return
            
        file_path = filedialog.asksaveasfilename(defaultextension=".csv", 
                                                filetypes=[("CSV files", "*.csv")])
        if file_path:
            try:
                self.df.to_csv(file_path, index=False)
                messagebox.showinfo("Success", f"Data saved to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save data: {str(e)}")
    
    def reset_data(self):
        if self.df_backup is not None:
            self.df = self.df_backup.copy()
            self.update_display()
            messagebox.showinfo("Reset", "Data reset to original state!")
        else:
            messagebox.showwarning("Warning", "No backup data available!")
    
    def update_display(self):
        if self.df is None:
            return
            
        # Update data info
        self.data_info_label.config(text=f"Shape: {self.df.shape}\nColumns: {len(self.df.columns)}")
        
        # Update treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        self.tree['columns'] = list(self.df.columns)
        self.tree['show'] = 'headings'
        
        for col in self.df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
            
        # Add sample of data (first 100 rows)
        for i, row in self.df.head(100).iterrows():
            self.tree.insert('', 'end', values=list(row))
        
        # Update statistics
        self.update_statistics()
    
    def update_statistics(self):
        if self.df is None:
            return
            
        buffer = io.StringIO()
        
        # Basic info
        self.df.info(buf=buffer)
        info_str = buffer.getvalue()
        
        # Descriptive statistics
        desc_str = self.df.describe(include='all').to_string()
        
        # Missing values
        missing_str = self.df.isnull().sum().to_string()
        
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(tk.END, "=== DATAFRAME INFO ===\n")
        self.stats_text.insert(tk.END, info_str)
        self.stats_text.insert(tk.END, "\n\n=== DESCRIPTIVE STATISTICS ===\n")
        self.stats_text.insert(tk.END, desc_str)
        self.stats_text.insert(tk.END, "\n\n=== MISSING VALUES ===\n")
        self.stats_text.insert(tk.END, missing_str)
    
    # Data Manipulation Methods
    def filter_rows(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        # Create filter dialog
        filter_window = tk.Toplevel(self.root)
        filter_window.title("Filter Rows")
        filter_window.geometry("400x300")
        
        tk.Label(filter_window, text="Enter filter condition (e.g., Sales > 1000):").pack(pady=10)
        
        condition_entry = tk.Entry(filter_window, width=50)
        condition_entry.pack(pady=5)
        condition_entry.insert(0, "Sales > 1000")
        
        def apply_filter():
            try:
                condition = condition_entry.get()
                filtered_df = self.df.query(condition)
                self.df = filtered_df
                self.update_display()
                filter_window.destroy()
                messagebox.showinfo("Success", f"Filter applied! New shape: {self.df.shape}")
            except Exception as e:
                messagebox.showerror("Error", f"Invalid filter condition: {str(e)}")
        
        tk.Button(filter_window, text="Apply Filter", command=apply_filter).pack(pady=10)
    
    def select_columns(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        select_window = tk.Toplevel(self.root)
        select_window.title("Select Columns")
        select_window.geometry("300x400")
        
        tk.Label(select_window, text="Select columns to keep:").pack(pady=10)
        
        # Create listbox with multiple selection
        listbox = tk.Listbox(select_window, selectmode=tk.MULTIPLE)
        for col in self.df.columns:
            listbox.insert(tk.END, col)
        listbox.pack(pady=10, fill=tk.BOTH, expand=True)
        
        def apply_selection():
            selected_indices = listbox.curselection()
            if not selected_indices:
                messagebox.showwarning("Warning", "Please select at least one column!")
                return
                
            selected_cols = [self.df.columns[i] for i in selected_indices]
            self.df = self.df[selected_cols]
            self.update_display()
            select_window.destroy()
            messagebox.showinfo("Success", f"Selected {len(selected_cols)} columns!")
        
        tk.Button(select_window, text="Apply Selection", command=apply_selection).pack(pady=10)
    
    def query_data(self):
        self.filter_rows()  # Reuse filter functionality
    
    def sort_data(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        sort_window = tk.Toplevel(self.root)
        sort_window.title("Sort Data")
        sort_window.geometry("300x200")
        
        tk.Label(sort_window, text="Select column to sort by:").pack(pady=10)
        
        col_var = tk.StringVar(value=self.df.columns[0])
        col_combo = ttk.Combobox(sort_window, textvariable=col_var, values=list(self.df.columns))
        col_combo.pack(pady=5)
        
        ascending_var = tk.BooleanVar(value=True)
        tk.Checkbutton(sort_window, text="Ascending", variable=ascending_var).pack(pady=5)
        
        def apply_sort():
            self.df = self.df.sort_values(by=col_var.get(), ascending=ascending_var.get())
            self.update_display()
            sort_window.destroy()
            messagebox.showinfo("Success", "Data sorted successfully!")
        
        tk.Button(sort_window, text="Apply Sort", command=apply_sort).pack(pady=10)
    
    def groupby_operation(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        group_window = tk.Toplevel(self.root)
        group_window.title("GroupBy Operation")
        group_window.geometry("400x300")
        
        tk.Label(group_window, text="Group by column:").pack(pady=5)
        group_col_var = tk.StringVar(value=self.df.columns[0])
        group_combo = ttk.Combobox(group_window, textvariable=group_col_var, 
                                  values=list(self.df.columns))
        group_combo.pack(pady=5)
        
        tk.Label(group_window, text="Aggregate column:").pack(pady=5)
        agg_col_var = tk.StringVar(value=self.df.select_dtypes(include=[np.number]).columns[0])
        agg_combo = ttk.Combobox(group_window, textvariable=agg_col_var,
                                values=list(self.df.select_dtypes(include=[np.number]).columns))
        agg_combo.pack(pady=5)
        
        tk.Label(group_window, text="Aggregation function:").pack(pady=5)
        agg_func_var = tk.StringVar(value='mean')
        agg_func_combo = ttk.Combobox(group_window, textvariable=agg_func_var,
                                     values=['mean', 'sum', 'count', 'min', 'max', 'std'])
        agg_func_combo.pack(pady=5)
        
        def apply_groupby():
            try:
                result = self.df.groupby(group_col_var.get())[agg_col_var.get()].agg(agg_func_var.get())
                
                # Show result in messagebox
                result_str = f"GroupBy Result:\n\n{result.to_string()}"
                messagebox.showinfo("GroupBy Result", result_str)
                group_window.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"GroupBy failed: {str(e)}")
        
        tk.Button(group_window, text="Apply GroupBy", command=apply_groupby).pack(pady=10)
    
    def pivot_table(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        pivot_window = tk.Toplevel(self.root)
        pivot_window.title("Pivot Table")
        pivot_window.geometry("400x400")
        
        # Index selection
        tk.Label(pivot_window, text="Index column:").pack(pady=5)
        index_var = tk.StringVar(value='Category')
        index_combo = ttk.Combobox(pivot_window, textvariable=index_var, 
                                  values=list(self.df.columns))
        index_combo.pack(pady=5)
        
        # Columns selection
        tk.Label(pivot_window, text="Columns:").pack(pady=5)
        columns_var = tk.StringVar(value='Region')
        columns_combo = ttk.Combobox(pivot_window, textvariable=columns_var, 
                                    values=list(self.df.columns))
        columns_combo.pack(pady=5)
        
        # Values selection
        tk.Label(pivot_window, text="Values column:").pack(pady=5)
        values_var = tk.StringVar(value='Sales')
        values_combo = ttk.Combobox(pivot_window, textvariable=values_var,
                                   values=list(self.df.select_dtypes(include=[np.number]).columns))
        values_combo.pack(pady=5)
        
        # Aggregation function
        tk.Label(pivot_window, text="Aggregation function:").pack(pady=5)
        agg_func_var = tk.StringVar(value='sum')
        agg_func_combo = ttk.Combobox(pivot_window, textvariable=agg_func_var,
                                     values=['mean', 'sum', 'count', 'min', 'max'])
        agg_func_combo.pack(pady=5)
        
        def apply_pivot():
            try:
                pivot_result = pd.pivot_table(self.df, 
                                            index=index_var.get(),
                                            columns=columns_var.get(),
                                            values=values_var.get(),
                                            aggfunc=agg_func_var.get())
                
                result_str = f"Pivot Table Result:\n\n{pivot_result.to_string()}"
                messagebox.showinfo("Pivot Table", result_str)
                pivot_window.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Pivot table creation failed: {str(e)}")
        
        tk.Button(pivot_window, text="Create Pivot Table", command=apply_pivot).pack(pady=10)
    
    def find_missing(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        missing = self.df.isnull().sum()
        missing = missing[missing > 0]
        
        if len(missing) == 0:
            messagebox.showinfo("Missing Values", "No missing values found!")
        else:
            missing_str = "Missing values:\n\n"
            for col, count in missing.items():
                percentage = (count / len(self.df)) * 100
                missing_str += f"{col}: {count} ({percentage:.1f}%)\n"
            
            messagebox.showinfo("Missing Values", missing_str)
    
    def drop_missing(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        original_shape = self.df.shape
        self.df = self.df.dropna()
        new_shape = self.df.shape
        
        rows_dropped = original_shape[0] - new_shape[0]
        self.update_display()
        
        messagebox.showinfo("Drop Missing", 
                          f"Dropped {rows_dropped} rows with missing values.\n"
                          f"New shape: {new_shape}")
    
    def fill_missing(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        fill_window = tk.Toplevel(self.root)
        fill_window.title("Fill Missing Values")
        fill_window.geometry("300x200")
        
        tk.Label(fill_window, text="Select fill method:").pack(pady=10)
        
        method_var = tk.StringVar(value='mean')
        ttk.Radiobutton(fill_window, text="Mean", variable=method_var, value='mean').pack()
        ttk.Radiobutton(fill_window, text="Median", variable=method_var, value='median').pack()
        ttk.Radiobutton(fill_window, text="Mode", variable=method_var, value='mode').pack()
        ttk.Radiobutton(fill_window, text="Specific Value", variable=method_var, value='specific').pack()
        
        value_entry = tk.Entry(fill_window)
        value_entry.pack(pady=5)
        value_entry.insert(0, "0")
        
        def apply_fill():
            try:
                if method_var.get() == 'mean':
                    self.df = self.df.fillna(self.df.mean(numeric_only=True))
                elif method_var.get() == 'median':
                    self.df = self.df.fillna(self.df.median(numeric_only=True))
                elif method_var.get() == 'mode':
                    self.df = self.df.fillna(self.df.mode().iloc[0])
                else:
                    value = float(value_entry.get())
                    self.df = self.df.fillna(value)
                
                self.update_display()
                fill_window.destroy()
                messagebox.showinfo("Success", "Missing values filled!")
            except Exception as e:
                messagebox.showerror("Error", f"Fill operation failed: {str(e)}")
        
        tk.Button(fill_window, text="Apply Fill", command=apply_fill).pack(pady=10)
    
    def check_dtypes(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        dtypes_str = "Data Types:\n\n"
        for col in self.df.columns:
            dtypes_str += f"{col}: {self.df[col].dtype}\n"
        
        messagebox.showinfo("Data Types", dtypes_str)
    
    def convert_dtypes(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        convert_window = tk.Toplevel(self.root)
        convert_window.title("Convert Data Types")
        convert_window.geometry("300x200")
        
        tk.Label(convert_window, text="Select column to convert:").pack(pady=5)
        col_var = tk.StringVar(value=self.df.columns[0])
        col_combo = ttk.Combobox(convert_window, textvariable=col_var, values=list(self.df.columns))
        col_combo.pack(pady=5)
        
        tk.Label(convert_window, text="Convert to:").pack(pady=5)
        dtype_var = tk.StringVar(value='numeric')
        dtype_combo = ttk.Combobox(convert_window, textvariable=dtype_var,
                                  values=['numeric', 'string', 'datetime', 'category'])
        dtype_combo.pack(pady=5)
        
        def apply_convert():
            try:
                col = col_var.get()
                if dtype_var.get() == 'numeric':
                    self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
                elif dtype_var.get() == 'string':
                    self.df[col] = self.df[col].astype(str)
                elif dtype_var.get() == 'datetime':
                    self.df[col] = pd.to_datetime(self.df[col], errors='coerce')
                elif dtype_var.get() == 'category':
                    self.df[col] = self.df[col].astype('category')
                
                self.update_display()
                convert_window.destroy()
                messagebox.showinfo("Success", f"Converted {col} to {dtype_var.get()}")
            except Exception as e:
                messagebox.showerror("Error", f"Conversion failed: {str(e)}")
        
        tk.Button(convert_window, text="Convert", command=apply_convert).pack(pady=10)
    
    def find_duplicates(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        duplicates = self.df.duplicated().sum()
        messagebox.showinfo("Duplicates", f"Found {duplicates} duplicate rows")
    
    def drop_duplicates(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        original_shape = self.df.shape
        self.df = self.df.drop_duplicates()
        new_shape = self.df.shape
        
        duplicates_dropped = original_shape[0] - new_shape[0]
        self.update_display()
        
        messagebox.showinfo("Drop Duplicates", 
                          f"Dropped {duplicates_dropped} duplicate rows.\n"
                          f"New shape: {new_shape}")
    
    def add_calculated_column(self):
        if self.df is None:
            messagebox.showwarning("Warning", "No data loaded!")
            return
            
        calc_window = tk.Toplevel(self.root)
        calc_window.title