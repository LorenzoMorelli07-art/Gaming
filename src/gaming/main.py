import tkinter as tk
import random
import string

class CacciatoreDiLettere:
    def __init__(self, root):
        self.root = root
        self.root.title("Cacciatore di Lettere 🎯")
        self.root.geometry("400x350")
        self.root.configure(bg="#2E3440") # Colore di sfondo scuro e moderno

        self.vite_iniziali = 3
        self.vite = self.vite_iniziali
        self.punteggio = 0
        self.tempo_rimanente = 3
        self.timer_running = False
        self.lettera_corrente = ""

        # --- Componenti Grafici ---
        self.label_vite = tk.Label(root, text=f"Vite: {self.vite} ❤️", font=("Helvetica", 14), fg="#EBCB8B", bg="#2E3440")
        self.label_vite.pack(pady=10)

        self.label_punteggio = tk.Label(root, text=f"Punteggio: {self.punteggio} ✨", font=("Helvetica", 14), fg="#A3BE8C", bg="#2E3440")
        self.label_punteggio.pack()

        self.label_lettera = tk.Label(root, text="Premi INIZIA!", font=("Comic Sans MS", 60, "bold"), fg="#81A1C1", bg="#2E3440", pady=20)
        self.label_lettera.pack()

        self.label_timer = tk.Label(root, text=f"Tempo: {self.tempo_rimanente}s", font=("Helvetica", 16, "bold"), fg="#BF616A", bg="#2E3440")
        self.label_timer.pack(pady=10)

        self.pulsante_inizio = tk.Button(root, text="INIZIA GIOCO", font=("Arial", 12, "bold"), bg="#5E81AC", fg="white", padx=10, pady=5, command=self.inizia_gioco)
        self.pulsante_inizio.pack(pady=20)

        # Gestore di eventi per le tastiere
        self.root.bind("<Key>", self.controlla_tasto)

    def inizia_gioco(self):
        """Prepara e fa partire la partita."""
        self.vite = self.vite_iniziali
        self.punteggio = 0
        self.tempo_rimanente = 3
        self.timer_running = True
        self.aggiorna_interfaccia()
        self.scegli_nuova_lettera()
        self.pulsante_inizio.config(state="disabled") # Disabilita il pulsante durante il gioco
        self.avvia_timer()

    def scegli_nuova_lettera(self):
        """Sceglie una lettera casuale dell'alfabeto."""
        self.lettera_corrente = random.choice(string.ascii_uppercase)
        self.label_lettera.config(text=self.lettera_corrente)

    def controlla_tasto(self, event):
        """Viene chiamata ogni volta che l'utente preme un tasto."""
        if not self.timer_running: return # Ignora se il gioco non è attivo

        tasto_premuto = event.char.upper() # Converte in maiuscolo
        if tasto_premuto == self.lettera_corrente:
            self.punteggio += 1
            self.scegli_nuova_lettera()
            self.tempo_rimanente = 3 # Resetta il tempo
            self.aggiorna_interfaccia()
        elif tasto_premuto in string.ascii_uppercase:
            # Tasto sbagliato ma è una lettera, perdi una vita
            self.vite -= 1
            self.aggiorna_interfaccia()
            self.controllo_game_over()

    def avvia_timer(self):
        """Gestisce il conto alla rovescia."""
        if not self.timer_running: return
        
        self.tempo_rimanente -= 1
        self.label_timer.config(text=f"Tempo: {self.tempo_rimanente}s")

        if self.tempo_rimanente <= 0:
            self.vite -= 1
            self.tempo_rimanente = 3
            self.aggiorna_interfaccia()
            self.controllo_game_over()
            if self.timer_running: self.scegli_nuova_lettera() # Lettera nuova se ancora in vita

        if self.timer_running:
            self.root.after(1000, self.avvia_timer) # Richiama questa funzione dopo 1 secondo

    def aggiorna_interfaccia(self):
        """Aggiorna i valori mostrati a schermo."""
        self.label_vite.config(text=f"Vite: {self.vite} ❤️")
        self.label_punteggio.config(text=f"Punteggio: {self.punteggio} ✨")

    def controllo_game_over(self):
        """Controlla se il gioco è finito."""
        if self.vite <= 0:
            self.timer_running = False
            self.label_lettera.config(text="GAME OVER!", fg="#BF616A")
            self.label_timer.config(text="")
            self.pulsante_inizio.config(state="normal", text="RIGIOCA") # Riabilita il pulsante

if __name__ == "__main__":
    app = tk.Tk()
    gioco = CacciatoreDiLettere(app)
    app.mainloop()