import tkinter as tk
import sys

# =============================================================================
# 1. MODELO DE DOMINIO (CLASES CORREGIDAS)
# =============================================================================

# --- CLASES DE COMPONENTES INTERNOS (COMPOSICIÓN) ---

class SistemaPropulsion:
    def __init__(self, tipo_combustible: str, cant_combustible: float, empuje_max: float):
        self.tipo_combustible = tipo_combustible
        self.cant_combustible = cant_combustible
        self.empuje_maximo = empuje_max

    def consumir_combustible(self, cantidad: float):
        if self.cant_combustible >= cantidad:
            self.cant_combustible -= cantidad
            print("    [Propulsion]: Consumidos", str(round(cantidad, 2)), "unidades de", self.tipo_combustible, ".")
        else:
            print("    [Propulsion]: ¡Combustible agotado! No se puede consumir.")
            self.cant_combustible = 0

    def queda_combustible(self) -> bool:
        return self.cant_combustible > 0
    
    def __str__(self):
        return ("  - Propulsion: Tipo: " + self.tipo_combustible + 
                ", Combustible: " + str(round(self.cant_combustible, 2)) + 
                ", Empuje Max: " + str(self.empuje_maximo) + " MN")


class SistemaComunicaciones:
    def __init__(self, potencia_max: float, frecuencias_sop: list, operativo: bool):
        self.potencia_max_tx = potencia_max
        self.frecuencias_soportadas = frecuencias_sop
        self.esta_operativo = operativo

    def enviar_mensaje(self, destino: str, mensaje: str):
        if self.esta_operativo:
            print("    [Comms]: Enviando '", mensaje, "' a ", destino, " con ", self.potencia_max_tx, " kW.", sep="")
        else:
            print("    [Comms]: Fallo de comunicación. Sistema averiado.")

    def __str__(self):
        op_str = "Operativo" if self.esta_operativo else "Averiado"
        freq_str = ", ".join(self.frecuencias_soportadas)
        return ("  - Comms: Potencia Max: " + str(self.potencia_max_tx) + " kW, " +
                "Frecuencias: [" + freq_str + "], Estado: " + op_str)

# --- CLASES BASE Y JERARQUÍA (HERENCIA) ---

class ObjetoEspacial:
    def __init__(self, nombre: str, pos_x: float, pos_y: float, vel_x: float, vel_y: float):
        self.nombre = nombre
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.vel_x = vel_x
        self.vel_y = vel_y

    def avanzar_tiempo(self, delta_t: float = 1.0):
        self.pos_x += self.vel_x * delta_t
        self.pos_y += self.vel_y * delta_t
        
    def __str__(self):
        return ("Pos: (" + str(round(self.pos_x, 2)) + ", " + str(round(self.pos_y, 2)) + ") M.km\n" +
                "Vel: (" + str(round(self.vel_x, 2)) + ", " + str(round(self.vel_y, 2)) + ") M.km/paso")

class CuerpoCelesteNatural(ObjetoEspacial):
    # Constructor que acepta argumentos para sí mismo y para ObjetoEspacial (mediante super)
    def __init__(self, nombre: str, pos_x: float, pos_y: float, vel_x: float, vel_y: float,
                 tipo_cuerpo: str, sistema_estelar: str, masa: float):
        super().__init__(nombre, pos_x, pos_y, vel_x, vel_y)
        self.tipo_cuerpo = tipo_cuerpo
        self.sistema_estelar = sistema_estelar
        self.masa = masa
        
    def __str__(self):
        base_str = super().__str__()
        return ("\n--- " + self.nombre + " (" + self.tipo_cuerpo + ") ---\n" +
                "Sistema: " + self.sistema_estelar + " | Masa: " + str(self.masa) + " kg\n" + base_str)

class Planeta(CuerpoCelesteNatural):
    def __init__(self, *args, radio_medio: float, max_satelites: int, tiene_atmosfera: bool, **kwargs):
        # Pasa todos los argumentos de CuerpoCelesteNatural a la superclase
        super().__init__(*args, **kwargs)
        self.radio_medio = radio_medio
        self.max_satelites = max_satelites
        self.tiene_atmosfera = tiene_atmosfera

    def __str__(self):
        base_str = super().__str__()
        atmosfera_str = "Sí" if self.tiene_atmosfera else "No"
        return (base_str + "\n" +
                "  Info Planeta: Radio: " + str(self.radio_medio) + " km, Máx. Satélites: " + str(self.max_satelites) + ", Atmósfera: " + atmosfera_str)

class SateliteNatural(CuerpoCelesteNatural):
    def __init__(self, *args, cuerpo_orbita: str, distancia_media: float, **kwargs):
        super().__init__(*args, **kwargs)
        self.cuerpo_orbita = cuerpo_orbita
        self.distancia_media = distancia_media

    def __str__(self):
        base_str = super().__str__()
        return (base_str + "\n" +
                "  Info Satélite Nat.: Orbita a: " + self.cuerpo_orbita + ", Distancia Media: " + str(self.distancia_media) + " km")

class Cometa(CuerpoCelesteNatural):
    # <<<<<<<< ESTA ES LA CLAVE DE LA CORRECCIÓN >>>>>>>>
    def __init__(self, *args, periodo_orbital: float, muestra_cola: bool, **kwargs):
        # El constructor de Cometa captura sus argumentos propios
        self.periodo_orbital = periodo_orbital
        self.muestra_cola = muestra_cola
        # Y luego pasa el resto de argumentos (naturales) a la superclase
        super().__init__(*args, **kwargs)
    # <<<<<<<< FIN DE LA CORRECCIÓN >>>>>>>>

    def __str__(self):
        base_str = super().__str__()
        cola_str = "Sí" if hasattr(self, 'muestra_cola') and self.muestra_cola else "No"
        return (base_str + "\n" +
                "  Info Cometa: Período: " + str(self.periodo_orbital) + " años, Muestra cola: " + cola_str)

class EstructuraEspacialArtificial(ObjetoEspacial):
    def __init__(self, nombre: str, pos_x: float, pos_y: float, vel_x: float, vel_y: float,
                 id_mision: str, agencia: str, pais_lider: str, estado_operativo: str,
                 centro_control=None):
        super().__init__(nombre, pos_x, pos_y, vel_x, vel_y)
        self.id_mision = id_mision
        self.agencia = agencia
        self.pais_lider = pais_lider
        self.estado_operativo = estado_operativo
        self.centro_control = centro_control
        
    def __str__(self):
        base_str = super().__str__()
        cc_nombre = self.centro_control.nombre if self.centro_control else "N/A"
        return ("\n--- " + self.nombre + " (" + self.id_mision + ") ---\n" +
                "Agencia: " + self.agencia + "/" + self.pais_lider + " | Estado: " + self.estado_operativo + "\n" +
                "Control: " + cc_nombre + "\n" + base_str)

class SateliteArtificial(EstructuraEspacialArtificial):
    def __init__(self, *args, cuerpo_orbita: str, altura_orbita: float, funcion_principal: str, **kwargs):
        super().__init__(*args, **kwargs)
        self.cuerpo_orbita = cuerpo_orbita
        self.altura_orbita = altura_orbita
        self.funcion_principal = funcion_principal
        self.propulsion = SistemaPropulsion("Xenón", 500.0, 0.05) 
        self.comunicaciones = SistemaComunicaciones(10.0, ["X-Band", "Ka-Band"], True)

    def __str__(self):
        base_str = super().__str__()
        return (base_str + "\n" +
                "  Info Satélite Art.: Órbita: " + self.cuerpo_orbita + ", Altura: " + str(self.altura_orbita) + " km, Función: " + self.funcion_principal + "\n" +
                str(self.propulsion) + "\n" + str(self.comunicaciones))

class Cohete(EstructuraEspacialArtificial):
    def __init__(self, *args, empuje_total: float, capacidad_carga_max: float, num_lanzamientos: int, **kwargs):
        super().__init__(*args, **kwargs)
        self.empuje_total = empuje_total
        self.capacidad_carga_max = capacidad_carga_max
        self.num_lanzamientos = num_lanzamientos
        self.propulsion = SistemaPropulsion("Keroseno RP-1", 8000.0, empuje_total)
        self.comunicaciones = SistemaComunicaciones(50.0, ["S-Band", "UHF"], True)

    def lanzar(self):
        if self.propulsion.queda_combustible():
            self.num_lanzamientos += 1
            print("    [Cohete]: ¡Lanzamiento iniciado! (Lanzamiento #", self.num_lanzamientos, ")", sep="")
            self.propulsion.consumir_combustible(1500.0)
            self.estado_operativo = "Ascenso"
        else:
            print("    [Cohete]: Lanzamiento abortado. Combustible insuficiente.")

    def __str__(self):
        base_str = super().__str__()
        return (base_str + "\n" +
                "  Info Cohete: Empuje: " + str(self.empuje_total) + " MN, Carga Máx: " + str(self.capacidad_carga_max) + " kg, Lanzamientos: " + str(self.num_lanzamientos) + "\n" +
                str(self.propulsion) + "\n" + str(self.comunicaciones))

# --- CLASES DE AGRUPACIÓN Y CONTROL (ASOCIACIÓN) ---

class CentroControl:
    def __init__(self, nombre: str, pais: str, num_operadores: int):
        self.nombre = nombre
        self.pais = pais
        self.num_operadores = num_operadores
        self.misiones_activas = []

    def __str__(self):
        return ("Centro de Control: " + self.nombre + " (" + self.pais + ")")

# -----------------------------------------------------------------------------
# 2. SIMULADOR GRÁFICO (TKINTER)
# -----------------------------------------------------------------------------

class SimuladorEspacial:
    def __init__(self, master):
        self.master = master
        master.title("Simulador Espacial UML - Ejercicio 3")

        self.tamano_canvas = 800
        self.escala_pixeles = 2.0 

        self.objetos_modelo = []
        self.objetos_canvas = {} 
        self.objeto_seleccionado = None
        self.animacion_activa = False
        self.animation_id = None

        self.crear_widgets()
        self.inicializar_modelo()
        self.dibujar_objetos()
        
    def coords_a_canvas(self, pos_x, pos_y):
        """Convierte coordenadas del modelo (M.km) a coordenadas de Canvas (píxeles)."""
        canvas_x = self.tamano_canvas / 2 + pos_x * self.escala_pixeles
        canvas_y = self.tamano_canvas / 2 - pos_y * self.escala_pixeles
        return canvas_x, canvas_y

    def crear_widgets(self):
        """Configura la estructura de la interfaz (Canvas y Panel Lateral)."""
        
        self.master.columnconfigure(0, weight=4) 
        self.master.columnconfigure(1, weight=1) 

        # --- CANVAS (Visualización) ---
        self.canvas = tk.Canvas(self.master, width=self.tamano_canvas, height=self.tamano_canvas, bg="black")
        self.canvas.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.canvas.bind("<Button-1>", self.seleccionar_objeto)

        # --- PANEL LATERAL (Controles e Información) ---
        panel_frame = tk.Frame(self.master, width=300, bg="light gray", bd=2, relief=tk.GROOVE)
        panel_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        tk.Label(panel_frame, text="Controles y Datos", font=("Arial", 14, "bold"), bg="light gray").pack(pady=10)

        tk.Button(panel_frame, text="Avanzar un paso de tiempo", command=self.avanzar_paso).pack(fill='x', padx=10, pady=5)

        self.boton_animar = tk.Button(panel_frame, text="Iniciar animación", command=self.iniciar_animacion)
        self.boton_animar.pack(fill='x', padx=10, pady=5)

        tk.Label(panel_frame, text="\nInformación del Objeto Seleccionado", font=("Arial", 10, "bold"), bg="light gray").pack(pady=5)
        
        self.info_text = tk.Text(panel_frame, height=20, width=35, bg="white", state=tk.DISABLED)
        self.info_text.pack(padx=10, pady=5)

    def inicializar_modelo(self):
        """Crea las instancias del modelo (los objetos espaciales)."""
        cc_hubble = CentroControl("Hubble Mission Center", "EE. UU.", 15)
        cc_esa = CentroControl("ESA Control", "Europa", 20)
        
        # Objetos Artificiales
        sat1 = SateliteArtificial(
            nombre="Webb", pos_x=150.0, pos_y=50.0, vel_x=0.0, vel_y=0.0,
            id_mision="JWST-1", agencia="NASA", pais_lider="EE. UU.", estado_operativo="En órbita L2",
            cuerpo_orbita="Sol", altura_orbita=1500000.0, funcion_principal="Observación infrarroja",
            centro_control=cc_hubble
        )
        sat2 = SateliteArtificial(
            nombre="Sentinel", pos_x=40.0, pos_y=50.0, vel_x=0.5, vel_y=-0.2,
            id_mision="SENT-3B", agencia="ESA", pais_lider="Francia", estado_operativo="En órbita LEO",
            cuerpo_orbita="Tierra", altura_orbita=815.0, funcion_principal="Monitorización terrestre",
            centro_control=cc_esa
        )
        cohete1 = Cohete(
            nombre="Starship", pos_x=-5.0, pos_y=5.0, vel_x=0.0, vel_y=0.0,
            id_mision="FLT-4", agencia="SpaceX", pais_lider="EE. UU.", estado_operativo="Listo para lanzamiento",
            empuje_total=17.0, capacidad_carga_max=150000.0, num_lanzamientos=0,
            centro_control=cc_hubble
        )

        # Cuerpos Naturales
        planeta_tierra = Planeta(
            nombre="Tierra", pos_x=0.0, pos_y=0.0, vel_x=0.0, vel_y=0.0,
            tipo_cuerpo="Planeta", sistema_estelar="Sistema Solar", masa=5.97e24,
            radio_medio=6371.0, max_satelites=1, tiene_atmosfera=True
        )
        satelite_luna = SateliteNatural(
            nombre="Luna", pos_x=10.0, pos_y=0.0, vel_x=0.0, vel_y=0.5,
            tipo_cuerpo="Satélite Natural", sistema_estelar="Sistema Solar", masa=7.34e22,
            cuerpo_orbita="Tierra", distancia_media=384400.0
        )
        # La creación de Cometa ahora funciona correctamente
        cometa_halley = Cometa(
            nombre="Halley", pos_x=-150.0, pos_y=200.0, vel_x=1.5, vel_y=-0.5,
            tipo_cuerpo="Cometa", sistema_estelar="Sistema Solar", masa=2.2e14,
            periodo_orbital=76.0, muestra_cola=False
        )

        self.objetos_modelo.extend([planeta_tierra, satelite_luna, cometa_halley, sat1, sat2, cohete1])
        self.actualizar_panel_info() 
        
    def dibujar_objetos(self):
        """Dibuja los objetos del modelo en el Canvas."""
        self.canvas.delete("all")
        self.objetos_canvas = {} 

        for obj in self.objetos_modelo:
            x, y = self.coords_a_canvas(obj.pos_x, obj.pos_y)

            radio = 5
            color = "gray"
            outline = "white"

            if isinstance(obj, Planeta):
                radio = 15
                color = "blue"
            elif isinstance(obj, CuerpoCelesteNatural):
                radio = 8
                color = "brown"
            elif isinstance(obj, SateliteArtificial):
                radio = 4
                color = "yellow"
                outline = "red"
            elif isinstance(obj, Cohete):
                radio = 6
                color = "red"
                outline = "yellow"

            canvas_id = self.canvas.create_oval(
                x - radio, y - radio, x + radio, y + radio,
                fill=color, outline=outline, tags=(obj.nombre, "objeto_espacial")
            )
            self.objetos_canvas[canvas_id] = obj

            self.canvas.create_text(x, y + radio + 5, text=obj.nombre, fill="white", tags=(obj.nombre))

            if obj is self.objeto_seleccionado:
                self.canvas.create_oval(
                    x - radio - 4, y - radio - 4, x + radio + 4, y + radio + 4,
                    outline="lime", width=2, tags=("seleccion")
                )

    def avanzar_paso(self, delta_t=1.0):
        """Avanza la simulación un paso de tiempo."""
        
        for obj in self.objetos_modelo:
            obj.avanzar_tiempo(delta_t)
            
        # Ejemplo de acción de modelo: Lanzamiento del cohete
        cohete_starship = self.objetos_modelo[5]
        if isinstance(cohete_starship, Cohete) and cohete_starship.estado_operativo == "Listo para lanzamiento":
             cohete_starship.lanzar()

        self.dibujar_objetos()
        self.actualizar_panel_info()

    def animar(self):
        """Función recursiva para la animación (usando tk.after)."""
        if self.animacion_activa:
            self.avanzar_paso(delta_t=0.1) 
            self.animation_id = self.master.after(50, self.animar) 

    def iniciar_animacion(self):
        """Inicia o detiene la animación."""
        if not self.animacion_activa:
            self.animacion_activa = True
            self.boton_animar.config(text="Detener animación")
            self.animar()
        else:
            self.animacion_activa = False
            self.boton_animar.config(text="Iniciar animación")
            if self.animation_id:
                self.master.after_cancel(self.animation_id)
                self.animation_id = None

    def seleccionar_objeto(self, event):
        """Maneja el evento de clic para seleccionar un objeto."""
        canvas_item_ids = self.canvas.find_closest(event.x, event.y)
        
        found_id = None
        for item_id in canvas_item_ids:
            if item_id in self.objetos_canvas:
                found_id = item_id
                break
        
        if found_id:
            self.objeto_seleccionado = self.objetos_canvas[found_id]
            print("[GUI] Objeto seleccionado:", self.objeto_seleccionado.nombre)
            self.actualizar_panel_info()
            self.dibujar_objetos() 
            
    def actualizar_panel_info(self):
        """Actualiza la caja de texto con la información del objeto seleccionado."""
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)

        if self.objeto_seleccionado:
            datos = str(self.objeto_seleccionado)
            self.info_text.insert(tk.END, datos)
        else:
            self.info_text.insert(tk.END, "Selecciona un objeto en el Canvas para ver sus datos (nombre, tipo, estado, sistemas internos, posición y velocidad).")
            
        self.info_text.config(state=tk.DISABLED)

# -----------------------------------------------------------------------------
# 3. EJECUCIÓN PRINCIPAL
# -----------------------------------------------------------------------------

if __name__ == '__main__':
    root = tk.Tk()
    app = SimuladorEspacial(root)
    root.mainloop()