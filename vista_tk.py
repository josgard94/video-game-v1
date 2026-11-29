
import tkinter as tk
from tkinter import ttk

from jugador import crear_mago


def iniciar_aplicacion():
    # -----------------------------------------
    # 1. CONFIGURACIÓN DE LA VENTANA
    # -----------------------------------------

    ventana = tk.Tk()
    ventana.title("Las Crónicas de Aldric")
    ventana.geometry("850x600")
    ventana.minsize(750, 550)
    ventana.configure(bg="#101C2C")

    # Paleta de colores
    fondo = "#101C2C"
    panel = "#1B2B40"
    dorado = "#D6B36A"
    blanco = "#F4F0E6"
    secundario = "#B7C4D3"

    # -----------------------------------------
    # 2. ESTILOS DE LA APLICACIÓN
    # -----------------------------------------

    estilo = ttk.Style()
    estilo.theme_use("clam")

    estilo.configure(
        "Vida.Horizontal.TProgressbar",
        troughcolor="#34465C",
        background="#65B889",
        thickness=18
    )

    # -----------------------------------------
    # 3. PANTALLA PRINCIPAL DEL JUEGO
    # -----------------------------------------

    inicio = tk.Frame(ventana, bg=fondo)
    inicio.pack(fill="both", expand=True)

    encabezado = tk.Label(
        inicio,
        text="✦  UNA AVENTURA COMIENZA  ✦",
        font=("Georgia", 11),
        fg=dorado,
        bg=fondo
    )
    encabezado.pack(pady=(55, 18))

    titulo = tk.Label(
        inicio,
        text="LAS CRÓNICAS\nDE ALDRIC",
        font=("Georgia", 34, "bold"),
        fg=blanco,
        bg=fondo,
        justify="center"
    )
    titulo.pack(pady=10)

    separador = tk.Frame(
        inicio,
        bg=dorado,
        height=2,
        width=230
    )
    separador.pack(pady=18)

    subtitulo = tk.Label(
        inicio,
        text="El destino de un reino está por cambiar...",
        font=("Georgia", 12, "italic"),
        fg=secundario,
        bg=fondo
    )
    subtitulo.pack(pady=8)

    # Tarjeta para introducir el nombre
    tarjeta = tk.Frame(
        inicio,
        bg=panel,
        padx=35,
        pady=25,
        highlightbackground="#43536A",
        highlightthickness=1
    )
    tarjeta.pack(pady=30)

    etiqueta_nombre = tk.Label(
        tarjeta,
        text="¿Cómo se llamará el mago?",
        font=("Georgia", 13, "bold"),
        fg=blanco,
        bg=panel
    )
    etiqueta_nombre.pack(pady=(0, 15))

    entrada_nombre = tk.Entry(
        tarjeta,
        font=("Arial", 13),
        justify="center",
        width=25,
        bg="#F4F0E6",
        fg="#18283A",
        relief="flat",
        insertbackground="#18283A"
    )
    entrada_nombre.pack(ipady=8, padx=10)
    entrada_nombre.insert(0, "Aldric")

    # -----------------------------------------
    # 4. FUNCIÓN PARA INICIAR LA AVENTURA
    # -----------------------------------------

    def comenzar():
        nombre = entrada_nombre.get().strip()

        if not nombre:
            nombre = "Aldric"

        jugador = crear_mago(nombre)

        inicio.destroy()

        mostrar_partida(jugador)

    boton_comenzar = tk.Button(
        inicio,
        text="✦  COMENZAR AVENTURA  ✦",
        command=comenzar,
        font=("Georgia", 12, "bold"),
        bg=dorado,
        fg="#18283A",
        activebackground="#E8CA8C",
        activeforeground="#18283A",
        relief="flat",
        cursor="hand2",
        padx=25,
        pady=13
    )
    boton_comenzar.pack(pady=12)

    pie = tk.Label(
        inicio,
        text="La magia despierta en quienes se atreven a explorar.",
        font=("Georgia", 9, "italic"),
        fg=secundario,
        bg=fondo
    )
    pie.pack(side="bottom", pady=25)

    # -----------------------------------------
    # 5. PANTALLA DEL PERSONAJE E INVENTARIO
    # -----------------------------------------

    def mostrar_partida(jugador):

        pantalla = tk.Frame(ventana, bg=fondo)
        pantalla.pack(fill="both", expand=True, padx=30, pady=25)

        titulo_juego = tk.Label(
            pantalla,
            text="LAS CRÓNICAS DE ALDRIC",
            font=("Georgia", 23, "bold"),
            fg=dorado,
            bg=fondo
        )
        titulo_juego.pack(pady=(5, 20))

        # Panel del personaje
        panel_personaje = tk.LabelFrame(
            pantalla,
            text=" PERSONAJE ",
            font=("Georgia", 11, "bold"),
            fg=dorado,
            bg=panel,
            padx=20,
            pady=15
        )
        panel_personaje.pack(fill="x", pady=10)

        nombre_personaje = tk.Label(
            panel_personaje,
            text=f"Nombre: {jugador.nombre}",
            font=("Arial", 13, "bold"),
            fg=blanco,
            bg=panel
        )
        nombre_personaje.pack(anchor="w", pady=5)

        clase_personaje = tk.Label(
            panel_personaje,
            text=f"Clase: {jugador.clase}",
            font=("Arial", 11),
            fg=secundario,
            bg=panel
        )
        clase_personaje.pack(anchor="w", pady=5)

        etiqueta_vida = tk.Label(
            panel_personaje,
            text=f"Vida: {jugador.vida} / {jugador.vida_maxima}",
            font=("Arial", 11, "bold"),
            fg=blanco,
            bg=panel
        )
        etiqueta_vida.pack(anchor="w", pady=(10, 5))

        barra_vida = ttk.Progressbar(
            panel_personaje,
            style="Vida.Horizontal.TProgressbar",
            maximum=jugador.vida_maxima,
            value=jugador.vida
        )
        barra_vida.pack(fill="x", pady=5)

        # Panel del inventario
        panel_inventario = tk.LabelFrame(
            pantalla,
            text=" INVENTARIO ",
            font=("Georgia", 11, "bold"),
            fg=dorado,
            bg=panel,
            padx=20,
            pady=15
        )
        panel_inventario.pack(fill="x", pady=10)

        objetos = jugador.inventario.items()

        if objetos:
            for item in objetos:
                etiqueta_item = tk.Label(
                    panel_inventario,
                    text=f"✦  {item.nombre}",
                    font=("Arial", 11),
                    fg=blanco,
                    bg=panel
                )
                etiqueta_item.pack(anchor="w", pady=3)
        else:
            tk.Label(
                panel_inventario,
                text="El inventario está vacío.",
                font=("Arial", 11),
                fg=secundario,
                bg=panel
            ).pack(anchor="w")

        # Panel de bienvenida
        panel_historia = tk.Frame(
            pantalla,
            bg="#24364D",
            padx=20,
            pady=18
        )
        panel_historia.pack(fill="both", expand=True, pady=10)

        tk.Label(
            panel_historia,
            text="Tu historia está por comenzar",
            font=("Georgia", 15, "bold"),
            fg=dorado,
            bg="#24364D"
        ).pack(pady=8)

        tk.Label(
            panel_historia,
            text=(
                "El reino necesita un héroe.\n"
                "Prepara tu equipo, reúne valor y descubre "
                "los secretos que esperan en el camino."
            ),
            font=("Arial", 11),
            fg=blanco,
            bg="#24364D",
            justify="center",
            wraplength=650
        ).pack(pady=10)

    # -----------------------------------------
    # 6. INICIAR EL BUCLE DE LA VENTANA
    # -----------------------------------------

    ventana.mainloop()


# -----------------------------------------
# PUNTO DE ENTRADA
# -----------------------------------------

if __name__ == "__main__":
    iniciar_aplicacion()
