import cv2
import mediapipe as mp
import numpy as np

# A partir da v0.10, a API principal é acessada via 'tasks'
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# --- PASSO 1: DEFININDO NOSSAS PRÓPRIAS CONSTANTES ---

# Esta é a lista de conexões que o 'mp.solutions.hands.HAND_CONNECTIONS' continha.
# Nós a definimos manualmente para não depender do módulo 'solutions'.
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),  # Polegar
    (0, 5), (5, 6), (6, 7), (7, 8),  # Indicador
    (5, 9), (9, 10), (10, 11), (11, 12), # Médio
    (9, 13), (13, 14), (14, 15), (15, 16), # Anelar
    (0, 17), (17, 18), (18, 19), (19, 20)  # Mínimo
]

# --- PASSO 2: NOSSA PRÓPRIA FUNÇÃO DE DESENHO ---

def draw_landmarks_on_image(rgb_image, detection_result):
    """
    Esta função desenha os landmarks e as conexões na imagem.
    Nós a criamos para substituir o 'mp.solutions.drawing_utils'.
    """
    if not detection_result.hand_landmarks:
        return rgb_image

    annotated_image = np.copy(rgb_image)
    image_height, image_width, _ = annotated_image.shape

    # Loop através de cada mão detectada
    for hand_landmarks in detection_result.hand_landmarks:
        # Desenhando os pontos (landmarks)
        for landmark in hand_landmarks:
            x = int(landmark.x * image_width)
            y = int(landmark.y * image_height)
            cv2.circle(annotated_image, (x, y), 5, (0, 255, 0), -1) # Desenha um círculo verde

        # Desenhando as conexões
        for connection in HAND_CONNECTIONS:
            start_idx = connection[0]
            end_idx = connection[1]
            start_point = hand_landmarks[start_idx]
            end_point = hand_landmarks[end_idx]
            
            cv2.line(annotated_image,
                     (int(start_point.x * image_width), int(start_point.y * image_height)),
                     (int(end_point.x * image_width), int(end_point.y * image_height)),
                     (255, 255, 255), 2) # Desenha uma linha branca
                     
    return annotated_image

# --- PASSO 3: CONFIGURAÇÃO DO DETECTOR (API MODERNA) ---

model_path = 'hand_landmarker.task'
BaseOptions = python.BaseOptions
HandLandmarker = vision.HandLandmarker
HandLandmarkerOptions = vision.HandLandmarkerOptions
VisionRunningMode = vision.RunningMode

# Usaremos o modo IMAGEM para um fluxo síncrono e mais simples de depurar
options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.IMAGE,
    num_hands=2)

# --- PASSO 4: LOOP PRINCIPAL ---

with HandLandmarker.create_from_options(options) as landmarker:
    cap = cv2.VideoCapture(0)

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("Ignorando frame vazio da câmera.")
            break
        
        frame = cv2.flip(frame, 1)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
        # A mágica acontece aqui, de forma síncrona
        detection_result = landmarker.detect(mp_image)

        # Usamos nossa própria função para desenhar o resultado
        annotated_image = draw_landmarks_on_image(frame, detection_result)

        cv2.imshow('GestureTrack - Pressione ESC para sair', annotated_image)

        if cv2.waitKey(5) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()