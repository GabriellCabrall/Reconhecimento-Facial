import cv2
import face_recognition
import database
import numpy as np

def capture_and_encode():
    """
    Abre a webcam, captura um rosto e retorna o nome e codificação
    """
    name = input('Digite o nome da pessoa:')
    if not name:
        print('Nome não pode ser vazio')
        return None, None
    
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        print('Não foi possível abrir a sua webcam')
        print('Verifique se ela está conectada ou sendo usada por outro app.')
        return None, None
    
    print('/Iniciando câmera. Olhe para a câmera...')
    print(">>> Pressione 'c' para capturar a imagem (tente não se mover).")
    print("Pression 'q' para interromper a qualquer momento")

    face_encoding = None

    while True:
        # Captura frame por frame
        ret, frame = video_capture.read()
        if not ret:
            print('Falha ao capturar imagem.')
            break

        # mostra o vídeo
        cv2.imshow("Video - Cadastro (Pressione 'c' para capturar)", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'): # Sai com q
            break

        if key == ord('c'): # Captura com c
            print('Capturando imagem...')
            # Converte a imagem de BGR (OpenCV) para RGB (face_recognition)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Encontra os rostos
            face_locations = face_recognition.face_locations(rgb_frame)

            # Pega a codificação (encoding)
            encodings = face_recognition.face_encodings(rgb_frame, face_locations)

            if len(encodings) == 1:
                # Pega a primeira (e única) codificação
                face_encoding = encodings[0]
                print(f"Rosto de {name} capturado com sucesso.")
                break
            elif len(encodings) > 1:
                print("ERRO: Mais de um rosto detectado. Tente novamente.")
            else:
                print("ERRO: Nenhum rosto detectado. Tente novamente.")

    # Libera a câmera e fecha janelas
    video_capture.release()
    cv2.destroyAllWindows()
    
    # Pequeno delay para garantir que a janela fechou
    cv2.waitKey(1) 

    if face_encoding is not None:
        # A codificação é um array numpy. Convertemos para lista para salvar no DB.
        return name, face_encoding.tolist()
    else:
        return None, None
    
if __name__ == '__main__':
    # 1. Captura o rosto
    name, encoding_list = capture_and_encode()
    
    # 2. Salva no DB
    if name and encoding_list:
        print("Salvando no banco de dados...")
        if database.add_known_face(name, encoding_list):
            print("Cadastro concluído com sucesso.")
        else:
            print("Falha ao salvar no banco de dados.")
    else:
        print("Cadastro cancelado.")