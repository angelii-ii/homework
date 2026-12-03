import cv2

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier('haarcascade_smile.xml')

img_path = 'image.jpg'
image = cv2.imread(img_path)

grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(grayscale, scaleFactor=1.1, minNeighbors=5)
for (x, y, w, h) in faces:
    cv2.rectangle(image, (x, y), (x + w, y + h), (100, 200, 50), 3)
    roi_gray = grayscale[y:y + h, x:x + w]
    roi_color = image[y:y + h, x:x + w]

    smiles = smile_cascade.detectMultiScale(roi_gray, scaleFactor=1.8, minNeighbors=20)
    if len(smiles) > 0:
        for (sx, sy, sw, sh) in smiles:
                cv2.rectangle(roi_color, (sx, sy), (sx + sw, sy + sh), (0, 255, 0), 2)

cv2.imshow('Smile Detection', image)
cv2.waitKey(0)
cv2.destroyAllWindows()