# Flask app
from text_to_speech.exception import TTSException
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS, cross_origin
from text_to_speech.components.get_accent import get_accent_tld, get_accent_message
from text_to_speech.components.textTospeech import TTSapplication
import sys

app = Flask(__name__)
CORS(app)

# Home page
@app.route('/')
@cross_origin()
def home():
    try:
        accent_list = get_accent_message()
        return render_template('index.html', accent_list = accent_list)
    except Exception as e:
        raise TTSException(e, sys)
    
    
# Final/Predict page
@app.route('/predict', methods = ['POST'])
@cross_origin()
def predict():
    try:
        if request.method == 'POST':
            data = request.json['data']
            accent_input = request.json['accent']
            accent = get_accent_tld(accent_input)
            print(accent)
            
            result = TTSapplication().text2speech(data, accent)
            return jsonify({'data' : result})
    except Exception as e:
        raise TTSException(e,sys)
    
if __name__ == "__main__":
    app.run(host = '127.0.0.1', port = 5000, debug = True)