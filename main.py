import cv2
import face_recognition
import numpy as np
import database 

FRAMES_PARA_PROCESSAR = 10

def run_recognition():
    print("Carregando rostos conhecidos do banco de dados...")
    known_face_encodings_db, known_face_names = database.get_all_known_faces()
    
    if not known_face_encodings_db:
        print("Nenhum rosto cadastrado no banco de dados. Execute register.py primeiro.")
        return

    known_face_encodings = [np.array(enc) for enc in known_face_encodings_db]

    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        print("Erro: Não foi possível abrir a webcam.")
        return
        
    print("\nIniciando reconhecimento... Pressione 'q' para sair.")

    face_locations = []
    face_names = []
    frame_counter = 0

    while True:
        ret, frame = video_capture.read()
        if not ret:
            print("Falha ao capturar frame.")
            break
        
        if frame_counter % FRAMES_PARA_PROCESSAR == 0:
            small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

            face_locations = face_recognition.face_locations(rgb_small_frame)
            face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

            face_names = []
            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.6)
                name = "Desconhecido"

                face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
                best_match_index = np.argmin(face_distances) 
                
                if matches[best_match_index]:
                    name = known_face_names[best_match_index]

                face_names.append(name)
        
        frame_counter += 1

        for (top, right, bottom, left), name in zip(face_locations, face_names):
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            color = (0, 255, 0) if name != "Desconhecido" else (0, 0, 255)
            
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

            cv2.rectangle(frame, (left, bottom - 25), (right, bottom), color, cv2.FILLED)
            font = cv2.FONT_HERSHEY_DUPLEX
            cv2.putText(frame, name, (left + 6, bottom - 8), font, 0.8, (255, 255, 255), 1)

        cv2.imshow("Video - Reconhecimento Facial (Pressione 'q' para sair)", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()
    cv2.waitKey(1)

if __name__ == '__main__':
    run_recognition()