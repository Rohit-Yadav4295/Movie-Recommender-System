import pickle
import joblib
import numpy as np

# Load original similarity.pkl
with open('similarity.pkl', 'rb') as f:
    similarity = pickle.load(f)

# Convert to NumPy array if it's a DataFrame
if hasattr(similarity, 'values'):
    similarity_array = similarity.values
else:
    similarity_array = similarity

# Determine split point
half = similarity_array.shape[0] // 2

# Save first half
joblib.dump(similarity_array[:half, :], 'similarity_part1.pkl', compress=3)

# Save second half
joblib.dump(similarity_array[half:, :], 'similarity_part2.pkl', compress=3)

print("Similarity matrix split into 2 parts successfully!")
