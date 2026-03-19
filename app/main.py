import collections
import cv2
import time
from app.enums.estado_humano_enum import EstadoHumano
from app.enums.evento_enum import Evento
from app.constants.constants import FOLDER_DATA
from app.core.alerts_manager import AlertsManager 
from app.core.vision_engine import VisionEngine
from app.utils.utils import crear_directorio, generar_resumen_sesion, guardar_log

class EyeGuardApp:

    def __init__(self):
        self.engine = VisionEngine()
        self.cap = cv2.VideoCapture(0)
        
        # --- Variables de Estado ---
        self.ear_actual = 0.0
        self.total_parpadeos = 0
        self.frames_cerrados = 0
        self.estado_humano = EstadoHumano.ESTABLE.value
        self.bpm_actual = 0
        
        # --- Configuración de Umbrales ---
        self.EAR_THRESHOLD = 0.21  # Umbral para parpadeo
        self.CONSEC_FRAMES = 2     # Frames mínimos para contar parpadeo
        self.corriendo = True

        # --- Sistema de Alertas ---
        self.alerts = AlertsManager()
        self.historial_parpadeos = collections.deque() 
        self.conteo_estres = 0

        # --- Logging ---
        self.inicio_sesion = time.time() # Registra el timestamp de inicio
        crear_directorio(FOLDER_DATA)

    def calcular_bpm(self):
        ahora = time.time()
        while self.historial_parpadeos and ahora - self.historial_parpadeos[0] > 60:
            self.historial_parpadeos.popleft()
        self.bpm_actual = len(self.historial_parpadeos)
        return self.bpm_actual

    def run(self):
        ultimo_check_segundo = time.time()
        print("EyeGuard con Dlib iniciado. Presiona ESC para salir.")

        while self.cap.isOpened() and self.corriendo:
            success, frame = self.cap.read()
            if not success: break

            ahora = time.time()

            # 1. Procesamiento de Visión (EAR y Estrés Geométrico)
            # El motor dlib ahora nos devuelve el EAR y la 'tensión' de las cejas
            ear, tension = self.engine.procesar_frame(frame)
            
            if ear is not None:
                self.ear_actual = ear
                
                # Lógica de Parpadeo
                if ear < self.EAR_THRESHOLD:
                    self.frames_cerrados += 1
                else:
                    if self.frames_cerrados >= self.CONSEC_FRAMES:
                        self.total_parpadeos += 1
                        self.historial_parpadeos.append(ahora)
                        guardar_log(FOLDER_DATA, self.estado_humano, Evento.PARPADEO.value, self.bpm_actual)
                    self.frames_cerrados = 0

                # Lógica de Estrés (Basado en la cercanía de cejas a ojos)
                # Si la tensión es baja (<7), las cejas están fruncidas o bajas
                if tension < 7:
                    self.estado_humano = EstadoHumano.TENSO_ENFOCADO.value
                else:
                    self.estado_humano = EstadoHumano.RELAJADO.value

            # 2. Gestión de Alertas y Métricas (Cada segundo)
            if ahora - ultimo_check_segundo > 1:
                bpm = self.calcular_bpm()
                self.alerts.alerta_parpadeo(bpm)
                self.alerts.regla_20_20_20()
                
                # Alerta por estrés prolongado
                if self.estado_humano == EstadoHumano.TENSO_ENFOCADO.value:
                    self.conteo_estres += 1
                    if self.conteo_estres >= 10: # 10 segundos bajo tensión
                        self.alerts.forzar_descanso_brillo()
                        guardar_log(FOLDER_DATA, self.estado_humano, Evento.ALERTA_ESTRES.value, "Brillo Reducido")
                        self.conteo_estres = 0
                else:
                    self.conteo_estres = 0
                
                ultimo_check_segundo = ahora

            # 3. Dibujar Interfaz y Mostrar
            self.dibujar_ui(frame)
            cv2.imshow('EyeGuard - Monitor de Bienestar (Dlib)', frame)
            
            if cv2.waitKey(1) & 0xFF == 27: # ESC
                self.corriendo = False

        self.cap.release()
        cv2.destroyAllWindows()
        generar_resumen_sesion(FOLDER_DATA, self.total_parpadeos, self.estado_humano, self.inicio_sesion)

    def dibujar_ui(self, frame):
        # Panel superior informativo
        cv2.rectangle(frame, (10, 10), (330, 150), (0, 0, 0), -1)
        
        # Color dinámico para el BPM
        color_bpm = (0, 255, 0) if self.bpm_actual >= 12 else (0, 0, 255)
        
        cv2.putText(frame, f"BPM (Frecuencia): {self.bpm_actual}", (20, 40), 1, 1.2, color_bpm, 2)
        cv2.putText(frame, f"Estado: {self.estado_humano}", (20, 80), 1, 1.2, (255, 255, 0), 2)
        cv2.putText(frame, f"EAR: {round(self.ear_actual, 2)}", (20, 110), 1, 1, (255, 255, 255), 1)
        cv2.putText(frame, f"Total Parpadeos: {self.total_parpadeos}", (20, 135), 1, 1, (200, 200, 200), 1)

if __name__ == "__main__":
    app = EyeGuardApp()
    app.run()