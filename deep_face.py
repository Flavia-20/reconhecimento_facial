import cv2
from deepface import DeepFace

# Foto de referência (seu "cadastro")
foto_flavia = "flavia.jpeg"   # coloque aqui o caminho da sua foto

# Inicia a câmera
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    try:
        # compara o frame da câmera com a foto de referência
        result = DeepFace.verify(img1_path = frame, img2_path = foto_flavia, enforce_detection=False)

        if result["verified"]:
            texto = "Flavia reconhecida"
            cor = (0, 255, 0)  # verde
        else:
            texto = "Outra pessoa ❌"
            cor = (0, 0, 255)  # vermelho

        # mostra o texto na tela
        cv2.putText(frame, texto, (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, cor, 2)

    except Exception as e:
        print("Erro:", e)

    cv2.imshow("Autenticacao Facial - DeepFace", frame)

    # Pressione ESC para sair
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
