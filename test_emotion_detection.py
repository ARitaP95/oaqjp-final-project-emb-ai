from EmotionDetection import emotion_detector

# Lista de testes: cada tuplo é (texto, emoção dominante esperada)
test_cases = [
    ("I am glad this happened", "joy"),
    ("I am really mad about this", "anger"),
    ("I feel disgusted just hearing about this", "disgust"),
    ("I am so sad about this", "sadness"),
    ("I am really afraid that this will happen", "fear")
]

# Rodar os testes
for text, expected_emotion in test_cases:
    result = emotion_detector(text)
    dominant = result['dominant_emotion']
    if dominant == expected_emotion:
        print(f"PASS: '{text}' -> {dominant}")
    else:
        print(f"FAIL: '{text}' -> {dominant}, esperado: {expected_emotion}")

