from deepface import DeepFace

def analyze_image_emotion(image_path):
    result = DeepFace.analyze(image_path, actions=['emotion'])
    return result[0]['dominant_emotion']
