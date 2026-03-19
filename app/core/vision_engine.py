import cv2
import face_recognition
import numpy as np
from scipy.spatial import distance as dist

class VisionEngine:
    def __init__(self):
        # Con dlib/face_recognition no necesitamos índices manuales constantes, 
        # la librería nos entrega diccionarios con los nombres de las partes del rostro.
        pass

    def calcular_ear(self, eye_points):
        """Calcula el Eye Aspect Ratio (EAR) usando puntos de dlib."""
        # eye_points viene como una lista de tuplas (x, y)
        # Distancias verticales
        v1 = dist.euclidean(eye_points[1], eye_points[5])
        v2 = dist.euclidean(eye_points[2], eye_points[4])
        # Distancia horizontal
        h = dist.euclidean(eye_points[0], eye_points[3])
        return (v1 + v2) / (2.0 * h)

    def procesar_frame(self, frame):
        """
        Analiza el frame y devuelve (EAR_promedio, Tension_cejas).
        Utiliza reescalado interno para mejorar los FPS.
        """
        # 1. Redimensionar para velocidad (Dlib es pesado en resolución completa)
        small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
        # 2. Localizar Landmarks
        # 'hog' es más rápido que 'cnn' para tiempo real en CPU
        face_landmarks_list = face_recognition.face_landmarks(rgb_small_frame)
        
        if face_landmarks_list:
            landmarks = face_landmarks_list[0]
            
            # --- CÁLCULO DE PARPADEO (EAR) ---
            ear_izq = self.calcular_ear(landmarks['left_eye'])
            ear_der = self.calcular_ear(landmarks['right_eye'])
            ear_promedio = (ear_izq + ear_der) / 2.0
            
            # --- CÁLCULO DE TENSIÓN (SUSTITUTO DE EMOCIÓN) ---
            # Medimos qué tan cerca están las cejas de los ojos. 
            # Un valor bajo indica cejas fruncidas o mirada tensa.
            punto_ojo = np.mean(landmarks['left_eye'], axis=0)[1]
            punto_ceja = np.mean(landmarks['left_eyebrow'], axis=0)[1]
            
            # La tensión es la distancia vertical absoluta
            tension = abs(punto_ojo - punto_ceja)
            
            return ear_promedio, tension
            
        return None, None