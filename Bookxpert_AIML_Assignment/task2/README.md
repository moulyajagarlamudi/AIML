# Local Recipe Chatbot

This project implements a local LLM-based chatbot that suggests recipes based on ingredients. It includes data generation, fine-tuning, an API backend, and a Streamlit UI.

## File Structure
- `prepare_data.py`: Generates a sample `recipes_dataset.json`.
- `train_model.py`: Fine-tunes the `TinyLlama-1.1B` model on the dataset using LoRA.
- `run_api.py`: FastAPI server that loads the model and exposes a `/generate_recipe` endpoint.
- `chat_ui.py`: Streamlit interface to chat with the bot.
- `requirements.txt`: Python dependencies.

## Setup Instructions

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: Torch installation depends on your hardware (CUDA vs CPU). Visit [pytorch.org](https://pytorch.org/) for specific commands if the default doesn't work.*

2.  **Generate Data**:
    ```bash
    python prepare_data.py
    ```
    This creates `recipes_dataset.json`.

3.  **Fine-Tune Model (Optional but recommended for "Recipe" behavior)**:
    ```bash
    python train_model.py
    ```
    This will download the `TinyLlama` model (approx 2.5GB) and train it. It may take some time. The trained adapter will be saved to `./fine_tuned_recipe_model`.
    *Note: If you skip this, the API will fall back to the base model, which might not follow the recipe format perfectly.*

4.  **Run the System**:
    
    **Option A - Web Interface (HTML/CSS/JS):**
    ```bash
    # Double-click run_web.bat or run:
    cd src
    python run_api.py
    # Then open http://127.0.0.1:8000/static/index.html
    ```
    
    **Option B - Streamlit Interface:**
    ```bash
    # Double-click run_bot.bat or run:
    # Terminal 1
    python run_api.py
    
    # Terminal 2
    streamlit run chat_ui.py
    ```

5.  **Use**:
    - **Web UI**: Open http://127.0.0.1:8000/static/index.html
    - **Streamlit UI**: Open http://localhost:8501
    
    Enter ingredients like "Egg, Onions" and click "Get Recipe".
