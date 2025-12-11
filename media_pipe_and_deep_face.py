import cv2
import mediapipe as mp
import os
from deepface import DeepFace

# Caminho das imagens cadastradas
cadastro_path = "cadastro"

# Pega os nomes cadastrados
cadastros = [os.path.join(cadastro_path, f) for f in os.listdir(cadastro_path) if f.endswith((".jpg", ".png"))]

mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.6) as face_detection:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_detection.process(rgb)

        if results.detections:
            for detection in results.detections:
                # pega a caixa delimitadora do rosto
                bboxC = detection.location_data.relative_bounding_box
                h, w, _ = frame.shape
                x, y, w_box, h_box = int(bboxC.xmin * w), int(bboxC.ymin * h), int(bboxC.width * w), int(bboxC.height * h)

                # recorta o rosto
                face_crop = frame[y:y+h_box, x:x+w_box]

                pessoa_reconhecida = "Desconhecido"

                try:
                    # verifica contra cada cadastro
                    for pessoa in cadastros:
                        result = DeepFace.verify(img1_path=face_crop, img2_path=pessoa, enforce_detection=False)
                        if result["verified"]:
                            pessoa_reconhecida = os.path.splitext(os.path.basename(pessoa))[0]  # nome do arquivo
                            break
                except:
                    pass

                # desenha a caixa e o nome
                cv2.rectangle(frame, (x, y), (x + w_box, y + h_box), (0, 255, 0), 2)
                cv2.putText(frame, pessoa_reconhecida, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow("Reconhecimento Facial - MediaPipe + DeepFace", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC para sair
            break

cap.release()
cv2.destroyAllWindows()
