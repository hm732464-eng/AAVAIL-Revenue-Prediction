from flask import Flask, request, jsonify
import time
from model import predict

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def get_prediction():
    # تسجيل زمن التشغيل (Runtime) ضروري للتقييم
    start_time = time.time()
    input_data = request.json # يجب أن يحتوي على Country و Date
    
    prediction = predict(input_data)
    
    runtime = time.time() - start_time
    # تسجيل البيانات (Logging) يشمل الوقت والتاريخ
    return jsonify({
        'prediction': prediction.tolist(),
        'runtime': f"{runtime:.4f} seconds"
    })

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)