# Detecção e Reconhecimento Facial com Python

Repositório com experimentos e implementações práticas de detecção e reconhecimento facial em tempo real via webcam, comparando diferentes bibliotecas de visão computacional em Python (**OpenCV**, **DeepFace**, **face_recognition** e **MediaPipe**).

## O que cada arquivo faz

- **`deep_face.py`**: Realiza autenticação facial em tempo real comparando os frames da webcam diretamente com uma imagem de referência usando `DeepFace.verify`. Exibe na tela o status de reconhecimento (verde para reconhecido, vermelho para outra pessoa). Pressione `ESC` para encerrar.
- **`face_recognition_lib.py`**: Faz reconhecimento facial usando codificações (*encodings*) geradas pela biblioteca `face_recognition`. Carrega rostos conhecidos, localiza faces no vídeo, compara com tolerância configurada (`0.5`), desenha a caixa delimitadora com o nome e registra no terminal quando uma pessoa aparece pela primeira vez na sessão. Pressione `q` para encerrar.
- **`media_pipe.py`**: Executa apenas detecção facial (sem identificação de identidade) em tempo real utilizando `MediaPipe Face Detection` (`model_selection=0`, confiança mínima de `0.5`), desenhando a caixa delimitadora e os pontos-chave do rosto no frame. Pressione `ESC` para encerrar.
- **`media_pipe_and_deep_face.py`**: Combina a velocidade de detecção do **MediaPipe** com o reconhecimento do **DeepFace**. Detecta os rostos na webcam, recorta a região da face (*crop*) e compara com todas as imagens (`.jpg` e `.png`) presentes na pasta `cadastro/`. O nome exibido na tela corresponde ao nome do arquivo da imagem reconhecida (ou `Desconhecido`). Pressione `ESC` para encerrar.
- **`teste.py`**: Arquivo de referência/estudo contendo a implementação base da classe `FaceDetection` e do enum `FaceKeyPoint` do MediaPipe (olhos, ponta do nariz, centro da boca e orelhas).

## Tecnologias Utilizadas

- **Linguagem:** Python 3
- **Visão Computacional e Captura de Vídeo:** OpenCV (`opencv-python`)
- **Reconhecimento Facial:** DeepFace (`deepface`) e `face_recognition` (baseado em dlib)
- **Detecção Facial:** MediaPipe (`mediapipe`)
- **Manipulação de Arrays:** NumPy (`numpy`)
