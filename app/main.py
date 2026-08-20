from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
def home():
    return {
        "message" : "Hello Everyone"
    }


@app.get("/health")
def health_check():
    return{
        "message":"success -- everything is working fine you can proceed to your DEVELOPMENT"
    }


@app.get("/models")
def get_models():
    return {
        "models": [
            "gemini",
            "mistral"
        ]
    }