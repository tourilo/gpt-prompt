import os
import prompt_handling
from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/ask-gpt", methods=["POST"])
def api_ask():
    try:
        data = request.get_json(force=True, silent=False) or {}
        prompt = (data.get("prompt") or "").strip()
        model = data.get("model", "o3")

        if not prompt:
            return jsonify({"error": "prompt is required"}), 400

        text = prompt_handling.ask_gpt(prompt, model=model)
        return jsonify(text), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


#
# @app.route("/destination-images", methods=["POST"])
# def api_destination_images():
#     """
#     JSON body:
#     {
#       "destination": "Bangkok, Thailand",
#       "n": 5,                        # optional (default 5 → 1 main + 4 others)
#       "size": "1024x1024",           # optional
#       "style": "cinematic, ...",     # optional
#       "response_format": "b64"       # or "url"
#     }
#     """
#     try:
#         data = request.get_json(force=True, silent=False) or {}
#         destination = (data.get("destination") or "").strip()
#         if not destination:
#             return jsonify({"error": "destination is required"}), 400
#
#         n = int(data.get("n", 5))
#         size = data.get("size", "1024x1024")
#         style = data.get("style", "cinematic, high detail, travel poster, vibrant colors")
#         response_format = data.get("response_format", "b64").lower()
#         if response_format not in {"b64", "url"}:
#             return jsonify({"error": "response_format must be 'b64' or 'url'"}), 400
#
#         images = generate_destination_images(
#             destination=destination,
#             n=n,
#             size=size,
#             style=style,
#             response_format=response_format,
#         )
#         return jsonify(images), 200
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.getenv('FLASK_RUN_PORT', 5000))
    app.run(debug=os.getenv('FLASK_ENV') == 'development', port=port)
