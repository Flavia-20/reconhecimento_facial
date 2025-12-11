import cv2
import face_recognition

# ====== 1. CARREGAR ROSTOS CONHECIDOS ======
def carregar_encoding(caminho_imagem):
    img_bgr = cv2.imread(caminho_imagem)
    if img_bgr is None:
        raise FileNotFoundError(f"Não achei o arquivo: {caminho_imagem}")
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    enc = face_recognition.face_encodings(img_rgb)
    if not enc:
        raise ValueError(f"Nenhum rosto detectado em: {caminho_imagem}")
    return enc[0]

rostos_conhecidos = []
nomes_conhecidos = []

encoding_flavia = carregar_encoding("flavia.jpeg")
rostos_conhecidos.append(encoding_flavia)
nomes_conhecidos.append("Flávia")

#imagem_joao = face_recognition.load_image_file("joao.jpg")
#encoding_joao = face_recognition.face_encodings(imagem_joao)[0]
#rostos_conhecidos.append(encoding_joao)
#nomes_conhecidos.append("João")


# ====== 2. ACESSAR A CÂMERA ======
video = cv2.VideoCapture(0)
vistos_anteriormente = set()  # para detectar pessoas novas

print("Pressione 'q' para sair.")

while True:
    ret, frame = video.read()
    if not ret:
        break

    # Converter BGR (OpenCV) -> RGB (face_recognition)
    rgb_frame = frame[:, :, ::-1]

    # Localizar rostos e gerar encodings
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
        # Comparar com rostos conhecidos
        matches = face_recognition.compare_faces(rostos_conhecidos, face_encoding, tolerance=0.5)
        nome = "Desconhecido"

        if True in matches:
            idx = matches.index(True)
            nome = nomes_conhecidos[idx]

        # Detectar nova aparição
        if nome not in vistos_anteriormente:
            print(f"🔔 {nome} apareceu diante da câmera!")
            vistos_anteriormente.add(nome)

        # Desenhar retângulo e nome
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(frame, nome, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    # Mostrar vídeo
    cv2.imshow("Reconhecimento Facial em Tempo Real", frame)

    # Sair com 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
