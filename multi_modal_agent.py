from image_emotion_analysis import analyze_image_emotion
from audio_emotion_analysis import analyze_audio_emotion
from text_emotion_analysis import analyze_text_emotion

class MultiModalAgent:
    def __init__(self, image_path, audio_path, text):
        self.image_path = image_path
        self.audio_path = audio_path
        self.text = text

    def get_image_emotion(self):
        return analyze_image_emotion(self.image_path)

    def get_audio_emotion(self):
        return analyze_audio_emotion(self.audio_path)

    def get_text_emotion(self):
        return analyze_text_emotion(self.text)

    def get_final_emotion(self):
        image_emotion = self.get_image_emotion()
        audio_emotion = self.get_audio_emotion()
        text_emotion = self.get_text_emotion()

        # 基于权重进行决策
        emotions = [image_emotion, audio_emotion, text_emotion]
        return max(set(emotions), key=emotions.count)  # 投票法
