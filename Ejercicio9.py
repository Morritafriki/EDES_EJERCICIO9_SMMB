
# -----------------------------------------------------------------------------
# 1. CLASES DE COMPONENTES INTERNOS (COMPOSICIÓN)
# -----------------------------------------------------------------------------

class SistemaPropulsion:
    """Representa el motor y depósito de combustible de una nave."""
    def __init__(self, tipo_combustible: str, cant_combustible: float, empuje_max: float):
        self.tipo_combustible = tipo_combustible
        self.cant_combustible = cant_combustible
        self.empuje_maximo = empuje_max

    def consumir_combustible(self, cantidad: float):
        """Consume combustible y simula la acción."""
        if self.cant_combustible >= cantidad:
            self.cant_combustible -= cantidad
            print("    [Propulsion]: Consumidos", str(round(cantidad, 2)), "unidades de", self.tipo_combustible, ".")
        else:
            print("    [Propulsion]: ¡Combustible agotado! No se puede consumir.")
            self.cant_combustible = 0

    def queda_combustible(self) -> bool:
        """Indica si queda combustible."""
        return self.cant_combustible > 0
    
    def __str__(self):
        return ("  - Propulsion: Tipo: " + self.tipo_combustible + 
                ", Combustible: " + str(round(self.cant_combustible, 2)) + 
                ", Empuje Max: " + str(self.empuje_maximo) + " MN")


class SistemaComunicaciones:
    """Representa el equipo de radio y transmisión."""
    def __init__(self, potencia_max: float, frecuencias_sop: list, operativo: bool):
        self.potencia_max_tx = potencia_max
        self.frecuencias_soportadas = frecuencias_sop
        self.esta_operativo = operativo

    def enviar_mensaje(self, destino: str, mensaje: str):
        """Simula el envío de un mensaje."""
        if self.esta_operativo:
            print("    [Comms]: Enviando '", mensaje, "' a ", destino, " con ", self.potencia_max_tx, " kW.", sep="")
        else:
            print("    [Comms]: Fallo de comunicación. Sistema averiado.")

    def __str__(self):
        op_str = "Operativo" if self.esta_operativo else "Averiado"
        freq_str = ", ".join(self.frecuencias_soportadas)
        return ("  - Comms: Potencia Max: " + str(self.potencia_max_tx) + " kW, " +
                "Frecuencias: [" + freq_str + "], Estado: " + op_str)


# -----------------------------------------------------------------------------
# 2. JERARQUÍA PRINCIPAL (HERENCIA)
# -----------------------------------------------------------------------------

class ObjetoEspacial:
    """Clase base para cualquier objeto en el simulador."""
    def __init__(self, nombre: str, pos_x: float, pos_y: float, vel_x: float, vel_y: float):
        self.nombre = nombre
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.vel_x = vel_x
        self.vel_y = vel_y

    def avanzar_tiempo(self, delta_t: float = 1.0):
        """Actualiza la posición del objeto en un paso de tiempo."""
        self.pos_x += self.vel_x * delta_t
        self.pos_y += self.vel_y * delta_t
        
    def __str__(self):
        return ("Pos: (" + str(round(self.pos_x, 2)) + ", " + str(round(self.pos_y, 2)) + ") Millones km, " +
                "Vel: (" + str(round(self.vel_x, 2)) + ", " + str(round(self.vel_y, 2)) + ") Millones km/paso")

# --- SUBCLASES DE CUERPOS CELESTES NATURALES ---

class CuerpoCelesteNatural(ObjetoEspacial):
    """Superclase para objetos naturales."""
    def __init__(self, nombre: str, pos_x: float, pos_y: float, vel_x: float, vel_y: float,
                 tipo_cuerpo: str, sistema_estelar: str, masa: float):
        super().__init__(nombre, pos_x, pos_y, vel_x, vel_y)
        self.tipo_cuerpo = tipo_cuerpo
        self.sistema_estelar = sistema_estelar
        self.masa = masa
        
    def __str__(self):
        base_str = super().__str__()
        return ("\n--- " + self.nombre + " (" + self.tipo_cuerpo + ") ---\n" +
                "Sistema: " + self.sistema_estelar + " | Masa: " + str(self.masa) + " kg | " + base_str)

class Planeta(CuerpoCelesteNatural):
    """Cuerpo celeste de tipo Planeta."""
    def __init__(self, *args, radio_medio: float, max_satelites: int, tiene_atmosfera: bool, **kwargs):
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
    """Cuerpo celeste de tipo Satélite Natural (Luna)."""
    def __init__(self, *args, cuerpo_orbita: str, distancia_media: float, **kwargs):
        super().__init__(*args, **kwargs)
        self.cuerpo_orbita = cuerpo_orbita
        self.distancia_media = distancia_media

    def __str__(self):
        base_str = super().__str__()
        return (base_str + "\n" +
                "  Info Satélite Nat.: Orbita a: " + self.cuerpo_orbita + ", Distancia Media: " + str(self.distancia_media) + " km")

class Cometa(CuerpoCelesteNatural):
    """Cuerpo celeste de tipo Cometa."""
    def __init__(self, *args, periodo_orbital: float, muestra_cola: bool, **kwargs):
        super().__init__(*args, **kwargs)
        self.periodo_orbital = periodo_orbital
        self.muestra_cola = muestra_cola

    def __str__(self):
        base_str = super().__str__()
        cola_str = "Sí" if self.muestra_cola else "No"
        return (base_str + "\n" +
                "  Info Cometa: Período: " + str(self.periodo_orbital) + " años, Muestra cola: " + cola_str)

# --- SUBCLASES DE ESTRUCTURAS ESPACIALES ARTIFICIALES ---

class EstructuraEspacialArtificial(ObjetoEspacial):
    """Superclase para estructuras artificiales."""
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
                "Centro de Control: " + cc_nombre + " | " + base_str)

class SateliteArtificial(EstructuraEspacialArtificial):
    """Estructura Artificial de tipo Satélite (Composición de sistemas)."""
    def __init__(self, *args, cuerpo_orbita: str, altura_orbita: float, funcion_principal: str, **kwargs):
        super().__init__(*args, **kwargs)
        self.cuerpo_orbita = cuerpo_orbita
        self.altura_orbita = altura_orbita
        self.funcion_principal = funcion_principal
        
        # Composición: Sistemas internos
        self.propulsion = SistemaPropulsion("Xenón", 500.0, 0.05) 
        self.comunicaciones = SistemaComunicaciones(10.0, ["X-Band", "Ka-Band"], True)

    def __str__(self):
        base_str = super().__str__()
        return (base_str + "\n" +
                "  Info Satélite Art.: Órbita a: " + self.cuerpo_orbita + ", Altura: " + str(self.altura_orbita) + " km, Función: " + self.funcion_principal + "\n" +
                str(self.propulsion) + "\n" + str(self.comunicaciones))

class Cohete(EstructuraEspacialArtificial):
    """Estructura Artificial de tipo Cohete (Composición de sistemas)."""
    def __init__(self, *args, empuje_total: float, capacidad_carga_max: float, num_lanzamientos: int, **kwargs):
        super().__init__(*args, **kwargs)
        self.empuje_total = empuje_total
        self.capacidad_carga_max = capacidad_carga_max
        self.num_lanzamientos = num_lanzamientos

        # Composición: Sistemas internos
        self.propulsion = SistemaPropulsion("Keroseno RP-1", 8000.0, empuje_total)
        self.comunicaciones = SistemaComunicaciones(50.0, ["S-Band", "UHF"], True)

    def lanzar(self):
        """Simula un lanzamiento del cohete."""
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


# -----------------------------------------------------------------------------
# 3. CLASES DE AGRUPACIÓN (AGREGACIÓN) Y CONTROL (ASOCIACIÓN)
# -----------------------------------------------------------------------------

class CentroControl:
    """Representa un centro de control de misión (Asociación)."""
    def __init__(self, nombre: str, pais: str, num_operadores: int):
        self.nombre = nombre
        self.pais = pais
        self.num_operadores = num_operadores
        self.misiones_activas = []

    def enviar_orden(self, estructura: EstructuraEspacialArtificial, orden: str):
        """Simula el envío de una orden a una estructura."""
        print("\n[Centro", self.nombre, "]: Orden '", orden, "' enviada a ", estructura.nombre, ".", sep="")

    def consultar_estado(self, estructura: EstructuraEspacialArtificial):
        """Consulta el estado operativo de una estructura."""
        print("[Centro", self.nombre, "]: Estado de", estructura.nombre, ":", estructura.estado_operativo)

    def __str__(self):
        return ("Centro de Control: " + self.nombre + " (" + self.pais + ") - Operadores: " + str(self.num_operadores))


class SistemaPlanetario:
    """Agrupación de Cuerpos Celestes Naturales (Agregación)."""
    def __init__(self, nombre: str, cuerpo_principal: str):
        self.nombre = nombre
        self.cuerpo_principal = cuerpo_principal
        self.cuerpos_celestes = []

    def agregar_cuerpo(self, cuerpo: CuerpoCelesteNatural):
        """Agrega un cuerpo al sistema."""
        self.cuerpos_celestes.append(cuerpo)

    def __str__(self):
        info = "\n=== Sistema Planetario: " + self.nombre + " (Estrella: " + self.cuerpo_principal + ") ===\n"
        if self.cuerpos_celestes:
            info += "  Contiene " + str(len(self.cuerpos_celestes)) + " cuerpos celestes:\n"
            for cuerpo in self.cuerpos_celestes:
                info += "  - " + cuerpo.nombre + " (" + cuerpo.tipo_cuerpo + ")\n"
        else:
            info += "  (Vacío)\n"
        return info


class ConstelacionSatelites:
    """Agrupación de Estructuras Espaciales Artificiales (Agregación)."""
    def __init__(self, nombre: str, tipo_orbita_comun: str):
        self.nombre = nombre
        self.tipo_orbita_comun = tipo_orbita_comun
        self.estructuras = []

    def agregar_estructura(self, estructura: EstructuraEspacialArtificial):
        """Agrega una estructura a la constelación."""
        self.estructuras.append(estructura)

    def __str__(self):
        info = "\n=== Constelación: " + self.nombre + " (Órbita: " + self.tipo_orbita_comun + ") ===\n"
        if self.estructuras:
            info += "  Compuesta por " + str(len(self.estructuras)) + " estructuras:\n"
            for est in self.estructuras:
                info += "  - " + est.nombre + " (ID: " + est.id_mision + ", Estado: " + est.estado_operativo + ")\n"
        else:
            info += "  (Vacía)\n"
        return info


# =============================================================================
# 4. SIMULACIÓN Y EJECUCIÓN
# =============================================================================

print("INICIO DE SIMULACIÓN - ESTADO INICIAL")
print("====================================================\n")

# 1. Creación de Centro de Control (Asociación)
cc_hubble = CentroControl("Hubble Mission Center", "EE. UU.", 15)
cc_esa = CentroControl("ESA Control", "Europa", 20)

# 2. Creación de Estructuras Artificiales (Herencia + Composición)
sat1 = SateliteArtificial(
    nombre="Telescopio Webb", pos_x=450.0, pos_y=120.0, vel_x=0.0, vel_y=0.0,
    id_mision="JWST-1", agencia="NASA", pais_lider="EE. UU.", estado_operativo="En órbita L2",
    cuerpo_orbita="Sol", altura_orbita=1500000.0, funcion_principal="Observación infrarroja",
    centro_control=cc_hubble
)
sat2 = SateliteArtificial(
    nombre="Sentinel-3", pos_x=40.0, pos_y=50.0, vel_x=0.5, vel_y=-0.2,
    id_mision="SENT-3B", agencia="ESA", pais_lider="Francia", estado_operativo="En órbita LEO",
    cuerpo_orbita="Tierra", altura_orbita=815.0, funcion_principal="Monitorización terrestre",
    centro_control=cc_esa
)
cohete1 = Cohete(
    nombre="Starship S28", pos_x=0.0, pos_y=0.0, vel_x=0.0, vel_y=0.0,
    id_mision="FLT-4", agencia="SpaceX", pais_lider="EE. UU.", estado_operativo="Listo para lanzamiento",
    empuje_total=17.0, capacidad_carga_max=150000.0, num_lanzamientos=0,
    centro_control=cc_hubble
)

# 3. Creación de Cuerpos Naturales (Herencia)
planeta_tierra = Planeta(
    nombre="Tierra", pos_x=0.0, pos_y=0.0, vel_x=0.0, vel_y=0.0,
    tipo_cuerpo="Planeta", sistema_estelar="Sistema Solar", masa=5.97e24,
    radio_medio=6371.0, max_satelites=1, tiene_atmosfera=True
)
satelite_luna = SateliteNatural(
    nombre="Luna", pos_x=0.000384, pos_y=0.0, vel_x=0.0, vel_y=0.001,
    tipo_cuerpo="Satélite Natural", sistema_estelar="Sistema Solar", masa=7.34e22,
    cuerpo_orbita="Tierra", distancia_media=384400.0
)
cometa_halley = Cometa(
    nombre="Halley", pos_x=-150.0, pos_y=200.0, vel_x=1.5, vel_y=-0.5,
    tipo_cuerpo="Cometa", sistema_estelar="Sistema Solar", masa=2.2e14,
    periodo_orbital=76.0, muestra_cola=False
)

# 4. Creación de Agrupaciones (Agregación)
sistema_solar = SistemaPlanetario("Sistema Solar", "Sol")
sistema_solar.agregar_cuerpo(planeta_tierra)
sistema_solar.agregar_cuerpo(satelite_luna)
sistema_solar.agregar_cuerpo(cometa_halley)

constelacion_sentinel = ConstelacionSatelites("Sentinel Constellation", "Polar")
constelacion_sentinel.agregar_estructura(sat2)

# =============================================================================
# IMPRESIÓN DEL ESTADO INICIAL
# =============================================================================

print(sistema_solar)
print(constelacion_sentinel)

print(sat1)
print(sat2)
print(cohete1)

print("\n", cc_hubble, " - Controlando: ", sat1.nombre, ", ", cohete1.nombre, sep="")
print(cc_esa, " - Controlando:", sat2.nombre)

# =============================================================================
# CAMBIOS Y ACCIONES DE SIMULACIÓN
# =============================================================================

print("\n\nSIMULACIÓN: APLICANDO CAMBIOS...")
print("===================================")

# 1. Movimiento (Cambio de posición)
print("\n[Acción 1]: Avanzar un paso de tiempo (t=1.0)")
planeta_tierra.avanzar_tiempo(delta_t=1.0)
satelite_luna.avanzar_tiempo(delta_t=1.0)
cohete1.avanzar_tiempo(delta_t=0.5)
print("    -> Nueva pos Luna: (", str(round(satelite_luna.pos_x, 6)), ", ", str(round(satelite_luna.pos_y, 6)), ")", sep="")

# 2. Acción de Cohete (Lanzamiento)
print("\n[Acción 2]: Lanzar Cohete (consume combustible y cambia estado)")
cohete1.lanzar()

# 3. Cambio manual de estado (Satélite 2)
print("\n[Acción 3]: Centro de control consulta y cambia estado de Satélite 2")
cc_esa.consultar_estado(sat2)
sat2.estado_operativo = "Mantenimiento"
cc_esa.consultar_estado(sat2)

# 4. Acción de Satélite (Consume combustible)
print("\n[Acción 4]: Satélite 1 usa propulsión para corrección orbital")
sat1.propulsion.consumir_combustible(5.5)

# =============================================================================
# IMPRESIÓN DEL ESTADO FINAL
# =============================================================================

print("\n\nESTADO FINAL DE SIMULACIÓN")
print("========================================")

print(planeta_tierra)
print(satelite_luna)
print(sat1)
print(sat2)
print(cohete1)