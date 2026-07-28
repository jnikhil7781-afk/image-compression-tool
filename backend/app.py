from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from PIL import Image
import io
import base64

app = Flask(__name__)
CORS(app)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "message": "Server is running"})

@app.route('/api/compress', methods=['POST'])
def compress():
    try:
        file = request.files['image']
        quality = int(request.form.get('quality', 80))
        img = Image.open(file)
        
        # Convert to RGB if necessary (for PNG/RGBA to JPEG)
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        output = io.BytesIO()
        img.save(output, format="JPEG", quality=quality)
        output.seek(0)
        
        encoded_string = base64.b64encode(output.read()).decode('utf-8')
        return jsonify({
            "image_data": f"data:image/jpeg;base64,{encoded_string}",
            "mime_type": "image/jpeg"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
