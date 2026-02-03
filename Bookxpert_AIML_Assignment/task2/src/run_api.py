from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel, PeftConfig
import uvicorn
import os

app = FastAPI(title="Recipe Chatbot API")

# Add CORS middleware to allow HTML frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint - redirect to index.html
@app.get("/")
async def root():
    return RedirectResponse(url="/index.html")

# Setup Model Paths
BASE_MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
ADAPTER_PATH = "./fine_tuned_recipe_model"

class QueryRequest(BaseModel):
    ingredients: str

# Global model variables
model = None
tokenizer = None

def load_model():
    global model, tokenizer
    print("Loading model for Inference...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    
    try:
        tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_NAME)
        
        # Load base model
        base_model = AutoModelForCausalLM.from_pretrained(BASE_MODEL_NAME).to(device)
        
        if os.path.exists(ADAPTER_PATH):
            print("Found fine-tuned adapter. Loading...")
            model = PeftModel.from_pretrained(base_model, ADAPTER_PATH)
        else:
            print("Fine-tuned adapter not found. Using base model only.")
            model = base_model
            
        model.eval()
        print("Model loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")
        # Fallback for code verification if model download fails (not ideal but safe)
        model = None

@app.on_event("startup")
async def startup_event():
    load_model()

@app.post("/generate_recipe")
async def generate_recipe(request: QueryRequest):
    if model is None:
        raise HTTPException(status_code=503, detail="Model is not loaded.")
        
    prompt = f"User: Suggest a recipe based on the following ingredients. Ingredients: {request.ingredients}\nAssistant:"
    
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    
    with torch.no_grad():
        outputs = model.generate(
            **inputs, 
            max_new_tokens=100, 
            do_sample=True, 
            temperature=0.7
        )
        
    response_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Simple post-processing to extract just the part we want
    # We strip the prompt part if possible, or just return the whole interaction
    return {"response": response_text}

# Serve static files
from fastapi.responses import FileResponse

@app.get("/index.html")
async def serve_index():
    return FileResponse("index.html")

@app.get("/style.css")
async def serve_css():
    return FileResponse("style.css")

@app.get("/script.js")
async def serve_js():
    return FileResponse("script.js")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
