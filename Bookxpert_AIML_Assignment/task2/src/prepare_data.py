import json
import random

def generate_dataset():
    # A small set of templates to create synthetic data
    recipes = [
        {
            "ingredients": "Egg, Onions",
            "recipe": "Omelette: \n1. Chop onions. \n2. Whisk eggs with salt and pepper. \n3. Heat pan with oil, saute onions. \n4. Pour eggs, cook until firm. serve hot."
        },
        {
            "ingredients": "Chicken, Rice, Spices",
            "recipe": "Chicken Biryani: \n1. Marinate chicken with spices. \n2. Cook rice separately. \n3. Layer chicken and rice. \n4. Steam (dum) for 20 mins."
        },
        {
            "ingredients": "Tomato, Pasta, Garlic",
            "recipe": "Tomato Pasta: \n1. Boil pasta. \n2. Sauté garlic in olive oil. \n3. Add chopped tomatoes and simmer. \n4. Mix pasta with sauce."
        },
        {
            "ingredients": "Bread, Cheese, Butter",
            "recipe": "Grilled Cheese: \n1. Butter bread slices. \n2. Place cheese between slices. \n3. Grill on pan until golden brown."
        },
        {
            "ingredients": "Milk, Sugar, Tea Powder",
            "recipe": "Masala Chai: \n1. Boil water with tea powder. \n2. Add milk and sugar. \n3. Boil again and strain."
        }
    ]
    
    dataset = []
    
    # Generate some variations
    for r in recipes:
        dataset.append({
            "instruction": "Suggest a recipe based on the following ingredients.",
            "input": r["ingredients"],
            "output": r["recipe"]
        })
        
    # Write to json
    with open('recipes_dataset.json', 'w') as f:
        json.dump(dataset, f, indent=2)
    
    print("recipes_dataset.json created with sample data.")

if __name__ == "__main__":
    generate_dataset()
