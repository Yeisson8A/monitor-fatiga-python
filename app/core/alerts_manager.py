import time
from plyer import notification
import screen_brightness_control as sbc

class AlertsManager:
    def __init__(self):
        self.ultimo_aviso_parpadeo = 0
        self.ultimo_aviso_202020 = time.time()
        self.conteo_emocion_negativa = 0
        
    # Si los parpadeos por minuto son bajos (< 10).
    def alerta_parpadeo(self, bpm):
        ahora = time.time()
        if bpm < 10 and (ahora - self.ultimo_aviso_parpadeo > 60): # Evitar spam
            notification.notify(
                title="Ojos Secos Detectados",
                message=f"Solo has parpadeado {bpm} veces en el último minuto. ¡Parpadea un poco!",
                app_name="EyeGuard",
                timeout=5
            )
            self.ultimo_aviso_parpadeo = ahora

    # Recordatorio cada 20 minutos.
    def regla_20_20_20(self):
        ahora = time.time()
        if ahora - self.ultimo_aviso_202020 > 1200: # 20 minutos
            notification.notify(
                title="Pausa 20-20-20",
                message="Mira algo a 6 metros durante 20 segundos para relajar la vista.",
                timeout=10
            )
            self.ultimo_aviso_202020 = ahora

    # Acción física: reduce el brillo si hay fatiga extrema o estrés.
    def forzar_descanso_brillo(self):
        try:
            brillo_actual = sbc.get_brightness()[0]
            sbc.set_brightness(20) # Baja el brillo drásticamente
            notification.notify(title="Fatiga Detectada", message="Reduciendo brillo para proteger tus ojos.")
            time.sleep(5)
            sbc.set_brightness(brillo_actual)
        except Exception as e:
            print(f"No se pudo ajustar el brillo: {e}")