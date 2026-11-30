import customtkinter as ctk
from tkinter import messagebox, ttk
import tkinter.font as tkfont
from src.database import Database
from src.logic import Logistics, ROUTES

BG = '#EEF3F1'
WHITE = '#FFFFFF'
INK = '#172D26'
MUTED = '#60736B'
GREEN = '#087F5B'
HOVER = '#066247'
NAV = '#102F28'
BORDER = '#DCE6E1'


class GreenTechApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('GreenTech Logistics | Desktop Edition')
        self.geometry('1200x780')
        self.minsize(920, 620)
        self.configure(fg_color=BG)
        self.db = Database()
        self.logic = Logistics(self.db)
        self.protocol('WM_DELETE_WINDOW', self.close)
        self.login()

    def close(self):
        self.db.close()
        self.destroy()

    def clear(self):
        for child in self.winfo_children():
            child.destroy()

    def label(self, parent, text, size=13, color=INK, bold=False, **kw):
        return ctk.CTkLabel(parent, text=text, font=('Segoe UI', size, 'bold' if bold else 'normal'), text_color=color, **kw)

    def button(self, parent, text, command, secondary=False, **kw):
        return ctk.CTkButton(parent, text=text, command=command, height=38, corner_radius=8,
                             font=('Segoe UI', 13, 'bold'), fg_color='#E5EFEA' if secondary else GREEN,
                             hover_color='#D0E3D9' if secondary else HOVER,
                             text_color=INK if secondary else WHITE, **kw)

    def entry(self, parent, placeholder, **kw):
        return ctk.CTkEntry(parent, placeholder_text=placeholder, height=40, corner_radius=8,
                            fg_color=WHITE, border_color=BORDER, text_color=INK,
                            font=('Segoe UI', 13), **kw)

    def panel(self, parent, **kw):
        return ctk.CTkFrame(parent, fg_color=WHITE, corner_radius=12, border_width=1, border_color=BORDER, **kw)

    def login(self):
        self.clear()
        brand = ctk.CTkFrame(self, fg_color=NAV, corner_radius=0)
        brand.pack(side='left', fill='both', expand=True)
        copy = ctk.CTkFrame(brand, fg_color='transparent')
        copy.place(relx=.5, rely=.5, anchor='center')
        self.label(copy, 'GREEN / TECH', 30, '#A9E9CA', True).pack(anchor='w', pady=(0,24))
        self.label(copy, 'Smarter shipment\noperations.', 36, WHITE, True, justify='left').pack(anchor='w')
        self.label(copy, 'Priority handling. Efficient dispatch.\nOne connected workspace.', 15, '#B8D4C8', justify='left').pack(anchor='w', pady=20)
        right = ctk.CTkFrame(self, fg_color=BG, corner_radius=0, width=460)
        right.pack(side='right', fill='y'); right.pack_propagate(False)
        panel = self.panel(right)
        panel.place(relx=.5, rely=.5, anchor='center')
        self.label(panel, 'Welcome back', 27, bold=True).pack(anchor='w', padx=32, pady=(32,4))
        self.label(panel, 'Sign in to your logistics workspace.', 13, MUTED).pack(anchor='w', padx=32, pady=(0,20))
        self.label(panel, 'Username', bold=True).pack(anchor='w', padx=32)
        user = self.entry(panel, 'Enter username', width=300); user.pack(padx=32, pady=(3,12))
        self.label(panel, 'Password', bold=True).pack(anchor='w', padx=32)
        pwd = self.entry(panel, 'Enter password', width=300, show='*'); pwd.pack(padx=32, pady=(3,12))
        def sign_in():
            if user.get() == 'admin' and pwd.get() == '123':
                self.shell()
            else:
                messagebox.showerror('Login', 'Invalid demonstration credentials.')
        self.button(panel, 'Sign in', sign_in, width=300).pack(pady=(8,16))
        self.label(panel, 'Demo access: admin / 123', 12, MUTED).pack(pady=(0,28))
        pwd.bind('<Return>', lambda e: sign_in()); user.focus_set()

    def shell(self):
        self.clear()
        sidebar = ctk.CTkFrame(self, width=205, fg_color=NAV, corner_radius=0)
        sidebar.pack(side='left', fill='y'); sidebar.pack_propagate(False)
        self.label(sidebar, 'GREENTECH', 22, WHITE, True).pack(anchor='w', padx=20, pady=(28,0))
        self.label(sidebar, 'LOGISTICS WORKSPACE', 10, '#A9C9BB', True).pack(anchor='w', padx=20, pady=(0,32))
        self.label(sidebar, 'OPERATIONS', 10, '#A9C9BB', True).pack(anchor='w', padx=20, pady=(0,8))
        self.nav_buttons = {}
        for label in ['Dashboard','Urgent orders','Standard orders','Dispatch','History']:
            btn = ctk.CTkButton(sidebar, text=label, anchor='w', height=42, corner_radius=8,
                                font=('Segoe UI', 14), text_color=WHITE, fg_color='transparent',
                                hover_color='#245346', command=lambda p=label: self.show(p))
            btn.pack(fill='x', padx=12, pady=3); self.nav_buttons[label] = btn
        self.button(sidebar, 'Sign out', self.login, secondary=True).pack(side='bottom', fill='x', padx=16, pady=20)
        self.label(sidebar, 'LOCAL DESKTOP EDITION', 10, '#A9C9BB').pack(side='bottom', pady=4)
        self.content = ctk.CTkFrame(self, fg_color='transparent')
        self.content.pack(side='left', fill='both', expand=True, padx=22, pady=18)
        self.show('Dashboard')

    def show(self, page):
        self.page = page
        for name, btn in self.nav_buttons.items():
            btn.configure(fg_color=GREEN if name == page else 'transparent')
        for child in self.content.winfo_children(): child.destroy()
        descriptions = {'Dashboard':'Monitor shipment activity and search for orders.',
                        'Urgent orders':'Priority shipments · Stack / LIFO',
                        'Standard orders':'Regular shipments · Queue / FIFO',
                        'Dispatch':'Select the best simulated route and dispatch ready shipments.',
                        'History':'Review dispatched and cancelled shipments.'}
        self.label(self.content, 'WORKSPACE  /  '+page.upper(), 10, GREEN, True).pack(anchor='w')
        self.label(self.content, page, 29, bold=True).pack(anchor='w', pady=(2,0))
        self.label(self.content, descriptions[page], 13, MUTED).pack(anchor='w', pady=(0,14))
        rows = self.db.rows()
        if page == 'Dashboard':
            cards = ctk.CTkFrame(self.content, fg_color='transparent'); cards.pack(fill='x', pady=(0,12))
            for i, (title,value) in enumerate([('Urgent pending',len(self.logic.pending('U'))),('Standard pending',len(self.logic.pending('S'))),('Ready',sum(r['status']=='Ready' for r in rows)),('Dispatched',sum(r['status']=='Dispatched' for r in rows))]):
                cards.grid_columnconfigure(i, weight=1, uniform='stats')
                card = self.panel(cards); card.grid(row=0,column=i,sticky='nsew',padx=(0 if i==0 else 5,0 if i==3 else 5))
                self.label(card,title,12,MUTED).pack(anchor='w',padx=12,pady=(10,0))
                self.label(card,str(value),28,GREEN,True).pack(anchor='w',padx=12,pady=(0,10))
            form = self.panel(self.content); form.pack(fill='x',pady=(0,6))
            search = self.entry(form,'Exact order ID (e.g. U1)'); search.pack(side='left',fill='x',expand=True,padx=12,pady=10)
            def find():
                order=self.logic.search(search.get())
                messagebox.showinfo('Search',f"{order['order_id']} — {order['name']} | {order['status']}" if order else 'Order not found.')
            self.button(form,'Search order',find,width=125).pack(side='right',padx=(0,12)); search.bind('<Return>',lambda e:find())
        elif page in ('Urgent orders','Standard orders'):
            kind = 'U' if page == 'Urgent orders' else 'S'
            form = self.panel(self.content); form.pack(fill='x',pady=(0,8))
            form.grid_columnconfigure(1,weight=1)
            self.label(form,'Order number',12,MUTED,True).grid(row=0,column=0,sticky='w',padx=12,pady=(8,0))
            self.label(form,'Shipment name',12,MUTED,True).grid(row=0,column=1,sticky='w',padx=6,pady=(8,0))
            number=self.entry(form,'e.g. 101',width=120); number.grid(row=1,column=0,sticky='ew',padx=12,pady=(3,12))
            name=self.entry(form,'Enter shipment name'); name.grid(row=1,column=1,sticky='ew',padx=6,pady=(3,12))
            self.button(form,'Add order',lambda:self.action(lambda:self.logic.add(kind,number.get(),name.get())),width=105).grid(row=1,column=2,padx=12,pady=(3,12))
            buttons=ctk.CTkFrame(self.content,fg_color='transparent'); buttons.pack(fill='x',pady=(0,5))
            def peek():
                order=self.logic.peek(kind); return f"Next: {order['order_id']} — {order['name']}"
            def process():
                order, stages=self.logic.process(kind); return order['order_id']+'\n'+'\n'.join(stages)
            def remove():
                if messagebox.askyesno('Confirm','Cancel the next order?'):
                    return 'Cancelled '+self.logic.remove(kind)['order_id']
            for title,fn,secondary in [('View next',peek,True),('Cancel next',remove,True),('Fast track' if kind=='U' else 'Process next',process,False)]:
                self.button(buttons,title,lambda f=fn:self.action(f),secondary=secondary,width=125).pack(side='left',padx=(0,8))
            rows=self.logic.pending(kind)
            if kind=='U': rows=list(reversed(rows))
        elif page == 'Dispatch':
            routes = ctk.CTkFrame(self.content,fg_color='transparent'); routes.pack(fill='x',pady=(0,10))
            for i,r in enumerate(ROUTES):
                routes.grid_columnconfigure(i,weight=1,uniform='routes')
                card=self.panel(routes); card.grid(row=0,column=i,sticky='ew',padx=(0,8))
                self.label(card,'Route '+r[0],15,GREEN,True).pack(anchor='w',padx=12,pady=(8,0))
                self.label(card,f'{r[1]} km  /  {r[2]} min',13,MUTED).pack(anchor='w',padx=12,pady=(0,10))
            def dispatch():
                order,route=self.logic.dispatch(); return f"{order['order_id']} dispatched via Route {route[0]} ({route[1]} km, {route[2]} min)."
            self.button(self.content,'Optimise route & dispatch next',lambda:self.action(dispatch)).pack(anchor='w',pady=(0,8))
            rows=[r for r in rows if r['status']=='Ready']; rows.sort(key=lambda r:(r['kind']!='U',r['ready_at']))
        elif page == 'History':
            rows=[r for r in rows if r['status'] in ('Dispatched','Cancelled')]
        self.table(rows)

    def action(self, fn):
        try:
            result=fn()
            if result: messagebox.showinfo('GreenTech',str(result))
            self.show(self.page)
        except ValueError as exc:
            messagebox.showwarning('GreenTech',str(exc))

    def table(self, rows):
        wrapper=self.panel(self.content); wrapper.pack(fill='both',expand=True,pady=(8,0))
        head=ctk.CTkFrame(wrapper,fg_color='transparent'); head.pack(fill='x',padx=14,pady=(8,4))
        self.label(head,'Shipment records',16,bold=True).pack(side='left')
        self.label(head,f'{len(rows)} records',12,MUTED).pack(side='right')
        area=ctk.CTkFrame(wrapper,fg_color=WHITE,corner_radius=0); area.pack(fill='both',expand=True,padx=12,pady=(0,4))
        area.grid_rowconfigure(0,weight=1); area.grid_columnconfigure(0,weight=1)
        cols=('id','name','kind','status','route')
        style=ttk.Style(self); style.theme_use('clam')
        style.configure('Green.Treeview',background=WHITE,fieldbackground=WHITE,foreground=INK,rowheight=36,font=('Segoe UI',10),borderwidth=0)
        style.configure('Green.Treeview.Heading',background='#E3EFE9',foreground=INK,font=('Segoe UI',10,'bold'),padding=(7,9),relief='flat')
        style.map('Green.Treeview',background=[('selected','#C5E7D7')],foreground=[('selected',INK)])
        table=ttk.Treeview(area,columns=cols,show='headings',style='Green.Treeview',selectmode='browse')
        font=tkfont.Font(root=self,family='Segoe UI',size=10)
        headings=['Order ID','Shipment name','Priority','Status','Route']
        values=[(r['order_id'],r['name'],'Urgent' if r['kind']=='U' else 'Standard',r['status'],r['route'] or '—') for r in rows]
        widths=[]
        for i,(col,title,minimum) in enumerate(zip(cols,headings,[95,190,90,100,65])):
            natural=max([font.measure(str(v[i]))+30 for v in values]+[minimum,font.measure(title)+40])
            width=min(natural,460 if col=='name' else 220)
            widths.append(width)
            table.heading(col,text=title,anchor='w' if col=='name' else 'center')
            table.column(col,width=width,minwidth=width,stretch=(col=='name'),anchor='w' if col=='name' else 'center')
        def fit(value, width):
            value=str(value).replace('\n',' ').replace('\r',' ').replace('\t',' ')
            if font.measure(value)<=width-24: return value
            while value and font.measure(value+'…')>width-24: value=value[:-1]
            return value+'…'
        table.tag_configure('even',background=WHITE); table.tag_configure('odd',background='#F3F7F5')
        for i,v in enumerate(values):
            table.insert('','end',iid=str(i),values=tuple(fit(x,w) for x,w in zip(v,widths)),tags=('odd' if i%2 else 'even',))
        def details(event=None):
            selection=table.selection()
            if not selection: return
            v=values[int(selection[0])]
            messagebox.showinfo('Shipment details','\n\n'.join(f'{h}: {x}' for h,x in zip(headings,v)),parent=self)
        table.bind('<Double-1>',details); table.bind('<Return>',details)
        vertical=ttk.Scrollbar(area,orient='vertical',command=table.yview)
        horizontal=ttk.Scrollbar(area,orient='horizontal',command=table.xview)
        table.configure(yscrollcommand=vertical.set,xscrollcommand=horizontal.set)
        table.grid(row=0,column=0,sticky='nsew'); vertical.grid(row=0,column=1,sticky='ns'); horizontal.grid(row=1,column=0,sticky='ew')
        if not rows:
            self.label(area,'No shipment records yet',13,MUTED).place(relx=.48,rely=.5,anchor='center')
        self.label(wrapper,'Double-click a row to view full details. Scroll horizontally if needed.',11,MUTED).pack(anchor='w',padx=14,pady=(0,6))
