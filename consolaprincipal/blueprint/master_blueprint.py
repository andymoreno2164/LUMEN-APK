"""
============================================================
💫 LUMEN OS
MASTER BLUEPRINT
Plano Maestro General del Sistema
Versión 1.0 Alpha
============================================================
"""


# ==========================================
# IMPORTAR PLANOS PRINCIPALES
# ==========================================

from .kernel_blueprint import KERNEL
from .scanner_blueprint import SCANNER
from .memory_blueprint import MEMORY
from .chat_blueprint import CHAT
from .knowledge_blueprint import KNOWLEDGE
from .identity_blueprint import IDENTITY
from .storage_blueprint import STORAGE
from .plugin_blueprint import PLUGIN
from .cloud_blueprint import CLOUD
from .security_blueprint import SECURITY
from .system_blueprint import SYSTEM
from .self_test_blueprint import SELF_TEST
from .agent_blueprint import AGENT

from .future_blueprint import FUTURE



# ==========================================
# INFORMACIÓN GENERAL
# ==========================================

MASTER_INFO = {

    "proyecto": "LUMEN OS",

    "version": "1.0 Alpha",

    "estado": "EN DESARROLLO",

    "descripcion":
    "Sistema operativo modular inteligente.",

    "core_managers": 13,

    "future_managers": 20

}



# ==========================================
# MAPA COMPLETO
# ==========================================

MASTER_BLUEPRINT = {


    "info": MASTER_INFO,


    "core": [

        KERNEL,
        SCANNER,
        MEMORY,
        CHAT,
        KNOWLEDGE,
        IDENTITY,
        STORAGE,
        PLUGIN,
        CLOUD,
        SECURITY,
        SYSTEM,
        SELF_TEST,
        AGENT

    ],


    "future": [

        FUTURE

    ]

}



# ==========================================
# FUNCIONES DEL PLANO MAESTRO
# ==========================================


def obtener_managers():

    lista = []

    for grupo in MASTER_BLUEPRINT["core"]:

        lista.append(
            grupo["nombre"]
        )

    return lista



def contar_archivos():

    total = 0

    for manager in MASTER_BLUEPRINT["core"]:

        total += len(
            manager["archivos"]
        )

    return total



def obtener_estados():


    estados = {

        "COMPLETADO":0,
        "DESARROLLO":0,
        "PENDIENTE":0,
        "ERROR":0

    }


    for manager in MASTER_BLUEPRINT["core"]:

        for archivo in manager["archivos"]:

            estado = archivo["estado"]


            if estado in estados:

                estados[estado]+=1


    return estados



def progreso():

    estados = obtener_estados()

    total = sum(
        estados.values()
    )


    if total == 0:

        return 0


    completados = estados["COMPLETADO"]


    return round(
        (completados / total) * 100,
        2
    )



def siguiente_objetivo():

    for manager in MASTER_BLUEPRINT["core"]:

        for archivo in manager["archivos"]:

            if archivo["estado"] == "PENDIENTE":

                return {

                    "manager": manager["nombre"],

                    "archivo": archivo["archivo"],

                    "id": archivo["id"],

                    "estado": archivo["estado"],

                    "descripcion": archivo["descripcion"],

                    "version": archivo.get(
                        "version",
                        ""
                    ),

                    "autor": archivo.get(
                        "autor",
                        ""
                    ),

                    "dependencias": archivo.get(
                        "dependencias",
                        []
                    )

                }

    return None


def mostrar_estado():


    print("="*60)

    print("💫 LUMEN OS")

    print("MASTER BLUEPRINT")

    print("="*60)


    print()

    print(
        "Managers Core:",
        MASTER_INFO["core_managers"]
    )

    print(
        "Managers Future:",
        MASTER_INFO["future_managers"]
    )


    print(
        "Archivos planificados:",
        contar_archivos()
    )


    print(
        "Progreso:",
        progreso(),
        "%"
    )


    print("="*60)



# ==========================================
# PRUEBA DIRECTA
# ==========================================


if __name__ == "__main__":


    mostrar_estado()


    print("\nSIGUIENTE OBJETIVO")


    objetivo = siguiente_objetivo()


    if objetivo:


        print(
            "Manager:",
            objetivo["manager"]
        )

        print(
            "Archivo:",
            objetivo["archivo"]
        )

        print(
            "ID:",
            objetivo["id"]
        )

        print(
            "Descripción:",
            objetivo["descripcion"]
        )