import tkinter as tk

from tkinter import messagebox

import random

root = tk.Tk()

root.title("OOTDay 👚🫧")

root.geometry("600x400")

outfits = {

    "Casual": [

        "White oversized t-shirt + denim shorts + sneakers"

    ],

    "Streetwear": [

        "Graphic tee + baggy pants + sneakers"

    ],

    "Old Money": [

        "Cream knit sweater + tailored trousers"

    ],

    "Korean Style": [

        "Pastel cardigan + mini skirt + flats"

    ],

    "Y2K": [

        "Crop top + low-rise jeans + sneakers"

    ],

    "Soft Girl": [

        "Pink cardigan + pleated skirt + Mary Jane shoes"

    ]

}

saved_outfits = []

title = tk.Label(

    root,

    text="OOTDay 👚🫧",

    font=("Arial", 20, "bold")

)

title.pack(pady=10)

selected_style = tk.StringVar()

selected_style.set("Casual")

dropdown = tk.OptionMenu(

    root,

    selected_style,

    *outfits.keys()

)

dropdown.pack()

result = tk.Label(

    root,

    text="Choose a style",

    wraplength=500,

    font=("Arial", 12)

)

result.pack(pady=20)

def generate():

    style = selected_style.get()

    outfit = random.choice(outfits[style])

    result.config(text=outfit)

def save():

    saved_outfits.append(result.cget("text"))

    messagebox.showinfo(

        "Saved",

        "Outfit saved successfully!"

    )

generate_btn = tk.Button(

    root,

    text="Generate OOTD",

    command=generate

)

generate_btn.pack(pady=5)

save_btn = tk.Button(

    root,

    text="Save Outfit",

    command=save

)

save_btn.pack(pady=5)

root.mainloop()