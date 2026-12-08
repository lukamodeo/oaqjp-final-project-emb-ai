'''
Server Flask module
'''
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

#Initiate the flask app
app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def em_detector():
    '''
    Emotion detector route
    '''
    text_to_analyze = request.args.get('textToAnalyze')
    result = emotion_detector(text_to_analyze)

    dominant = result["dominant_emotion"]

    if dominant:
        emotions = ", ".join(
            f"'{k}': {v}"
            for k, v in result.items()
            if k != "dominant_emotion"
        )

        response = (
            f"For the given statement, the system response is {emotions}. "
            f"The dominant emotion is <b>{dominant}</b>."
        )
    else:
        response = "<b>Invalid text! Please try again!</b>"

    # Return a formatted string
    return response


@app.route("/")
def render_index_page():
    '''
    Default route
    '''
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
