import urllib.request
import json
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import euclidean_distances

# 1. FETCH THE DATA FROM POKEAPI
pokemon_data = []
print("Fetching Pokemon data from API...")

for i in range(1, 152):
    url = f"https://pokeapi.co/api/v2/pokemon/{i}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode('utf-8'))
            name = data['name'].capitalize()
            
            # Extract base stats
            stats = {s['stat']['name']: s['base_stat'] for s in data['stats']}
            stats['name'] = name
            pokemon_data.append(stats)
    except Exception as e:
        print(f"Error on Pokemon {i}: {e}")

# 2. LOAD INTO PANDAS
df = pd.DataFrame(pokemon_data)
df.set_index('name', inplace=True)
print(f"Collected data for {len(df)} Pokemon.")

# 3. PREPARE & NORMALIZE FEATURES
features = ['hp', 'attack', 'defense', 'special-attack', 'special-defense', 'speed']
X = df[features]

# Standardize the data so large HP numbers don't drown out smaller Speed stats
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
df_scaled = pd.DataFrame(X_scaled, index=df.index, columns=features)

# 4. CALCULATE EUCLIDEAN DISTANCE
distances = euclidean_distances(df_scaled)
df_dist = pd.DataFrame(distances, index=df.index, columns=df.index)

# 5. QUERY THE TOP 10
queries = ['Charizard', 'Snorlax', 'Gengar']

for q in queries:
    if q in df_dist.index:
        print(f"\nTop 10 most similar to {q} (Standardized Euclidean Distance):")
        top_10 = df_dist[q].sort_values(ascending=True).drop(q).head(10)
        
        for i, (name, dist) in enumerate(top_10.items()):
            print(f"{i+1}. {name} (Distance: {dist:.3f})")