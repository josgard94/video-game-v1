
import tkinter as tk
from tkinter import ttk

from jugador import crear_mago


def iniciar_aplicacion():
    ventana = tk.Tk()
    ventana.title("La aventura de Aldric")
    ventana.geometry("850x600")
    ventana.resizable(False, False)

    # Colores de la interfaz
    fondo = "#eef2f7"
    panel = "#ffffff"
    texto = "#243247"

    ventana.configure(bg=fondo)

    # Pantalla inicial
    inicio = tk.Frame(ventana, bg=fondo, padx=30, pady=30)
    inicio.pack(fill="both", expand=True)

    tk.Label(
        inicio,
        text="La aventura del mago",
        font=("Arial", 25, "bold"),
        bg=fondo,
        fg=texto
    ).pack(pady=20)

    tk.Label(
        inicio,
        text="Escribe el nombre de tu personaje",
        font=("Arial", 12),
        bg=fondo,
        fg=texto
    ).pack(pady=10)

    entrada_nombre = tk.Entry(
        inicio,
        font=("Arial", 14),
        justify="center"
    )
    entrada_nombre.pack(pady=10)
    entrada_nombre.insert(0, "Aldric")

    def comenzar():
        nombre = entrada_nombre.get().strip() or "Aldric"

        jugador = crear_mago(nombre)

        inicio.destroy()
        mostrar_partida(jugador)

    tk.Button(
        inicio,
        text="Comenzar aventura",
        font=("Arial", 12, "bold"),
        command=comenzar
    ).pack(pady=20)

    # Pantalla principal del juego
    def mostrar_partida(jugador):

        pantalla = tk.Frame(ventana, bg=fondo, padx=20, pady=20)
        pantalla.pack(fill="both", expand=True)

        # Encabezado
        tk.Label(
            pantalla,
            text="LA AVENTURA COMIENZA",
            font=("Arial", 22, "bold"),
            bg=fondo,
            fg=texto
        ).pack(pady=(0, 15))

        # Distribución principal
        contenido = tk.Frame(pantalla, bg=fondo)
        contenido.pack(fill="both", expand=True)

        # Panel del personaje
        personaje = tk.LabelFrame(
            contenido,
            text="Personaje",
            font=("Arial", 12, "bold"),
            bg=panel,
            fg=texto,
            padx=15,
            pady=15
        )
        personaje.pack(side="left", fill="y", padx=(0, 10))

        tk.Label(
            personaje,
            text=jugador.nombre,
            font=("Arial", 17, "bold"),
            bg=panel,
            fg=texto
        ).pack(pady=5)

        tk.Label(
            personaje,
            text=jugador.clase,
            font=("Arial", 11),
            bg=panel,
            fg=texto
        ).pack(pady=5)

        tk.Label(
            personaje,
            text="Puntos de vida",
            font=("Arial", 10, "bold"),
            bg=panel,
            fg=texto
        ).pack(pady=(20, 5))

        barra_vida = ttk.Progressbar(
            personaje,
            length=180,
            maximum=jugador.vida_maxima,
            value=jugador.vida
        )
        barra_vida.pack(pady=5)

        etiqueta_vida = tk.Label(
            personaje,
            text=f"{jugador.vida}/{jugador.vida_maxima}",
            font=("Arial", 11, "bold"),
            bg=panel,
            fg=texto
        )
        etiqueta_vida.pack()

        # Panel del inventario
        inventario = tk.LabelFrame(
            contenido,
            text="Mochila",
            font=("Arial", 12, "bold"),
            bg=panel,
            fg=texto,
            padx=15,
            pady=15
        )
        inventario.pack(side="left", fill="both", expand=True)

        for item in jugador.inventario.items():
            tk.Label(
                inventario,
                text=f"• {item.nombre}",
                font=("Arial", 11, "bold"),
                bg=panel,
                fg=texto,
                anchor="w"
            ).pack(fill="x", pady=5)

        # Panel de narración
        narracion = tk.LabelFrame(
            pantalla,
            text="Historia",
            font=("Arial", 12, "bold"),
            bg=panel,
            fg=texto,
            padx=15,
            pady=15
        )
        narracion.pack(fill="x", pady=(15, 0))

        tk.Label(
            narracion,
            text=(
                f"{jugador.nombre}, tu aventura está por comenzar.\n\n"
                "Frente a ti se extiende un sendero cubierto de niebla. "
                "A lo lejos, algo parece brillar entre los árboles."
            ),
            font=("Arial", 11),
            bg=panel,
            fg=texto,
            justify="left",
            wraplength=700
        ).pack(anchor="w")

    ventana.mainloop()
