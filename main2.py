import customtkinter as ctk
import json
import random

# ------------------------------
# App Settings
# ------------------------------

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")

# ------------------------------
# Load Quotes
# ------------------------------

try:
    with open("quotes.json", "r") as file:
        quotes = json.load(file)
except:
    quotes = []

# ------------------------------
# Show Random Quote
# ------------------------------

def new_quote():

    if len(quotes) == 0:
        quote_label.configure(text="No Quotes Found")
        author_label.configure(text="")
        return

    item = random.choice(quotes)

    quote_label.configure(
        text=f'"{item["quote"]}"'
    )

    author_label.configure(
        text=f'— {item["author"]}'
    )

# ------------------------------
# Main Window
# ------------------------------

app = ctk.CTk()

app.title("Random Quote Generator")
app.geometry("700x500")
app.resizable(False, False)

# ------------------------------
# Title
# ------------------------------

title = ctk.CTkLabel(
    app,
    text="💬 Quote of the Day",
    font=("Segoe UI",30,"bold")
)

title.pack(pady=(25,10))

subtitle = ctk.CTkLabel(
    app,
    text="Read something inspiring every day",
    font=("Segoe UI",15)
)

subtitle.pack()

# ------------------------------
# Quote Card
# ------------------------------

card = ctk.CTkFrame(
    app,
    width=550,
    height=220,
    corner_radius=20
)

card.pack(pady=35)

card.pack_propagate(False)

quote_label = ctk.CTkLabel(
    card,
    text="",
    wraplength=470,
    justify="center",
    font=("Georgia",22)
)

quote_label.pack(expand=True,pady=(40,10))

author_label = ctk.CTkLabel(
    card,
    text="",
    font=("Segoe UI",18,"bold"),
    text_color="gray40"
)

author_label.pack(pady=(0,30))

# ------------------------------
# Button
# ------------------------------

button = ctk.CTkButton(
    app,
    text="🎲 New Quote",
    width=180,
    height=45,
    font=("Segoe UI",16),
    command=new_quote
)

button.pack(pady=20)

footer = ctk.CTkLabel(
    app,
    text="Developed by Vedika Rajesh Gosavi",
    font=("Segoe UI",12),
    text_color="gray"
)

footer.pack(side="bottom",pady=20)

# ------------------------------
# First Quote
# ------------------------------

new_quote()

app.mainloop()