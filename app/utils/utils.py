import csv
from datetime import datetime
import os
import time

# Crear directorio para resultados
def crear_directorio(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

# Guarda un registro en un archivo CSV.
# evento: 'PARPADEO', 'ALERTA_ESTRES', 'REGLA_20_20_20'
# valor: El dato asociado (ej. el BPM actual o el nivel de tensión)
def guardar_log(folder, estado_humano, evento, valor):
    archivo_log = os.path.join(folder, "monitoreo_fatiga.csv")
    file_exists = os.path.isfile(archivo_log)
    
    with open(archivo_log, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # Si el archivo es nuevo, escribir cabeceras
        if not file_exists:
            writer.writerow(['Timestamp', 'Evento', 'Valor', 'Estado_Humano'])
            
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            evento,
            valor,
            estado_humano
        ])

# Generar archivo con resumen de la sesión
def generar_resumen_sesion(folder, total_parpadeos, estado_humano, inicio_sesion):
    archivo_resumen = os.path.join(folder, "resumen_ejecutivo.txt")
    ahora = datetime.now()
    
    # Cálculo de duración
    segundos_totales = int(time.time() - inicio_sesion)
    minutos = segundos_totales // 60
    segundos = segundos_totales % 60
    duracion_formateada = f"{minutos}m {segundos}s"

    # Cálculo de tasa de parpadeo (BPM Promedio de la sesión)
    minutos_float = segundos_totales / 60
    bpm_promedio = round(total_parpadeos / minutos_float, 2) if minutos_float > 0 else 0
    
    with open(archivo_resumen, "w", encoding='utf-8') as f:
        f.write("========================================\n")
        f.write("       RESUMEN EJECUTIVO EYEGUARD       \n")
        f.write("========================================\n")
        f.write(f"Fecha: {ahora.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Duración de la sesión: {duracion_formateada}\n")
        f.write(f"Total de parpadeos: {total_parpadeos}\n")
        f.write(f"BPM Promedio de sesión: {bpm_promedio}\n")
        f.write(f"Estado final: {estado_humano}\n")
        f.write("----------------------------------------\n")
        f.write("Análisis: ")
        if bpm_promedio < 10:
            f.write("Riesgo alto de fatiga ocular (BPM bajo).\n")
        else:
            f.write("Frecuencia de parpadeo saludable.\n")
        f.write("========================================\n")
    
    print(f"✅ Reporte generado: {archivo_resumen}")