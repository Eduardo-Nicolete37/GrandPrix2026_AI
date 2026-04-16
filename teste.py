import cv2
import os
from ultralytics import YOLO
from ultralytics.utils.plotting import Annotator, colors

# Carrega modelo YOLO pré treinado - Versão EXTRA LARGE
model = YOLO("yolo26x.pt") 
names = model.names

video_path = r"C:\Users\Eduardo\Documents\Eduardo\GrandPrix2026\TESTE_YOLO\teste_video.mp4"

# Lógica para criar o nome do arquivo com _after
base_name = os.path.splitext(video_path)[0]
output_path = base_name + "_after.avi"

# Abre o arquivo do vídeo
cap = cv2.VideoCapture(video_path)
assert cap.isOpened(), "Error reading video file" # Verifica se foi aberto corretamente

# Obtém propriedades reais do vídeo
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

print(f"Processando {total_frames} frames a {fps} FPS...")

# Taxa de Desfoque
blur_ratio = 50

# Inicializa o objeto para escrever o vídeo de saída
video_writer = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*"XVID"), fps, (w, h))

count = 0

#loop principal
while cap.isOpened():
    sucess, im0 = cap.read() # Lê um frame do vídeo
    if not sucess:
      break #Sai do loop se os frames acabarem

    # Forçamos o processamento de cada frame (conf=0.25)
    results = model.predict(im0, show=False, verbose=False, conf=0.25) 
    
    annotator = Annotator(im0, line_width=2, example=names)

    if results[0].boxes is not None:
        boxes = results[0].boxes.xyxy.cpu().tolist()
        clss = results[0].boxes.cls.cpu().tolist()

        for box, cls in zip(boxes, clss):
            label = names[int(cls)]

            if label == "bottle":
                x1, y1, x2, y2 = map(int, box)
                x1, y1 = max(0, x1), max(0, y1)
                x2, y2 = min(w, x2), min(h, y2)
                
                obj = im0[y1:y2, x1:x2]
                
                if obj.shape[0] > 0 and obj.shape[1] > 0:
                    blur_obj = cv2.blur(obj, (blur_ratio, blur_ratio))
                    im0[y1:y2, x1:x2] = blur_obj
            
            # Desenha a caixa delimitadora e o rótulo na imagem
            annotator.box_label(box, color=colors(int(cls), True), label=label)

    # Escreve o frame processado no vídeo de saída (Obrigatório para não perder tempo)
    video_writer.write(im0)
    
    count += 1
    if count % 10 == 0:
        print(f"Progresso: {count}/{total_frames} frames processados...")

# Libera os recursos de forma segura
print("Finalizando e salvando arquivo...")
cap.release()
video_writer.release()
cv2.destroyAllWindows()
print(f"Sucesso! Vídeo salvo em: {output_path}")