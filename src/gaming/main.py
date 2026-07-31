import tkinter as tk
import random

# Lista delle scuse (puoi aggiungerne quante ne vuoi!)
SCUSE = [
    "Il mio gatto ha hackerato il router Wi-Fi e ha cambiato la password.",
    "Sono stato rapito dagli alieni, ma mi hanno riportato indietro perché parlavo troppo.",
    "Un piccione mi ha rubato le scarpe e ho dovuto inseguirlo fino in Svizzera.",
    "Il mio tostapane ha preso coscienza di sé e stiamo ancora negoziando un trattato di pace.",
    "Ho accidentalmente evocato un demone e ora mi sta costringendo a giocare a Monopoli.",
    "C'era un'invasione di zombie nel mio quartiere, ma per fortuna pioveva e si sono sciolti.",
    "Ho dovuto aiutare Batman. Non posso dirti di più, è top secret.",
    "Il mio caffè era così forte che ho viaggiato nel tempo e sono appena tornato!!!!"
]

def genera_scusa():
    """Sceglie una scusa casuale e aggiorna l'interfaccia."""
    scusa_scelta = random.choice(SCUSE)
    label_scusa.config(text=scusa_scelta)

# Creazione della finestra principale
root = tk.Tk()
root.title("Generatore di Scuse Assurde 3000 🚨")
root.geometry("600x350")
root.configure(bg="#FF4500") # Un arancione/rosso molto allarmante e divertente

# Titolo dell'app
label_titolo = tk.Label(
    root, 
    text="NON SAI COME GIUSTIFICARTI?", 
    font=("Comic Sans MS", 20, "bold"), 
    bg="#FF4500", 
    fg="white"
)
label_titolo.pack(pady=20)

# Area dove comparirà la scusa
label_scusa = tk.Label(
    root, 
    text="Clicca il pulsante in basso per salvarti la vita...", 
    font=("Helvetica", 14, "italic"), 
    bg="white", 
    fg="#333333",
    wraplength=500, # Va a capo automaticamente
    justify="center",
    relief="ridge",
    bd=5,
    padx=20,
    pady=20
)
label_scusa.pack(pady=20)

# Pulsante gigante e colorato
pulsante_aiuto = tk.Button(
    root, 
    text="SALVAMI LA VITA!", 
    font=("Arial", 16, "bold"), 
    bg="#32CD32", # Verde fluo
    fg="black", 
    activebackground="#228B22",
    cursor="hand2",
    command=genera_scusa
)
pulsante_aiuto.pack(pady=10)

# Avvio dell'applicazione
root.mainloop()