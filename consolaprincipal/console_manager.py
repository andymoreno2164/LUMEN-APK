"""
============================================================
💫 LUMEN OS
CONSOLE MANAGER
Coordinador de la Consola Inteligente
Versión 2.1 Alpha
============================================================
"""
import copy
from datetime import datetime
from consolaprincipal.blueprint.master_blueprint import (
    MASTER_BLUEPRINT,
    mostrar_estado,
    progreso,
    siguiente_objetivo,
    obtener_estados
)

from consolaprincipal.command_parser import CommandParser
from consolaprincipal.blueprint.guide_blueprint import BLUEPRINT_GUIDE


class ConsoleManager:

    # =====================================
    # INICIALIZAR
    # =====================================

    def __init__(self):

        # =================================
        # ESTADO DE LA CONSOLA
        # =================================

        self.activa = True

        # =================================
        # INFORMACIÓN DEL SISTEMA
        # =================================

        self.estado = {

            "proyecto": "LUMEN OS",
            "version": "2.1 Alpha",
            "modo": "NORMAL",
            "inicio": datetime.now()

        }

        # =================================
        # DATOS GLOBALES
        # =================================

        self.master_blueprint = MASTER_BLUEPRINT

        self.blueprint_guide = BLUEPRINT_GUIDE

        # =================================
        # SERVICIOS COMPARTIDOS
        # =================================

        self.services = {

            "mostrar_estado": mostrar_estado,
            "progreso": progreso,
            "siguiente_objetivo": siguiente_objetivo,
            "obtener_estados": obtener_estados

        }

        # =================================
        # MEMORIA DE LA CONSOLA
        # =================================

        self.memoria = {

            # Navegación
            "manager_actual": None,
            "blueprint_actual": None,
            "archivo_actual": None,

            # Últimos elementos
            "ultimo_manager": None,
            "ultimo_archivo": None,
            "ultimo_comando": None,

            # Búsquedas
            "ultima_busqueda": None,
            "resultados_busqueda": [],

            # Selección
            "seleccion": None,

            # Mensajes
            "ultimo_mensaje": None,

            # Errores
            "errores": []

        }
        
        # =================================
        # BACKUPS DE MEMORIA
        # =================================

        self.backups_memoria = []

        self.limite_backups = 20

        # =================================
        # HISTORIAL
        # =================================

        self.historial = []

        # =================================
        # CONFIGURACIÓN
        # =================================

        self.config = {}

        # =================================
        # PLUGINS
        # =================================

        self.plugins = {}

        # =================================
        # SESIÓN
        # =================================

        self.session = {}

        # =================================
        # PARSER
        # =================================

        self.parser = CommandParser(self)

    # =====================================
    # SERVICIOS
    # =====================================

    def servicio(self, nombre):

        return self.services.get(nombre)

    # =====================================
    # MEMORIA
    # =====================================

    def guardar(self, clave, valor):

        self.memoria[clave] = valor

    # =====================================

    def recordar(self, clave):

        return self.memoria.get(clave)

    # =====================================

    def olvidar(self, clave):

        if clave in self.memoria:

            self.memoria[clave] = None

    # =====================================
    # CREAR BACKUP DE MEMORIA
    # =====================================

    def crear_backup(self):

        backup = {
            "estado": copy.deepcopy(self.estado),

            "memoria": copy.deepcopy(self.memoria),

            "historial": copy.deepcopy(self.historial),

            "session": copy.deepcopy(self.session),

            "config": copy.deepcopy(self.config)

        }

        self.backups_memoria.append(backup)

        if len(self.backups_memoria) > self.limite_backups:

            self.backups_memoria.pop(0)
    #================≈====≈==========
    #
    def reiniciar_memoria(self):

        self.limpiar_memoria()

        self.memoria["ultimo_mensaje"] = "Memoria reiniciada."
     # =====================================

    def limpiar_memoria(self):
        self.crear_backup()

        for clave in self.memoria:

            if isinstance(self.memoria[clave], list):

                self.memoria[clave].clear()

            else:

                self.memoria[clave] = None
                
                
    # =====================================
    def existe_plugin(self, nombre):

        return nombre in self.plugins
    
    # RECUPERAR MEMORIA
    # =====================================

    def recuperar_memoria(self):

        if not self.backups_memoria:

            return False

        backup = self.backups_memoria.pop()
       
        self.estado = backup["estado"]

        self.memoria = backup["memoria"]

        self.historial = backup["historial"]

        self.session = backup["session"]

        self.config = backup["config"]

        return True          


    # =====================================
    # TOTAL BACKUPS
    # =====================================

    def total_backups(self):

        return len(self.backups_memoria)
        
    # =====================================
    # LIMPIAR BACKUPS
    # =====================================

    def limpiar_backups(self):

        self.backups_memoria.clear()    
    # =====================================
    # HISTORIAL
    # =====================================

    def registrar_historial(self, comando):

        self.historial.append(comando)

    # =====================================

    def obtener_historial(self):

        return self.historial

    # =====================================
    # ERRORES
    # =====================================

    def registrar_error(self, mensaje):

        self.memoria["errores"].append(mensaje)

    # =====================================

    def obtener_errores(self):

        return self.memoria["errores"]

    # =====================================
    # SESIÓN
    # =====================================

    def establecer_sesion(self, clave, valor):

        self.session[clave] = valor

    # =====================================

    def obtener_sesion(self, clave):

        return self.session.get(clave)

    # =====================================
    # CONFIGURACIÓN
    # =====================================

    def configurar(self, clave, valor):

        self.config[clave] = valor

    # =====================================

    def obtener_configuracion(self, clave):

        return self.config.get(clave)

    # =====================================
    # PLUGINS
    # =====================================

    def registrar_plugin(self, nombre, plugin):

        self.plugins[nombre] = plugin

    # =====================================

    def obtener_plugin(self, nombre):

        return self.plugins.get(nombre)
    
    

    # =====================================
    # INICIAR
    # =====================================

    def iniciar(self):

        self.mostrar_bienvenida()

        self.ciclo_principal()

    # =====================================
    # BIENVENIDA
    # =====================================

    def mostrar_bienvenida(self):

        print("══════════════════════════════════════════════════════════════")
        print("                      💫 LUMEN OS")
        print("                   MASTER CONSOLE")
        print("                    Versión 2.0 Alpha")
        print("══════════════════════════════════════════════════════════════")
        print()
        print("Proyecto : LUMEN OS")
        print("Estado   : Operativo")
        print()
        print("══════════════════════════════════════════════════════════════")
        print("COMANDOS PRINCIPALES")
        print("══════════════════════════════════════════════════════════════")
        print()
        print("ayuda")
        print("listar")
        print("abrir <nombre>")
        print("manager <nombre>")
        print("buscar <texto>")
        print("estado")
        print("progreso")
        print("siguiente")
        print("ruta")
        print("historial")
        print("limpiar")
        print("salir")
        print()
        print("══════════════════════════════════════════════════════════════")

    # =====================================
    # CICLO PRINCIPAL
    # =====================================

    def ciclo_principal(self):

        while self.activa:

            comando = input("\nLUMEN > ").strip()

            if not comando:
                continue

            self.historial.append(comando)

            self.ejecutar_comando(comando)

    # =====================================
    # EJECUTAR
    # =====================================

    def ejecutar_comando(self, comando):

        if comando.lower() == "salir":

            self.salir()

            return

        self.parser.procesar(comando)

    # =====================================
    # SALIR
    # =====================================

    def salir(self):

        print("\nCerrando LUMEN OS...")

        self.activa = False


if __name__ == "__main__":

    consola = ConsoleManager()

    consola.iniciar()
