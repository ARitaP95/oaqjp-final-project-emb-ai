"""
server.py
A Flask web application to detect emotions from text using Watson NLP.
"""

from flask import Flask, request, jsonify
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/emotionDetector", methods=["POST"])
def detect_emotion():
    """
    Detects the dominant emotion in a given text using the emotion_detector function.

    Returns:
        JSON response containing the formatted emotion scores and dominant emotion,
        or an error message if the input text is invalid.
    """
    data = request.get_json()
    text_to_analyze = data.get("text", "")
    result = emotion_detector(text_to_analyze)

    if result["dominant_emotion"] is None:
        return jsonify({"response": "Invalid text! Please try again!"})

    formatted_response = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']}, "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return jsonify({"response": formatted_response})


def main():
    """
    Runs the Flask app on localhost port 5000.
    """
    app.run(host="0.0.0.0", port=5000, debug=True)


if __name__ == "__main__":
    main()
