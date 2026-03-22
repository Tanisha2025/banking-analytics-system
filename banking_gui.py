import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import mysql.connector
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import pandas as pd
from PIL import Image, ImageTk


class BankingAnalyticsDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Banking Analytics System - Professional Dashboard")
        self.root.geometry("1400x800")
        self.root.state('zoomed')  # Maximize window
        
        # Color scheme - Professional banking theme
        self.colors = {
            'primary': '#1a237e',      # Deep blue
            'secondary': '#0d47a1',    # Blue
            'accent': '#00897b',       # Teal
            'success': '#2e7d32',      # Green
            'warning': '#f57c00',      # Orange
            'danger': '#c62828',       # Red
            'light': '#eceff1',        # Light gray
            'white': '#ffffff',
            'text': '#212121'
        }
        
        self.root.configure(bg=self.colors['light'])
        
        # Database connection
        self.db = None
        self.cursor = None
        
        # Create main interface
        self.create_header()
        self.create_sidebar()
        self.create_main_content()
        self.show_dashboard()  # Show dashboard by default
        
    def connect_db(self):
        """Connect to MySQL database"""
        try:
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="banking_system"
            )
            self.cursor = self.db.cursor()
            return True
        except mysql.connector.Error as err:
            messagebox.showerror("Connection Error", f"Database Error: {err}\n\nPlease check:\n1. MySQL is running\n2. Database 'banking_system' exists\n3. Credentials are correct")
            return False
    
    def create_header(self):
        """Create professional header"""
        header = tk.Frame(self.root, bg=self.colors['primary'], height=80)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)
        
        # Logo/Title section
        title_frame = tk.Frame(header, bg=self.colors['primary'])
        title_frame.pack(side=tk.LEFT, padx=30, pady=15)
        
        tk.Label(
            title_frame,
            text="🏦 BANKING ANALYTICS",
            font=("Segoe UI", 24, "bold"),
            bg=self.colors['primary'],
            fg=self.colors['white']
        ).pack(anchor='w')
        
        tk.Label(
            title_frame,
            text="Data-Driven Banking Solutions",
            font=("Segoe UI", 10),
            bg=self.colors['primary'],
            fg=self.colors['light']
        ).pack(anchor='w')
        
        # Info section
        info_frame = tk.Frame(header, bg=self.colors['primary'])
        info_frame.pack(side=tk.RIGHT, padx=30)
        
        tk.Label(
            info_frame,
            text=f"📅 {datetime.now().strftime('%B %d, %Y')}",
            font=("Segoe UI", 11),
            bg=self.colors['primary'],
            fg=self.colors['white']
        ).pack(anchor='e', pady=2)
        
        tk.Label(
            info_frame,
            text="🕐 Live System",
            font=("Segoe UI", 10),
            bg=self.colors['primary'],
            fg=self.colors['light']
        ).pack(anchor='e', pady=2)
    
    def create_sidebar(self):
        """Create professional sidebar with navigation"""
        self.sidebar = tk.Frame(self.root, bg=self.colors['primary'], width=250)
        self.sidebar.pack(fill=tk.Y, side=tk.LEFT)
        self.sidebar.pack_propagate(False)
        
        # Navigation header
        tk.Label(
            self.sidebar,
            text="NAVIGATION",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['primary'],
            fg=self.colors['white'],
            pady=20
        ).pack()
        
        # Menu items with icons
        menu_items = [
            ("📊 Dashboard", self.show_dashboard, self.colors['accent']),
            ("➕ Create Account", self.create_account, self.colors['success']),
            ("💰 Deposit Money", self.deposit_money, self.colors['success']),
            ("💸 Withdraw Money", self.withdraw_money, self.colors['warning']),
            ("💳 Check Balance", self.check_balance, self.colors['secondary']),
            ("📜 Transaction History", self.transaction_history, self.colors['secondary']),
            ("👤 Customer Details", self.customer_details, self.colors['secondary']),
            ("🏢 Branch Information", self.branch_info, self.colors['secondary']),
            ("📈 Analytics Reports", self.analytics_reports, self.colors['accent']),
            ("📋 All Accounts", self.view_all_accounts, self.colors['secondary']),
        ]
        
        self.menu_buttons = []
        for text, command, color in menu_items:
            btn = tk.Button(
                self.sidebar,
                text=text,
                font=("Segoe UI", 11),
                bg=self.colors['primary'],
                fg=self.colors['white'],
                activebackground=color,
                activeforeground=self.colors['white'],
                cursor="hand2",
                command=command,
                anchor='w',
                padx=20,
                pady=12,
                bd=0,
                highlightthickness=0
            )
            btn.pack(fill=tk.X, pady=2, padx=10)
            self.menu_buttons.append(btn)
            
            # Hover effects
            btn.bind('<Enter>', lambda e, b=btn, c=color: b.config(bg=c))
            btn.bind('<Leave>', lambda e, b=btn: b.config(bg=self.colors['primary']))
        
        # Exit button at bottom
        exit_btn = tk.Button(
            self.sidebar,
            text="🚪 Exit System",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors['danger'],
            fg=self.colors['white'],
            activebackground='#b71c1c',
            activeforeground=self.colors['white'],
            cursor="hand2",
            command=self.root.quit,
            pady=15,
            bd=0
        )
        exit_btn.pack(side=tk.BOTTOM, fill=tk.X, pady=20, padx=10)
    
    def create_main_content(self):
        """Create main content area"""
        self.main_content = tk.Frame(self.root, bg=self.colors['light'])
        self.main_content.pack(fill=tk.BOTH, expand=True, side=tk.RIGHT)
    
    def clear_content(self):
        """Clear main content area"""
        for widget in self.main_content.winfo_children():
            widget.destroy()
    
    def create_stat_card(self, parent, title, value, icon, color):
        """Create a statistics card"""
        card = tk.Frame(parent, bg=self.colors['white'], relief=tk.RAISED, bd=1)
        card.pack(side=tk.LEFT, padx=15, pady=15, fill=tk.BOTH, expand=True)
        
        # Icon and color bar
        top_bar = tk.Frame(card, bg=color, height=5)
        top_bar.pack(fill=tk.X)
        
        content = tk.Frame(card, bg=self.colors['white'])
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        tk.Label(
            content,
            text=icon,
            font=("Segoe UI", 30),
            bg=self.colors['white'],
            fg=color
        ).pack(anchor='w')
        
        tk.Label(
            content,
            text=title,
            font=("Segoe UI", 11),
            bg=self.colors['white'],
            fg='#757575'
        ).pack(anchor='w', pady=(10, 0))
        
        tk.Label(
            content,
            text=value,
            font=("Segoe UI", 24, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w', pady=(5, 0))
    
    def show_dashboard(self):
        """Show analytics dashboard"""
        self.clear_content()
        
        # Page title
        title_frame = tk.Frame(self.main_content, bg=self.colors['light'])
        title_frame.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            title_frame,
            text="Analytics Dashboard",
            font=("Segoe UI", 22, "bold"),
            bg=self.colors['light'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        tk.Label(
            title_frame,
            text="Real-time banking metrics and insights",
            font=("Segoe UI", 11),
            bg=self.colors['light'],
            fg='#757575'
        ).pack(anchor='w')
        
        if not self.connect_db():
            return
        
        try:
            # Statistics cards
            stats_frame = tk.Frame(self.main_content, bg=self.colors['light'])
            stats_frame.pack(fill=tk.X, padx=15)
            
            # Get statistics
            self.cursor.execute("SELECT COUNT(*) FROM Customers")
            total_customers = self.cursor.fetchone()[0]
            
            self.cursor.execute("SELECT COUNT(*) FROM Accounts WHERE Status='Active'")
            total_accounts = self.cursor.fetchone()[0]
            
            self.cursor.execute("SELECT SUM(Balance) FROM Accounts")
            total_balance = self.cursor.fetchone()[0] or 0
            
            self.cursor.execute("SELECT COUNT(*) FROM Transactions WHERE DATE(TransactionDate) = CURDATE()")
            today_transactions = self.cursor.fetchone()[0]
            
            # Create stat cards
            self.create_stat_card(stats_frame, "Total Customers", str(total_customers), "👥", self.colors['accent'])
            self.create_stat_card(stats_frame, "Active Accounts", str(total_accounts), "💳", self.colors['success'])
            self.create_stat_card(stats_frame, "Total Balance", f"₹{total_balance:,.2f}", "💰", self.colors['secondary'])
            self.create_stat_card(stats_frame, "Today's Transactions", str(today_transactions), "📊", self.colors['warning'])
            
            # Charts section
            charts_frame = tk.Frame(self.main_content, bg=self.colors['light'])
            charts_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
            
            # Left chart - Branch-wise balance
            left_chart_frame = tk.Frame(charts_frame, bg=self.colors['white'], relief=tk.RAISED, bd=1)
            left_chart_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 7))
            
            tk.Label(
                left_chart_frame,
                text="Branch-wise Total Balance",
                font=("Segoe UI", 14, "bold"),
                bg=self.colors['white'],
                fg=self.colors['text']
            ).pack(pady=15)
            
            # Get branch data
            self.cursor.execute("""
                SELECT b.BranchName, SUM(a.Balance) as Total
                FROM Branches b
                LEFT JOIN Accounts a ON b.BranchID = a.BranchID
                GROUP BY b.BranchName
                ORDER BY Total DESC
            """)
            branch_data = self.cursor.fetchall()
            
            # Create bar chart
            fig1 = Figure(figsize=(6, 4), facecolor='white')
            ax1 = fig1.add_subplot(111)
            
            branches = [row[0] for row in branch_data]
            balances = [float(row[1]) if row[1] else 0 for row in branch_data]
            
            bars = ax1.bar(branches, balances, color=self.colors['secondary'], alpha=0.8)
            ax1.set_ylabel('Balance (₹)', fontsize=10, fontweight='bold')
            ax1.set_xlabel('Branch', fontsize=10, fontweight='bold')
            ax1.tick_params(axis='x', rotation=45)
            
            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height,
                        f'₹{height:,.0f}',
                        ha='center', va='bottom', fontsize=9)
            
            fig1.tight_layout()
            
            canvas1 = FigureCanvasTkAgg(fig1, left_chart_frame)
            canvas1.draw()
            canvas1.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Right chart - Transaction trends
            right_chart_frame = tk.Frame(charts_frame, bg=self.colors['white'], relief=tk.RAISED, bd=1)
            right_chart_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(7, 0))
            
            tk.Label(
                right_chart_frame,
                text="Deposit vs Withdrawal Analysis",
                font=("Segoe UI", 14, "bold"),
                bg=self.colors['white'],
                fg=self.colors['text']
            ).pack(pady=15)
            
            # Get transaction data
            self.cursor.execute("""
                SELECT TransactionType, SUM(Amount) as Total, COUNT(*) as Count
                FROM Transactions
                GROUP BY TransactionType
            """)
            trans_data = self.cursor.fetchall()
            
            # Create pie chart
            fig2 = Figure(figsize=(6, 4), facecolor='white')
            ax2 = fig2.add_subplot(111)
            
            types = [row[0] for row in trans_data]
            amounts = [float(row[1]) for row in trans_data]
            
            colors_pie = [self.colors['success'], self.colors['warning']]
            explode = (0.05, 0.05)
            
            wedges, texts, autotexts = ax2.pie(amounts, labels=types, autopct='%1.1f%%',
                                                colors=colors_pie, explode=explode,
                                                startangle=90, textprops={'fontsize': 10})
            
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
            
            ax2.axis('equal')
            
            fig2.tight_layout()
            
            canvas2 = FigureCanvasTkAgg(fig2, right_chart_frame)
            canvas2.draw()
            canvas2.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to load dashboard: {err}")
        finally:
            if self.db:
                self.db.close()
    
    def create_form_field(self, parent, label_text, row, field_type="entry", values=None):
        """Create a form field with label"""
        tk.Label(
            parent,
            text=label_text,
            font=("Segoe UI", 11),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).grid(row=row, column=0, pady=12, sticky="e", padx=15)
        
        if field_type == "entry":
            field = tk.Entry(parent, font=("Segoe UI", 11), width=25, relief=tk.SOLID, bd=1)
        elif field_type == "combobox":
            field = ttk.Combobox(parent, font=("Segoe UI", 11), width=23, values=values, state='readonly')
            if values:
                field.current(0)
        
        field.grid(row=row, column=1, pady=12, padx=15)
        return field
    
    def create_action_button(self, parent, text, command, color):
        """Create styled action button"""
        btn = tk.Button(
            parent,
            text=text,
            font=("Segoe UI", 12, "bold"),
            bg=color,
            fg=self.colors['white'],
            activebackground=color,
            activeforeground=self.colors['white'],
            cursor="hand2",
            command=command,
            padx=40,
            pady=12,
            bd=0,
            relief=tk.FLAT
        )
        return btn
    
    def create_account(self):
        """Create new account interface"""
        self.clear_content()
        
        # Page header
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Create New Account",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        tk.Label(
            header,
            text="Enter customer and account details below",
            font=("Segoe UI", 10),
            bg=self.colors['white'],
            fg='#757575'
        ).pack(anchor='w', pady=(5, 0))
        
        # Form card
        form_card = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
        form_card.pack(padx=30, pady=20, fill=tk.BOTH, expand=True)
        
        form_frame = tk.Frame(form_card, bg=self.colors['white'])
        form_frame.pack(pady=30)
        
        # Form fields
        customer_id = self.create_form_field(form_frame, "Customer ID:", 0)
        branch_id = self.create_form_field(form_frame, "Branch ID:", 1)
        account_type = self.create_form_field(form_frame, "Account Type:", 2, "combobox", ["Savings", "Current"])
        balance = self.create_form_field(form_frame, "Initial Balance:", 3)
        
        def submit():
            if not all([customer_id.get(), branch_id.get(), balance.get()]):
                messagebox.showwarning("Warning", "Please fill all fields!")
                return
            
            if not self.connect_db():
                return
            
            try:
                query = "INSERT INTO Accounts (CustomerID, BranchID, AccountType, Balance) VALUES (%s, %s, %s, %s)"
                values = (customer_id.get(), branch_id.get(), account_type.get(), balance.get())
                self.cursor.execute(query, values)
                self.db.commit()
                
                messagebox.showinfo("Success", f"✅ Account created successfully!\n\nAccount ID: {self.cursor.lastrowid}\nAccount Type: {account_type.get()}\nInitial Balance: ₹{balance.get()}")
                self.create_account()
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Failed to create account:\n{err}")
            finally:
                if self.db:
                    self.db.close()
        
        # Button frame
        btn_frame = tk.Frame(form_card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        self.create_action_button(btn_frame, "✓ Create Account", submit, self.colors['success']).pack()
    
    def deposit_money(self):
        """Deposit money interface"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Deposit Money",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        tk.Label(
            header,
            text="Add funds to an account",
            font=("Segoe UI", 10),
            bg=self.colors['white'],
            fg='#757575'
        ).pack(anchor='w', pady=(5, 0))
        
        form_card = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
        form_card.pack(padx=30, pady=20, fill=tk.BOTH, expand=True)
        
        form_frame = tk.Frame(form_card, bg=self.colors['white'])
        form_frame.pack(pady=30)
        
        account_id = self.create_form_field(form_frame, "Account ID:", 0)
        amount = self.create_form_field(form_frame, "Amount (₹):", 1)
        
        def submit():
            if not all([account_id.get(), amount.get()]):
                messagebox.showwarning("Warning", "Please fill all fields!")
                return
            
            if not self.connect_db():
                return
            
            try:
                self.cursor.callproc('deposit_money', [account_id.get(), amount.get()])
                self.db.commit()
                
                messagebox.showinfo("Success", f"✅ Deposit Successful!\n\nAmount: ₹{amount.get()}\nAccount ID: {account_id.get()}")
                self.deposit_money()
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Failed to deposit:\n{err}")
            finally:
                if self.db:
                    self.db.close()
        
        btn_frame = tk.Frame(form_card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        self.create_action_button(btn_frame, "💰 Deposit", submit, self.colors['success']).pack()
    
    def withdraw_money(self):
        """Withdraw money interface"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Withdraw Money",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        tk.Label(
            header,
            text="Withdraw funds from an account",
            font=("Segoe UI", 10),
            bg=self.colors['white'],
            fg='#757575'
        ).pack(anchor='w', pady=(5, 0))
        
        form_card = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
        form_card.pack(padx=30, pady=20, fill=tk.BOTH, expand=True)
        
        form_frame = tk.Frame(form_card, bg=self.colors['white'])
        form_frame.pack(pady=30)
        
        account_id = self.create_form_field(form_frame, "Account ID:", 0)
        amount = self.create_form_field(form_frame, "Amount (₹):", 1)
        
        def submit():
            if not all([account_id.get(), amount.get()]):
                messagebox.showwarning("Warning", "Please fill all fields!")
                return
            
            if not self.connect_db():
                return
            
            try:
                self.cursor.callproc('withdraw_money', [account_id.get(), amount.get()])
                self.db.commit()
                
                messagebox.showinfo("Success", f"✅ Withdrawal Successful!\n\nAmount: ₹{amount.get()}\nAccount ID: {account_id.get()}")
                self.withdraw_money()
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Transaction Failed:\n{err}")
            finally:
                if self.db:
                    self.db.close()
        
        btn_frame = tk.Frame(form_card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        self.create_action_button(btn_frame, "💸 Withdraw", submit, self.colors['warning']).pack()
    
    def check_balance(self):
        """Check account balance"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Check Account Balance",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        form_card = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
        form_card.pack(padx=30, pady=20, fill=tk.BOTH, expand=True)
        
        input_frame = tk.Frame(form_card, bg=self.colors['white'])
        input_frame.pack(pady=20)
        
        account_id = self.create_form_field(input_frame, "Account ID:", 0)
        
        # Result display
        result_frame = tk.Frame(form_card, bg=self.colors['light'], relief=tk.SOLID, bd=1)
        result_frame.pack(padx=40, pady=20, fill=tk.BOTH, expand=True)
        
        result_label = tk.Label(
            result_frame,
            text="Enter Account ID and click Check Balance",
            font=("Segoe UI", 12),
            bg=self.colors['light'],
            fg='#757575',
            justify='left'
        )
        result_label.pack(padx=20, pady=40)
        
        def submit():
            if not account_id.get():
                messagebox.showwarning("Warning", "Please enter Account ID!")
                return
            
            if not self.connect_db():
                return
            
            try:
                query = """
                SELECT a.AccountID, c.Name, a.AccountType, a.Balance, a.Status, b.BranchName
                FROM Accounts a
                JOIN Customers c ON a.CustomerID = c.CustomerID
                JOIN Branches b ON a.BranchID = b.BranchID
                WHERE a.AccountID = %s
                """
                self.cursor.execute(query, (account_id.get(),))
                result = self.cursor.fetchone()
                
                if result:
                    result_text = f"""
    🔢 Account ID: {result[0]}
    👤 Account Holder: {result[1]}
    💳 Account Type: {result[2]}
    💰 Current Balance: ₹{result[3]:,.2f}
    📊 Status: {result[4]}
    🏢 Branch: {result[5]}
                    """
                    result_label.config(text=result_text, fg=self.colors['text'], font=("Segoe UI", 13))
                else:
                    result_label.config(text="❌ Account not found!", fg=self.colors['danger'], font=("Segoe UI", 13))
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Failed to fetch balance:\n{err}")
            finally:
                if self.db:
                    self.db.close()
        
        btn_frame = tk.Frame(form_card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        self.create_action_button(btn_frame, "🔍 Check Balance", submit, self.colors['secondary']).pack()
    
    def transaction_history(self):
        """View transaction history with enhanced display"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Transaction History",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        form_card = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
        form_card.pack(padx=30, pady=20, fill=tk.BOTH, expand=True)
        
        input_frame = tk.Frame(form_card, bg=self.colors['white'])
        input_frame.pack(pady=20)
        
        account_id = self.create_form_field(input_frame, "Account ID:", 0)
        
        # Create Treeview for better display
        tree_frame = tk.Frame(form_card, bg=self.colors['white'])
        tree_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # Scrollbars
        scroll_y = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        columns = ('ID', 'Date', 'Type', 'Amount')
        tree = ttk.Treeview(tree_frame, columns=columns, show='headings', yscrollcommand=scroll_y.set, height=15)
        scroll_y.config(command=tree.yview)
        
        # Define headings
        tree.heading('ID', text='Transaction ID')
        tree.heading('Date', text='Date & Time')
        tree.heading('Type', text='Type')
        tree.heading('Amount', text='Amount (₹)')
        
        # Define column widths
        tree.column('ID', width=100, anchor='center')
        tree.column('Date', width=200, anchor='center')
        tree.column('Type', width=150, anchor='center')
        tree.column('Amount', width=150, anchor='e')
        
        tree.pack(fill=tk.BOTH, expand=True)
        
        def submit():
            if not account_id.get():
                messagebox.showwarning("Warning", "Please enter Account ID!")
                return
            
            # Clear existing data
            for item in tree.get_children():
                tree.delete(item)
            
            if not self.connect_db():
                return
            
            try:
                query = """
                SELECT TransactionID, TransactionDate, TransactionType, Amount
                FROM Transactions
                WHERE AccountID = %s
                ORDER BY TransactionDate DESC
                """
                self.cursor.execute(query, (account_id.get(),))
                results = self.cursor.fetchall()
                
                if results:
                    for row in results:
                        # Color code based on transaction type
                        tree.insert('', tk.END, values=(row[0], row[1], row[2], f"₹{row[3]:,.2f}"))
                else:
                    messagebox.showinfo("Info", "No transactions found for this account!")
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Failed to fetch transactions:\n{err}")
            finally:
                if self.db:
                    self.db.close()
        
        btn_frame = tk.Frame(form_card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        self.create_action_button(btn_frame, "📜 View History", submit, self.colors['secondary']).pack()
    
    def customer_details(self):
        """View complete customer details"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Customer Details",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        form_card = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
        form_card.pack(padx=30, pady=20, fill=tk.BOTH, expand=True)
        
        input_frame = tk.Frame(form_card, bg=self.colors['white'])
        input_frame.pack(pady=20)
        
        customer_id = self.create_form_field(input_frame, "Customer ID:", 0)
        
        result_text = scrolledtext.ScrolledText(form_card, width=80, height=20, font=("Consolas", 11), wrap=tk.WORD)
        result_text.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        def submit():
            if not customer_id.get():
                messagebox.showwarning("Warning", "Please enter Customer ID!")
                return
            
            if not self.connect_db():
                return
            
            try:
                query = """
                SELECT c.Name, c.Email, c.Phone_no, c.Address, c.CreatedAt,
                       a.AccountID, b.BranchName, a.AccountType, a.Balance, a.Status
                FROM Customers c
                LEFT JOIN Accounts a ON c.CustomerID = a.CustomerID
                LEFT JOIN Branches b ON a.BranchID = b.BranchID
                WHERE c.CustomerID = %s
                """
                self.cursor.execute(query, (customer_id.get(),))
                results = self.cursor.fetchall()
                
                result_text.delete(1.0, tk.END)
                
                if results:
                    result_text.insert(tk.END, "="*80 + "\n")
                    result_text.insert(tk.END, "                       CUSTOMER INFORMATION\n")
                    result_text.insert(tk.END, "="*80 + "\n\n")
                    
                    result_text.insert(tk.END, f"👤 Name:           {results[0][0]}\n")
                    result_text.insert(tk.END, f"📧 Email:          {results[0][1]}\n")
                    result_text.insert(tk.END, f"📱 Phone:          {results[0][2]}\n")
                    result_text.insert(tk.END, f"🏠 Address:        {results[0][3]}\n")
                    result_text.insert(tk.END, f"📅 Member Since:   {results[0][4]}\n\n")
                    result_text.insert(tk.END, "="*80 + "\n")
                    result_text.insert(tk.END, "                         ACCOUNT DETAILS\n")
                    result_text.insert(tk.END, "="*80 + "\n\n")
                    
                    for idx, row in enumerate(results, 1):
                        if row[5]:  # If account exists
                            result_text.insert(tk.END, f"Account #{idx}:\n")
                            result_text.insert(tk.END, f"  🔢 Account ID:     {row[5]}\n")
                            result_text.insert(tk.END, f"  🏢 Branch:         {row[6]}\n")
                            result_text.insert(tk.END, f"  💳 Type:           {row[7]}\n")
                            result_text.insert(tk.END, f"  💰 Balance:        ₹{row[8]:,.2f}\n")
                            result_text.insert(tk.END, f"  📊 Status:         {row[9]}\n\n")
                        else:
                            result_text.insert(tk.END, "  No accounts found for this customer.\n")
                else:
                    result_text.insert(tk.END, "❌ Customer not found in the system!")
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Failed to fetch customer details:\n{err}")
            finally:
                if self.db:
                    self.db.close()
        
        btn_frame = tk.Frame(form_card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        self.create_action_button(btn_frame, "🔍 View Details", submit, self.colors['secondary']).pack()
    
    def branch_info(self):
        """Display branch information with statistics"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Branch Information & Statistics",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        if not self.connect_db():
            return
        
        try:
            query = """
            SELECT b.BranchID, b.BranchName, b.BranchAddress,
                   COUNT(DISTINCT a.CustomerID) AS Total_Customers,
                   COUNT(a.AccountID) AS Total_Accounts,
                   COALESCE(SUM(a.Balance), 0) AS Total_Balance
            FROM Branches b
            LEFT JOIN Accounts a ON b.BranchID = a.BranchID
            GROUP BY b.BranchID, b.BranchName, b.BranchAddress
            ORDER BY Total_Balance DESC
            """
            self.cursor.execute(query)
            results = self.cursor.fetchall()
            
            for row in results:
                # Create card for each branch
                branch_card = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
                branch_card.pack(padx=30, pady=10, fill=tk.X)
                
                # Color bar
                color_bar = tk.Frame(branch_card, bg=self.colors['secondary'], height=5)
                color_bar.pack(fill=tk.X)
                
                content = tk.Frame(branch_card, bg=self.colors['white'])
                content.pack(fill=tk.X, padx=20, pady=15)
                
                # Branch name
                tk.Label(
                    content,
                    text=f"🏢 {row[1]} Branch",
                    font=("Segoe UI", 16, "bold"),
                    bg=self.colors['white'],
                    fg=self.colors['text']
                ).pack(anchor='w')
                
                # Branch details
                details_frame = tk.Frame(content, bg=self.colors['white'])
                details_frame.pack(fill=tk.X, pady=10)
                
                info_text = f"📍 Location: {row[2]}  |  👥 Customers: {row[3]}  |  💳 Accounts: {row[4]}  |  💰 Total Balance: ₹{row[5]:,.2f}"
                
                tk.Label(
                    details_frame,
                    text=info_text,
                    font=("Segoe UI", 11),
                    bg=self.colors['white'],
                    fg='#757575'
                ).pack(anchor='w')
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to fetch branch info:\n{err}")
        finally:
            if self.db:
                self.db.close()
    
    def analytics_reports(self):
        """Generate comprehensive analytics reports"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="Advanced Analytics & Reports",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        tk.Label(
            header,
            text="Comprehensive banking insights and trends",
            font=("Segoe UI", 10),
            bg=self.colors['white'],
            fg='#757575'
        ).pack(anchor='w', pady=(5, 0))
        
        if not self.connect_db():
            return
        
        try:
            # Report 1: High-Value Transactions
            report1_frame = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
            report1_frame.pack(padx=30, pady=10, fill=tk.X)
            
            tk.Label(
                report1_frame,
                text="📊 High-Value Transactions (> ₹10,000)",
                font=("Segoe UI", 14, "bold"),
                bg=self.colors['white'],
                fg=self.colors['text']
            ).pack(anchor='w', padx=20, pady=10)
            
            query1 = """
            SELECT c.Name, t.TransactionType, t.Amount, t.TransactionDate
            FROM Customers c
            JOIN Accounts a ON c.CustomerID = a.CustomerID
            JOIN Transactions t ON a.AccountID = t.AccountID
            WHERE t.Amount > 10000
            ORDER BY t.Amount DESC
            LIMIT 10
            """
            self.cursor.execute(query1)
            results1 = self.cursor.fetchall()
            
            tree1_frame = tk.Frame(report1_frame, bg=self.colors['white'])
            tree1_frame.pack(padx=20, pady=(0, 20), fill=tk.X)
            
            tree1 = ttk.Treeview(tree1_frame, columns=('Name', 'Type', 'Amount', 'Date'), show='headings', height=6)
            tree1.heading('Name', text='Customer')
            tree1.heading('Type', text='Type')
            tree1.heading('Amount', text='Amount')
            tree1.heading('Date', text='Date')
            
            tree1.column('Name', width=200)
            tree1.column('Type', width=120, anchor='center')
            tree1.column('Amount', width=150, anchor='e')
            tree1.column('Date', width=180, anchor='center')
            
            for row in results1:
                tree1.insert('', tk.END, values=(row[0], row[1], f"₹{row[2]:,.2f}", row[3]))
            
            tree1.pack(fill=tk.X)
            
            # Report 2: Account Type Analysis
            report2_frame = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
            report2_frame.pack(padx=30, pady=10, fill=tk.X)
            
            tk.Label(
                report2_frame,
                text="💳 Account Type Analysis",
                font=("Segoe UI", 14, "bold"),
                bg=self.colors['white'],
                fg=self.colors['text']
            ).pack(anchor='w', padx=20, pady=10)
            
            query2 = """
            SELECT AccountType, 
                   COUNT(*) AS Total_Accounts,
                   ROUND(AVG(Balance), 2) AS Avg_Balance,
                   SUM(Balance) AS Total_Balance
            FROM Accounts
            GROUP BY AccountType
            """
            self.cursor.execute(query2)
            results2 = self.cursor.fetchall()
            
            analysis_frame = tk.Frame(report2_frame, bg=self.colors['white'])
            analysis_frame.pack(padx=20, pady=(0, 20))
            
            for row in results2:
                card = tk.Frame(analysis_frame, bg=self.colors['light'], relief=tk.SOLID, bd=1)
                card.pack(side=tk.LEFT, padx=10, pady=10, ipadx=20, ipady=15)
                
                tk.Label(
                    card,
                    text=f"{row[0]} Account",
                    font=("Segoe UI", 12, "bold"),
                    bg=self.colors['light'],
                    fg=self.colors['text']
                ).pack()
                
                tk.Label(
                    card,
                    text=f"Total: {row[1]} accounts",
                    font=("Segoe UI", 10),
                    bg=self.colors['light'],
                    fg='#757575'
                ).pack(pady=(5, 0))
                
                tk.Label(
                    card,
                    text=f"Avg Balance: ₹{row[2]:,.2f}",
                    font=("Segoe UI", 10),
                    bg=self.colors['light'],
                    fg='#757575'
                ).pack()
                
                tk.Label(
                    card,
                    text=f"Total Balance: ₹{row[3]:,.2f}",
                    font=("Segoe UI", 11, "bold"),
                    bg=self.colors['light'],
                    fg=self.colors['secondary']
                ).pack(pady=(5, 0))
            
            # Report 3: Transaction Summary
            report3_frame = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
            report3_frame.pack(padx=30, pady=10, fill=tk.X)
            
            tk.Label(
                report3_frame,
                text="💹 Transaction Summary",
                font=("Segoe UI", 14, "bold"),
                bg=self.colors['white'],
                fg=self.colors['text']
            ).pack(anchor='w', padx=20, pady=10)
            
            query3 = """
            SELECT TransactionType, 
                   COUNT(*) AS Transaction_Count,
                   SUM(Amount) AS Total_Amount,
                   AVG(Amount) AS Avg_Amount
            FROM Transactions
            GROUP BY TransactionType
            """
            self.cursor.execute(query3)
            results3 = self.cursor.fetchall()
            
            summary_frame = tk.Frame(report3_frame, bg=self.colors['white'])
            summary_frame.pack(padx=20, pady=(0, 20))
            
            for row in results3:
                color = self.colors['success'] if row[0] == 'Deposit' else self.colors['warning']
                
                card = tk.Frame(summary_frame, bg=color, relief=tk.RAISED, bd=2)
                card.pack(side=tk.LEFT, padx=10, pady=10, ipadx=30, ipady=20)
                
                tk.Label(
                    card,
                    text=f"{row[0]}s",
                    font=("Segoe UI", 14, "bold"),
                    bg=color,
                    fg=self.colors['white']
                ).pack()
                
                tk.Label(
                    card,
                    text=f"{row[1]} transactions",
                    font=("Segoe UI", 10),
                    bg=color,
                    fg=self.colors['white']
                ).pack(pady=(5, 0))
                
                tk.Label(
                    card,
                    text=f"₹{row[2]:,.2f}",
                    font=("Segoe UI", 16, "bold"),
                    bg=color,
                    fg=self.colors['white']
                ).pack(pady=(5, 0))
                
                tk.Label(
                    card,
                    text=f"Avg: ₹{row[3]:,.2f}",
                    font=("Segoe UI", 9),
                    bg=color,
                    fg=self.colors['white']
                ).pack()
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to generate reports:\n{err}")
        finally:
            if self.db:
                self.db.close()
    
    def view_all_accounts(self):
        """View all accounts in a professional table"""
        self.clear_content()
        
        header = tk.Frame(self.main_content, bg=self.colors['white'])
        header.pack(fill=tk.X, padx=30, pady=20)
        
        tk.Label(
            header,
            text="All Accounts Overview",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['white'],
            fg=self.colors['text']
        ).pack(anchor='w')
        
        if not self.connect_db():
            return
        
        try:
            # Get summary stats
            self.cursor.execute("SELECT COUNT(*) FROM Accounts WHERE Status='Active'")
            active_count = self.cursor.fetchone()[0]
            
            self.cursor.execute("SELECT SUM(Balance) FROM Accounts")
            total_balance = self.cursor.fetchone()[0] or 0
            
            stats_frame = tk.Frame(self.main_content, bg=self.colors['white'])
            stats_frame.pack(fill=tk.X, padx=30, pady=(0, 10))
            
            tk.Label(
                stats_frame,
                text=f"Active Accounts: {active_count}  |  Total System Balance: ₹{total_balance:,.2f}",
                font=("Segoe UI", 11),
                bg=self.colors['white'],
                fg='#757575'
            ).pack(anchor='w')
            
            # Table frame
            table_frame = tk.Frame(self.main_content, bg=self.colors['white'], relief=tk.RAISED, bd=1)
            table_frame.pack(padx=30, pady=10, fill=tk.BOTH, expand=True)
            
            # Scrollbars
            scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
            scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
            
            scroll_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
            scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
            
            # Treeview
            columns = ('AccID', 'Customer', 'Branch', 'Type', 'Balance', 'Status')
            tree = ttk.Treeview(table_frame, columns=columns, show='headings',
                               yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
            
            scroll_y.config(command=tree.yview)
            scroll_x.config(command=tree.xview)
            
            # Define headings
            tree.heading('AccID', text='Account ID')
            tree.heading('Customer', text='Customer Name')
            tree.heading('Branch', text='Branch')
            tree.heading('Type', text='Account Type')
            tree.heading('Balance', text='Balance (₹)')
            tree.heading('Status', text='Status')
            
            # Define columns
            tree.column('AccID', width=100, anchor='center')
            tree.column('Customer', width=200)
            tree.column('Branch', width=150, anchor='center')
            tree.column('Type', width=120, anchor='center')
            tree.column('Balance', width=150, anchor='e')
            tree.column('Status', width=100, anchor='center')
            
            # Fetch and display data
            query = """
            SELECT a.AccountID, c.Name, b.BranchName, a.AccountType, a.Balance, a.Status
            FROM Accounts a
            JOIN Customers c ON a.CustomerID = c.CustomerID
            JOIN Branches b ON a.BranchID = b.BranchID
            ORDER BY a.AccountID
            """
            self.cursor.execute(query)
            results = self.cursor.fetchall()
            
            for row in results:
                tree.insert('', tk.END, values=(row[0], row[1], row[2], row[3], f"₹{row[4]:,.2f}", row[5]))
            
            tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Failed to fetch accounts:\n{err}")
        finally:
            if self.db:
                self.db.close()


if __name__ == "__main__":
    root = tk.Tk()
    app = BankingAnalyticsDashboard(root)
    root.mainloop()