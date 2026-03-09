import tkinter as tk
import random


def cyber_background(root):

    canvas = tk.Canvas(root,bg="white",highlightthickness=0)
    canvas.place(relwidth=1,relheight=1)

    icons = ["💻","🛡","🌐","📡","🔐","🖥"]

    objects=[]

    for i in range(20):

        x=random.randint(0,1000)
        y=random.randint(0,600)

        obj=canvas.create_text(
            x,y,
            text=random.choice(icons),
            font=("Arial",20),
            fill="#94a3b8"
        )

        objects.append(obj)

    def animate():

        for o in objects:

            dx=random.randint(-1,1)
            dy=random.randint(-1,1)

            canvas.move(o,dx,dy)

        root.after(100,animate)

    animate()

    return canvas