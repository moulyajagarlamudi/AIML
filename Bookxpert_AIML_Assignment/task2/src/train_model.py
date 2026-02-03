import os
import json
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments, Trainer, DataCollatorForLanguageModeling
from peft import LoraConfig, get_peft_model, TaskType
from datasets import Dataset

# Configuration
MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0" # Small model for local use
OUTPUT_DIR = "./fine_tuned_recipe_model"
DATA_FILE = "recipes_dataset.json"

def train():
    print(f"Loading model: {MODEL_NAME}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    tokenizer.pad_token = tokenizer.eos_token

    # Load Base Model
    # Note: For real local training on GPU, use device_map="auto" and load_in_8bit=True (requires bitsandbytes)
    # For compatibility/CPU demo, we run standard fp32 or bf16 if supported.
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME).to(device)

    # Prepare Data
    print("Loading data...")
    with open(DATA_FILE, 'r') as f:
        data = json.load(f)
    
    # Format data for causal LM (Instruction format)
    processed_data = []
    for item in data:
        text = f"User: {item['instruction']} Ingredients: {item['input']}\nAssistant: {item['output']}"
        processed_data.append({"text": text})
        
    ds = Dataset.from_list(processed_data)
    
    def tokenize_function(examples):
        return tokenizer(examples["text"], padding="max_length", truncation=True, max_length=128)
        
    tokenized_ds = ds.map(tokenize_function, batched=True)

    # LoRA Configuration (Parameter Efficient Fine Tuning)
    peft_config = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        inference_mode=False,
        r=8,
        lora_alpha=32,
        lora_dropout=0.1
    )
    
    model = get_peft_model(model, peft_config)
    model.print_trainable_parameters()

    # Training Arguments
    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        per_device_train_batch_size=1,
        num_train_epochs=3, # Low for demo speed
        learning_rate=2e-4,
        logging_steps=1,
        save_strategy="epoch",
        use_cpu=not torch.cuda.is_available()
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_ds,
        data_collator=DataCollatorForLanguageModeling(tokenizer, mlm=False),
    )

    print("Starting training...")
    trainer.train()
    
    print("Saving model...")
    model.save_pretrained(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print("Training complete. Model saved to", OUTPUT_DIR)

if __name__ == "__main__":
    if not os.path.exists(DATA_FILE):
        print(f"Error: {DATA_FILE} not found. Run prepare_data.py first.")
    else:
        train()
