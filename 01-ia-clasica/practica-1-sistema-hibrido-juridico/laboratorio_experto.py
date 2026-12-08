# Laboratorio Interactivo de Sistemas Expertos (Experta en Python)
# Introduccion a la Inteligencia Artificial - UNAL Medellin
# Estudiante: Rafael Junior Florez Rivera

import collections.abc
import collections
if not hasattr(collections, 'Mapping'):
    collections.Mapping = collections.abc.Mapping

from experta import KnowledgeEngine, Rule, Fact, NOT, MATCH, AS


# =====================================================================
# 1. DEFINICION DE HECHOS (PLANTILLAS DE INFORMACION)
# =====================================================================
# Un Fact es simplemente una afirmacion que puede ser Verdadera en la
# Memoria de Trabajo (Working Memory). Piensalo como una tarjeta en un tablero.

class LuzEncendida(Fact):
    """Indica que una luz del tablero del carro esta encendida."""
    pass

class Diagnostico(Fact):
    """Indica una conclusion o falla identificada."""
    pass

class AccionReparacion(Fact):
    """Indica la solucion recomendada."""
    pass

class AlarmaAtendida(Fact):
    """
    LOCK-FACT (Hecho Cerrojo):
    Se declara exclusivamente para indicar que una alarma ya fue procesada,
    evitando que la regla vuelva a activarse en un ciclo infinito.
    """
    pass


class Vehiculo(Fact):
    """Representa un auto que ingresa al taller con placa y marca."""
    pass

class RevisionCompletada(Fact):
    """Lock-Fact que indica que un auto especifico ya fue revisado."""
    pass


# =====================================================================
# 2. MOTOR DE INFERENCIA DE EJEMPLO
# =====================================================================
class TallerMecanico(KnowledgeEngine):

    # -----------------------------------------------------------------
    # EXPERIMENTO 1: Entendiendo el decorador @Rule
    # -----------------------------------------------------------------
    @Rule(LuzEncendida(color="rojo", simbolo="bateria"))
    def regla_bateria(self):
        print("[REGLA DISPARADA] Se detecto luz roja de bateria.")
        self.declare(Diagnostico(falla="Alternador defectuoso o bateria agotada"))

    # -----------------------------------------------------------------
    # EXPERIMENTO 2: Prioridad con 'salience'
    # -----------------------------------------------------------------
    @Rule(LuzEncendida(color="rojo", simbolo="aceite"), salience=100)
    def regla_aceite_urgente(self):
        print("[REGLA URGENTE DISPARADA] Luz roja de aceite (Salience = 100).")
        self.declare(Diagnostico(falla="Presion de aceite critica"))
        self.declare(AccionReparacion(orden="Detener motor inmediatamente"))

    # -----------------------------------------------------------------
    # EXPERIMENTO 3: Variables con MATCH, asignacion con AS y Lock-Fact
    # MATCH.p captura la placa y MATCH.m captura la marca de forma dinamica.
    # AS.auto_ref guarda la referencia al hecho completo del vehiculo.
    # -----------------------------------------------------------------
    @Rule(
        AS.auto_ref << Vehiculo(placa=MATCH.p, marca=MATCH.m),
        NOT(RevisionCompletada(placa=MATCH.p)),
        salience=50
    )
    def regla_inspeccion_dinamica(self, auto_ref, p, m):
        print(f"[REGLA DINÁMICA CON MATCH] Vehículo {m} con placa {p} ha sido inspeccionado.")
        # Usamos p para poner el cerrojo exclusivo a esta placa
        self.declare(RevisionCompletada(placa=p))


# =====================================================================
# 3. FUNCION DE DEMOSTRACION INTERACTIVA
# =====================================================================
def ejecutar_demostracion():
    print("=" * 60)
    print("INICIANDO LABORATORIO INTERACTIVO DE SISTEMAS EXPERTOS")
    print("=" * 60)

    # 1. Instanciamos el motor
    motor = TallerMecanico()

    # 2. reset(): Limpia la memoria de trabajo y prepara la red Rete
    motor.reset()
    print("\n1. Memoria de trabajo inicial (despues de reset):")
    for f_id, f_val in motor.facts.items():
        print(f"   f-{f_id}: {f_val}")

    # 3. Inyectamos hechos iniciales en la memoria
    print("\n2. Inyectando hechos en la memoria de trabajo...")
    motor.declare(LuzEncendida(color="rojo", simbolo="aceite"))
    motor.declare(LuzEncendida(color="rojo", simbolo="bateria"))
    motor.declare(Vehiculo(placa="ABC-123", marca="Mazda"))
    motor.declare(Vehiculo(placa="XYZ-789", marca="Toyota"))

    print("\n3. Hechos en memoria ANTES de run():")
    for f_id, f_val in motor.facts.items():
        print(f"   f-{f_id}: {type(f_val).__name__} -> {dict(f_val)}")

    # 4. run(): El motor entra al ciclo Match-Resolve-Act
    print("\n4. Disparando motor.run()...")
    motor.run()

    # 5. Estado final de la memoria de trabajo
    print("\n5. Hechos en memoria DESPUES de run():")
    for f_id, f_val in motor.facts.items():
        print(f"   f-{f_id}: {type(f_val).__name__} -> {dict(f_val)}")

# =====================================================================
# 4. RETO PRÁCTICO: MINI-SISTEMA DE ASISTENCIA PENAL (ESCRIBE TU CÓDIGO)
# =====================================================================
# En este ejercicio vas a crear las reglas de un sistema de urgencias penales.
# Imagina que recibes denuncias ciudadanas y el sistema debe clasificar
# si se requiere patrulla inmediata por flagrancia o si va a investigación.

class Denuncia(Fact):
    """
    Representa una denuncia penal que entra al sistema.
    Campos esperados: caso_id, delito, flagrancia (True o False)
    """
    pass

class OrdenCaptura(Fact):
    """Accion urgente generada cuando hay flagrancia."""
    pass

class AperturaInvestigacion(Fact):
    """Accion ordinaria generada cuando NO hay flagrancia."""
    pass

class DenunciaAtendida(Fact):
    """
    LOCK-FACT:
    Marca que el caso_id ya fue gestionado por el sistema penal.
    """
    pass


class SistemaPenalUrgencias(KnowledgeEngine):

    # -----------------------------------------------------------------
    # RETO 1: FLAGRANCIA URGENTE (Salience = 100)
    # Si la denuncia tiene flagrancia=True:
    # 1. Captura el caso_id usando MATCH.cid y el delito usando MATCH.d
    # 2. Asigna salience=100
    # 3. En el cuerpo declara OrdenCaptura(caso_id=cid, entidad="policia_cuadrante")
    # -----------------------------------------------------------------
    # TU CÓDIGO AQUÍ:
     @Rule(Denuncia(caso_id = MATCH.cid, delito = MATCH.d , flagrancia = True), salience= 100)
     def flagrancia_inmediata(self, cid, d):
         print(f"caso denuciado: {cid} por el delito de {d}")
         self.declare(OrdenCaptura(caso_id = cid, entidad = "policia_cuadrante"))

    # -----------------------------------------------------------------
    # RETO 2: VÍA ORDINARIA SIN FLAGRANCIA (Salience = 30)
    # Si la denuncia tiene flagrancia=False:
    # 1. Captura caso_id con MATCH.cid y delito con MATCH.d
    # 2. Asigna salience=30
    # 3. En el cuerpo declara AperturaInvestigacion(caso_id=cid, fiscalia="seccional_fiscalia")
    # -----------------------------------------------------------------
    # TU CÓDIGO AQUÍ:
     @Rule(Denuncia(caso_id = MATCH.cid, delito = MATCH.d , flagrancia = False), salience= 30)
     def via_ordinaria(self, cid, d):
         print(f"caso denuciado: {cid} por el delito de {d}")
         self.declare(AperturaInvestigacion(caso_id = cid, fiscalia = "seccional_fiscalia"))




    # -----------------------------------------------------------------
    # RETO 3: EL CERROJO LOCK-FACT (Salience = 10)
    # Esta regla debe sellar el caso para evitar bucles.
    # 1. Empareja con Denuncia(caso_id=MATCH.cid)
    # 2. Verifica con NOT(DenunciaAtendida(caso_id=MATCH.cid))
    # 3. Asigna salience=10
    # 4. En el cuerpo declara DenunciaAtendida(caso_id=cid)
    # -----------------------------------------------------------------
    # TU CÓDIGO AQUÍ:
     @Rule(Denuncia(caso_id = MATCH.cid),
           NOT(DenunciaAtendida(caso_id = MATCH.cid)), salience= 10)
     def sellar_caso_lock_fact(self, cid):
         self.declare(DenunciaAtendida(caso = cid))


def ejecutar_reto_penal():
    print("\n" + "=" * 60)
    print("EJECUTANDO RETO: SISTEMA PENAL DE URGENCIAS")
    print("=" * 60)

    motor_penal = SistemaPenalUrgencias()
    motor_penal.reset()

    # Caso 1: Robo en flagrancia (capturado con las manos en la masa)
    motor_penal.declare(Denuncia(caso_id="CASO-001", delito="hurto_celular", flagrancia=True))

    # Caso 2: Estafa cometida hace un mes (no flagrancia)
    motor_penal.declare(Denuncia(caso_id="CASO-002", delito="estafa_bancaria", flagrancia=False))

    print("\nHechos ingresados a la memoria:")
    for f_id, f_val in motor_penal.facts.items():
        print(f"   f-{f_id}: {type(f_val).__name__} -> {dict(f_val)}")

    print("\nDisparando motor_penal.run()...")
    motor_penal.run()

    print("\nHechos finales en memoria tras la inferencia:")
    for f_id, f_val in motor_penal.facts.items():
        print(f"   f-{f_id}: {type(f_val).__name__} -> {dict(f_val)}")


if __name__ == "__main__":
    ejecutar_demostracion()
    # Descomenta la siguiente linea cuando hayas completado las reglas:
    # ejecutar_reto_penal()

