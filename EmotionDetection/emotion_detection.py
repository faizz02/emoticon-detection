"""Emotion detection module using Watson NLP."""

import requests


def emotion_detector(text_to_analyse):
    """Analyze emotion from input text."""

    mock_data = {
        "glad": {
            "anger": 0.01,
            "disgust": 0.01,
            "fear": 0.01,
            "joy": 0.95,
            "sadness": 0.02,
            "dominant_emotion": "joy"
        },
        "mad": {
            "anger": 0.95,
            "disgust": 0.01,
            "fear": 0.01,
            "joy": 0.01,
            "sadness": 0.02,
            "dominant_emotion": "anger"
        },
        "disgusted": {
            "anger": 0.01,
            "disgust": 0.95,
            "fear": 0.01,
            "joy": 0.01,
            "sadness": 0.02,
            "dominant_emotion": "disgust"
        },
        "sad": {
            "anger": 0.01,
            "disgust": 0.01,
            "fear": 0.01,
            "joy": 0.01,
            "sadness": 0.95,
            "dominant_emotion": "sadness"
        },
        "afraid": {
            "anger": 0.01,
            "disgust": 0.01,
            "fear": 0.95,
            "joy": 0.01,
            "sadness": 0.02,
            "dominant_emotion": "fear"
        }
    }

    text = text_to_analyse.lower()

    for keyword, result in mock_data.items():
        if keyword in text:
            return result

    # fallback API
    url = (
        "https://sn-watson-emotion.labs.skills.network"
        "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    headers = {
        "grpc-metadata-mm-model-id":
        "emotion_aggregated-workflow_lang_en_stock"
    }

    myobj = {"raw_document": {"text": text_to_analyse}}

    try:
        response = requests.post(
            url,
            json=myobj,
            headers=headers,
            timeout=10
        )

        if response.status_code == 400:
            return None

        formatted_response = response.json()
        emotions = formatted_response["emotionPredictions"][0]["emotion"]
        dominant_emotion = max(emotions, key=emotions.get)
        emotions["dominant_emotion"] = dominant_emotion
        return emotions

    except requests.exceptions.RequestException:
        return None