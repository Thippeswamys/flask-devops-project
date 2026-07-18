from flask import Flask, jsonify
from app.config import Config
from app.logger import logger

app = Flask(__name__)

@app.route("/")
def home():
    logger.info("Home endpoint accessed")
    return jsonify({
        "message": Config.APP_NAME
    })

@app.route("/health")
def health():
    logger.info("Health endpoint accessed")
    return jsonify({
        "status": "UP"
    })

@app.route("/version")
def version():
    logger.info("version endpoint accessed")
    return jsonify({
        "version": Config.APP_VERSION,
	"environment": Config.ENVIRONMENT
    })

if __name__ == "__main__":

    logger.info("Starting the flask application,,,")
    app.run(host=Config.HOST, port=Config.PORT)
