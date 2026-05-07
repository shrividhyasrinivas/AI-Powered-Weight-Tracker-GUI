import pandas as pd
import numpy as np

# Based on your assets list
food_items = {
    'Veg': ['beans_side', 'breakfast_oatmeal', 'breakfast_pancakes', 'potato_baked', 'salad_green', 'fries_classic', 'condiment_sauce'],
    'Non-Veg': ['burger_fried', 'burger_grilled', 'burrito_meat', 'chicken_fried', 'chicken_grilled', 'chicken_nuggets', 'chicken_tenders', 'chicken_wings', 'pizza_pan', 'pizza_hand_tossed', 'sandwich_club', 'sandwich_wrap', 'taco_soft', 'breakfast_egg_biscuit'],
    'Vegan': ['salad_green', 'beans_side', 'potato_baked', 'coffee_hd', 'juice_milk', 'tea_iced']
}

countries = ['Malaysia', 'Switzerland', 'Florida', 'Los Angeles', 'Wales', 'England', 'New York', 'Scotland']
cities = ['Langkawi', 'Basel', 'Naples', 'Irvine', 'London', 'Manchester', 'Miami', 'Brooklyn']

data = []
for _ in range(1148):
    f_type = np.random.choice(['Veg', 'Non-Veg', 'Vegan'])
    item_base = np.random.choice(food_items[f_type])
    
    # Add nutritional variance
    cals = np.random.randint(150, 850)
    prot = np.random.randint(5, 45) if f_type == 'Non-Veg' else np.random.randint(2, 15)
    fat = np.random.randint(5, 40)
    
    data.append([
        np.random.choice(['McDonalds', 'Burger King', 'Wendys', 'KFC', 'Taco Bell', 'Pizza Hut']),
        np.random.choice(countries),
        np.random.choice(cities),
        item_base.replace('_', ' ').title(), # Readable name
        item_base + ".jpg", # Filename for GUI
        cals, fat, prot, f_type
    ])

df = pd.DataFrame(data, columns=['Company', 'country', 'city', 'Item', 'Image_File', 'Calories', 'Total Fat (g)', 'Protein (g)', 'Food_type'])
df.to_csv('FData.csv', index=False)
print("✅ FoodData.csv generated with 1148 rows and image mappings.")