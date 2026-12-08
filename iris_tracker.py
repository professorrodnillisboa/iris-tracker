import cv2
import mediapipe as mp
import serial

# Inicialização do MediaPipe Iris
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

def main():
    cap = cv2.VideoCapture(0)
    while cap.is_open():
        success, frame = cap.read()
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)

        if results.multi_face_landmarks:
            mesh = results.multi_face_landmarks[0]
            iris_center = mesh.landmark[468] # Centro da íris

            # Lógica de decisão baseada em coordenadas normalizadas...
            if iris_center.x < 0.45: send_cmd('L')
            elif iris_center.x > 0.55: send_cmd('R')

        cv2.imshow('Iris Tracker', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break
