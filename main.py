import tkinter as tk
from tkinter import ttk

POLES=[("Red","#c95b52"),("Blue","#4e83bb"),("Yellow","#e4bc4c"),("Green","#57936b")]
SEQUENCE=["Red","Blue","Yellow","Green"]

class PoleOrder:
    def __init__(self,root):
        self.root=root;root.title("Tent Pole Color Order");root.geometry("790x640");root.minsize(650,540)
        ttk.Label(root,text="Tent Pole Color Order",font=("Segoe UI",18,"bold")).pack(pady=(12,2))
        ttk.Label(root,text="Select pole tokens in the illustrated tent assembly order.").pack()
        self.selected=[];self.buttons={}
        top=ttk.LabelFrame(root,text="Pole tokens",padding=12);top.pack(fill="x",padx=14,pady=10)
        for name,color in POLES:
            b=ttk.Button(top,text=f"  {name} pole  ",command=lambda n=name:self.choose(n))
            b.pack(side="left",padx=8);self.buttons[name]=b
        self.canvas=tk.Canvas(root,bg="#eef3ef",highlightthickness=1,highlightbackground="#cbd5ce")
        self.canvas.pack(fill="both",expand=True,padx=14,pady=8)
        row=ttk.Frame(root,padding=10);row.pack(fill="x")
        self.slots=ttk.Label(row,text="Sequence:  1. ___   2. ___   3. ___   4. ___",font=("Segoe UI",11,"bold"))
        self.slots.pack(side="left")
        ttk.Button(row,text="Check",command=self.check).pack(side="right",padx=4)
        ttk.Button(row,text="Reset",command=self.reset).pack(side="right",padx=4)
        self.status=ttk.Label(root,text="Choose a color token to fill the next slot.",font=("Segoe UI",10,"bold"));self.status.pack(pady=(0,12))
        self.draw()

    def choose(self,name):
        if name in self.selected:return
        if len(self.selected)>=4:return
        self.selected.append(name);self.buttons[name].state(["disabled"]);self.update_slots()

    def update_slots(self):
        vals=[f"{i+1}. {self.selected[i]}" if i<len(self.selected) else f"{i+1}. ___" for i in range(4)]
        self.slots.config(text="Sequence:  "+"   ".join(vals));self.draw()

    def check(self):
        if len(self.selected)<4:self.status.config(text="Fill all four sequence slots first.");return
        if self.selected==SEQUENCE:self.status.config(text="Correct assembly order! The tent poles are ready.")
        else:self.status.config(text="Order mismatch. Reset and follow the illustrated color sequence.")

    def reset(self):
        self.selected=[]
        for b in self.buttons.values():b.state(["!disabled"])
        self.update_slots();self.status.config(text="Sequence reset. Try again.")

    def draw(self):
        c=self.canvas;c.delete("all");w=max(c.winfo_width(),400);h=max(c.winfo_height(),280)
        c.create_polygon(w*.18,h*.82,w*.5,h*.18,w*.82,h*.82,fill="#c9d8bd",outline="#55715c",width=3)
        c.create_line(w*.18,h*.82,w*.5,h*.18,fill="#c95b52",width=5)
        c.create_line(w*.5,h*.18,w*.82,h*.82,fill="#4e83bb",width=5)
        c.create_line(w*.18,h*.82,w*.82,h*.82,fill="#e4bc4c",width=5)
        c.create_line(w*.5,h*.18,w*.5,h*.82,fill="#57936b",width=5)
        c.create_text(w*.5,h*.92,text="Illustrated assembly guide: Red → Blue → Yellow → Green",font=("Segoe UI",10,"bold"),fill="#405b49")

if __name__=="__main__":
    root=tk.Tk();PoleOrder(root);root.mainloop()
