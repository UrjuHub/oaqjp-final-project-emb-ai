import json
import requests

def find_dominant(scores, names):
    if len(names) == 1:
        return names[0]
    best = find_dominant(scores, names[1:])
    if scores[names[0]] > scores[best]:
        return names[0]
    return best

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=input_json, headers=headers)
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    response_dict = json.loads(response.text)
    scores = response_dict['emotionPredictions'][0]['emotion']
    dominant = find_dominant(scores, list(scores))
    return {
        'anger': scores['anger'],
        'disgust': scores['disgust'],
        'fear': scores['fear'],
        'joy': scores['joy'],
        'sadness': scores['sadness'],
        'dominant_emotion': dominant
    }