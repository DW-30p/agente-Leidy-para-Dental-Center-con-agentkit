# agent/tools.py — Herramientas del agente para Dental Center
# Generado por AgentKit

import os
import yaml
import logging
from datetime import datetime

logger = logging.getLogger("agentkit")


def cargar_info_negocio() -> dict:
    """Carga la información del negocio desde business.yaml."""
    try:
        with open("config/business.yaml", "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        logger.error("config/business.yaml no encontrado")
        return {}


def obtener_horario() -> dict:
    """Retorna el horario de atención de Dental Center."""
    info = cargar_info_negocio()
    ahora = datetime.now()
    dia_semana = ahora.weekday()  # 0=Lunes, 6=Domingo
    hora_actual = ahora.hour

    if dia_semana <= 4:  # Lunes a Viernes
        esta_abierto = 9 <= hora_actual < 19
    elif dia_semana == 5:  # Sábado
        esta_abierto = 9 <= hora_actual < 12
    else:  # Domingo
        esta_abierto = False

    return {
        "horario": info.get("negocio", {}).get("horario", "Lunes a Viernes 9am a 7pm, Sábados 9am a 12pm"),
        "esta_abierto": esta_abierto,
    }


def obtener_servicios() -> list[dict]:
    """Retorna la lista de servicios disponibles en Dental Center."""
    return [
        {
            "categoria": "Odontología General",
            "servicios": [
                "Revisión y diagnóstico",
                "Limpieza dental (profilaxis)",
                "Empastes y resinas",
                "Extracciones dentales",
                "Tratamiento de caries",
                "Sellantes de fosas y fisuras",
                "Cuidado preventivo",
            ]
        },
        {
            "categoria": "Estética Dental",
            "servicios": [
                "Blanqueamiento dental",
                "Carillas de porcelana",
                "Resinas estéticas",
                "Diseño de sonrisa",
            ]
        },
        {
            "categoria": "Ortodoncia",
            "servicios": [
                "Brackets tradicionales (metálicos)",
                "Ortodoncia transparente (alineadores)",
                "Correctores dentales",
                "Seguimiento personalizado",
            ]
        },
    ]


def registrar_solicitud_cita(nombre: str, servicio: str, disponibilidad: str) -> dict:
    """
    Registra una solicitud de cita para procesamiento posterior.
    En producción, esto se integraría con un sistema de agenda.
    """
    solicitud = {
        "nombre": nombre,
        "servicio": servicio,
        "disponibilidad": disponibilidad,
        "timestamp": datetime.now().isoformat(),
        "estado": "pendiente_confirmacion",
    }
    logger.info(f"Solicitud de cita: {solicitud}")
    return solicitud


def buscar_en_knowledge(consulta: str) -> str:
    """Busca información relevante en los archivos de /knowledge."""
    resultados = []
    knowledge_dir = "knowledge"

    if not os.path.exists(knowledge_dir):
        return "No hay archivos de conocimiento disponibles."

    for archivo in os.listdir(knowledge_dir):
        ruta = os.path.join(knowledge_dir, archivo)
        if archivo.startswith(".") or not os.path.isfile(ruta):
            continue
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
                if consulta.lower() in contenido.lower():
                    resultados.append(f"[{archivo}]: {contenido[:500]}")
        except (UnicodeDecodeError, IOError):
            continue

    if resultados:
        return "\n---\n".join(resultados)
    return "No encontré información específica sobre eso en mis archivos."
