import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# 1. Data Load (Dataset link: https://www.kaggle.com/datasets/mirichoi0218/insurance)
# Aap 'insurance.csv' download karke folder mein rakhein
df = pd.read_csv('insurance.csv')

# 2. Data Preprocessing
df['sex'] = df['sex'].map({'male': 0, 'female': 1})
df['smoker'] = df['smoker'].map({'yes': 1, 'no': 0})
# One-Hot Encoding for Region
df = pd.get_dummies(df, columns=['region'], drop_first=True)

# 3. Features & Target
X = df.drop('charges', axis=1)
y = df['charges']

# 4. Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Model Training (Random Forest)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. Save Model
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model trained and saved as model.pkl!")