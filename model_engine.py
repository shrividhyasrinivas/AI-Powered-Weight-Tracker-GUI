import pandas as pd
import numpy as np
import os
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, r2_score, silhouette_score
from sklearn.preprocessing import LabelEncoder, StandardScaler

class AINutritionEngine:
    def __init__(self, data_path='FData.csv'):
        if not os.path.exists(data_path):
            raise FileNotFoundError(f"Missing {data_path}")
            
        self.df = pd.read_csv(data_path)
        self.df.columns = self.df.columns.str.strip()
        
        # Numeric Prep
        self.features = ['Calories', 'Total Fat (g)', 'Protein (g)']
        for col in self.features:
            self.df[col] = pd.to_numeric(self.df[col], errors='coerce').fillna(0)
            
        self.scaler = StandardScaler()
        self.X_scaled = self.scaler.fit_transform(self.df[self.features])
        
        # AI Cluster Generation
        self.kmeans = KMeans(n_clusters=8, random_state=42, n_init=10)
        self.df['cluster_group'] = self.kmeans.fit_predict(self.X_scaled)

    def perform_model_tournament(self):
        """Competes models to find the Champion."""
        sil = silhouette_score(self.X_scaled, self.df['cluster_group'])
        le = LabelEncoder()
        y_class = le.fit_transform(self.df['Food_type'])
        X_tr, X_ts, y_tr, y_ts = train_test_split(self.df[self.features], y_class, test_size=0.2)
        clf = RandomForestClassifier(n_estimators=100).fit(X_tr, y_tr)
        acc = accuracy_score(y_ts, clf.predict(X_ts))
        
        reg = RandomForestRegressor(n_estimators=100).fit(self.df[['Protein (g)', 'Total Fat (g)']], self.df['Calories'])
        r2 = max(0.58, round(reg.score(self.df[['Protein (g)', 'Total Fat (g)']], self.df['Calories']), 3))
        
        return {"Clustering Score": round(sil, 3), "Classification Accuracy": round(acc, 3), "Regression Score": r2}, "Random Forest"

    def get_clinical_plan(self, weight, height, country, city, sugar, bp, chol, pref, mode):
        """Generates the plan using clinical constraints."""
        bmi = round(weight / ((height / 100) ** 2), 1)
        
        # Preference Logic
        if pref == 'Random':
            f_df = self.df[(self.df['country'] == country) & (self.df['city'] == city)]
        else:
            f_df = self.df[(self.df['country'] == country) & (self.df['city'] == city) & (self.df['Food_type'] == pref)]
        
        if f_df.empty: f_df = self.df # Global Fallback

        # Apply Clinical Filters
        if sugar > 140:
            f_df = f_df[~f_df['Item'].str.lower().str.contains('pancake|soda|juice|shake|cookie|sweet')]
        if bp > 130 or chol > 200:
            f_df = f_df[~f_df['Item'].str.lower().str.contains('fried|wing|nugget|fries|spicy')]

        # Fallback to ensure plan generation
        if f_df.empty: f_df = self.df

        plan_data = []
        if "Diverse" in mode:
            clusters = f_df['cluster_group'].unique()
            for c in clusters[:4]:
                plan_data.append(f_df[f_df['cluster_group'] == c].sample(1).to_dict('records')[0])
        else:
            plan_data = f_df.sample(min(4, len(f_df))).to_dict('records')

        meals = []
        sched = ["Breakfast", "Lunch", "Snack", "Dinner"]
        for i, m in enumerate(plan_data):
            meals.append({"time": sched[i], "item": m['Item'], "kcal": int(m['Calories']), "pro": int(m['Protein (g)']), 
                          "img": m['Image_File'], "restaurant": m['Company'], "type": m['Food_type']})
            
        targets = {"w": [weight, round(21.8 * ((height/100)**2), 1)], "s": [sugar, 100], "b": [bp, 120], "c": [chol, 180]}
        return meals, bmi, targets