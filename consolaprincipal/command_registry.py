"""
============================================================
💫 LUMEN OS
COMMAND REGISTRY
Registro Oficial de Comandos
Versión 2.0 Alpha
============================================================
"""

# ==========================================================
# COMANDOS OFICIALES
# ==========================================================

COMMANDS = {

    # ======================================================
    # INFORMACIÓN
    # ======================================================

    "ayuda": {

        "id": "CMD-001",
        "nombre": "ayuda",
        "comando": "command_help",
        "clase": "CommandHelp",
        "metodo": "ejecutar",
        "descripcion": "Muestra la ayuda completa.",
        "categoria": "INFORMACION",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "ayuda",
            "ayuda buscar",
            "ayuda manager"
        ]

    },

    "listar": {

        "id": "CMD-002",
        "nombre": "listar",
        "comando": "command_list",
        "clase": "CommandList",
        "metodo": "ejecutar",
        "descripcion": "Lista todos los Blueprints.",
        "categoria": "INFORMACION",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "listar",
            "listar managers",
            "listar blueprints"
        ]

    },

    "abrir": {

        "id": "CMD-003",
        "nombre": "abrir",
        "comando": "command_open",
        "clase": "CommandOpen",
        "metodo": "ejecutar",
        "descripcion": "Abre un Blueprint o un archivo.",
        "categoria": "INFORMACION",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "abrir kernel",
            "abrir kernel.py",
            "abrir scanner_manager.py"
        ]

    },

    "manager": {

        "id": "CMD-004",
        "nombre": "manager",
        "comando": "command_manager",
        "clase": "CommandManager",
        "metodo": "ejecutar",
        "descripcion": "Muestra un Manager completo.",
        "categoria": "INFORMACION",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "manager kernel",
            "manager scanner",
            "manager memory"
        ]

    },

    "buscar": {

        "id": "CMD-005",
        "nombre": "buscar",
        "comando": "command_search",
        "clase": "CommandSearch",
        "metodo": "ejecutar",
        "descripcion": "Busca archivos y módulos.",
        "categoria": "PROYECTO",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "buscar kernel",
            "buscar memory",
            "buscar agent"
        ]

    },

    # ======================================================
    # PROYECTO
    # ======================================================

    "estado": {

        "id": "CMD-006",
        "nombre": "estado",
        "comando": "command_status",
        "clase": "CommandStatus",
        "metodo": "ejecutar",
        "descripcion": "Muestra el estado general del proyecto.",
        "categoria": "PROYECTO",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "estado"
        ]

    },

    "progreso": {

        "id": "CMD-007",
        "nombre": "progreso",
        "comando": "command_progress",
        "clase": "CommandProgress",
        "metodo": "ejecutar",
        "descripcion": "Muestra el progreso del proyecto.",
        "categoria": "PROYECTO",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "progreso"
        ]

    },

    "siguiente": {

        "id": "CMD-008",
        "nombre": "siguiente",
        "comando": "command_next",
        "clase": "CommandNext",
        "metodo": "ejecutar",
        "descripcion": "Muestra el siguiente objetivo.",
        "categoria": "PROYECTO",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "siguiente"
        ]

    },

    "ruta": {

        "id": "CMD-009",
        "nombre": "ruta",
        "comando": "command_route",
        "clase": "CommandRoute",
        "metodo": "ejecutar",
        "descripcion": "Muestra la ruta oficial del desarrollo.",
        "categoria": "PROYECTO",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "ruta"
        ]

    },

    # ======================================================
    # CONSOLA
    # ======================================================

    "historial": {

        "id": "CMD-010",
        "nombre": "historial",
        "comando": "command_history",
        "clase": "CommandHistory",
        "metodo": "ejecutar",
        "descripcion": "Muestra el historial de comandos.",
        "categoria": "CONSOLA",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "historial"
        ]

    },

    "limpiar": {

        "id": "CMD-011",
        "nombre": "limpiar",
        "comando": "command_clear",
        "clase": "CommandClear",
        "metodo": "ejecutar",
        "descripcion": "Limpia la consola.",
        "categoria": "CONSOLA",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "clase": "CommandSearch",
        "ejemplos": [
            "limpiar"
        ]

    },

    "salir": {

        "id": "CMD-012",
        "nombre": "salir",
        "comando": "command_exit",
        "clase": "CommandExit",
        "metodo": "ejecutar",
        "descripcion": "Cierra LUMEN OS.",
        "categoria": "CONSOLA",
        "estado": "ACTIVO",
        "version": "1.0 Alpha",
        "autor": "LUMEN OS",
        "permisos": "USER",
        "prioridad": 1,
        "requiere": [],
        "ejemplos": [
            "salir"
        ]

    }

}


# ==========================================================
# FUNCIONES
# ==========================================================

def obtener_comandos():
    return COMMANDS


def obtener_comando(nombre):
    return COMMANDS.get(nombre.lower())


def existe_comando(nombre):
    return nombre.lower() in COMMANDS


def listar_comandos():
    return sorted(COMMANDS.keys())


def comandos_por_categoria(categoria):
    return {
        nombre: datos
        for nombre, datos in COMMANDS.items()
        if datos["categoria"] == categoria.upper()
    }