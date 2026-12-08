"""Interfaz Tkinter para consultar el clima actual por ciudad."""

import os
import queue
import threading
import tkinter as tk
from tkinter import ttk

from weather_api import WeatherError, obtener_clima


class AppClima:
    def __init__(self, root):
        self.root = root
        self.root.title("Consulta del clima")
        self.root.resizable(False, False)
        # Diferir la destrucción evita un fallo de Tk al cerrar desde macOS.
        self.root.protocol("WM_DELETE_WINDOW", lambda: self.root.after_idle(self.root.destroy))
        self.resultados = queue.Queue()
        self.en_curso = False

        marco = ttk.Frame(root, padding=24)
        marco.grid(sticky="nsew")
        ttk.Label(marco, text="Ciudad o ciudad, país", font=("Arial", 14)).grid(row=0, column=0, sticky="w")
        self.ciudad = ttk.Entry(marco, width=30)
        self.ciudad.grid(row=1, column=0, pady=(8, 12), sticky="ew")
        self.ciudad.bind("<Return>", self.consultar)
        self.boton = ttk.Button(marco, text="Consultar", command=self.consultar)
        self.boton.grid(row=2, column=0, sticky="ew")

        self.ubicacion = tk.StringVar(value="")
        self.temperatura = tk.StringVar(value="")
        self.descripcion = tk.StringVar(value="")
        self.estado = tk.StringVar(value="Introduce una ciudad para comenzar.")
        ttk.Label(marco, textvariable=self.ubicacion, font=("Arial", 16, "bold")).grid(row=3, column=0, pady=(18, 4))
        ttk.Label(marco, textvariable=self.temperatura, font=("Arial", 24)).grid(row=4, column=0)
        ttk.Label(marco, textvariable=self.descripcion, font=("Arial", 12)).grid(row=5, column=0, pady=(4, 8))
        ttk.Label(marco, textvariable=self.estado, wraplength=310).grid(row=6, column=0, pady=(8, 0))
        self.ciudad.focus_set()
        self.root.after(100, self.revisar_resultados)

    def consultar(self, _event=None):
        if self.en_curso:
            return
        ciudad = self.ciudad.get().strip()
        api_key = os.environ.get("OPENWEATHER_API_KEY", "").strip()
        if not ciudad:
            self.estado.set("Introduce una ciudad.")
            return
        if not api_key:
            self.estado.set("Configura OPENWEATHER_API_KEY antes de iniciar la app.")
            return
        self.en_curso = True
        self.boton.configure(state="disabled")
        self.ubicacion.set("")
        self.temperatura.set("")
        self.descripcion.set("")
        self.estado.set("Consultando el clima...")
        threading.Thread(target=self._consultar, args=(ciudad, api_key), daemon=True).start()

    def _consultar(self, ciudad, api_key):
        try:
            self.resultados.put((True, obtener_clima(ciudad, api_key)))
        except WeatherError as error:
            self.resultados.put((False, str(error)))
        except Exception:
            # No exponer detalles de solicitudes que podrían contener la clave.
            self.resultados.put((False, "No se pudo completar la consulta."))

    def revisar_resultados(self):
        try:
            ok, resultado = self.resultados.get_nowait()
        except queue.Empty:
            pass
        else:
            self.en_curso = False
            self.boton.configure(state="normal")
            if ok:
                self.ubicacion.set(resultado.ubicacion)
                self.temperatura.set(f"{resultado.temperatura:g} °C")
                self.descripcion.set(resultado.descripcion.capitalize())
                self.estado.set("Clima actual proporcionado por OpenWeatherMap.")
            else:
                self.estado.set(resultado)
        self.root.after(100, self.revisar_resultados)


def main():
    root = tk.Tk()
    AppClima(root)
    root.mainloop()


if __name__ == "__main__":
    main()
