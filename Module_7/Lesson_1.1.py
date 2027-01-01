import numpy as np

print("=" * 55)
print("INDIA vs AUSTRALIA - ODI SERIES ANALYSER")
print("=" * 55)

india_scores = np.array([287, 312, 198, 345, 267, 389, 223, 301, 278, 334])
australia_scores = np.array([265, 334, 201, 298, 289, 367, 245, 278, 301, 312])
match_labels = [f"Match {i}" for i in range(1, 11)]

print("\n RAW SCORECARD")
print(f"{'Match':<10} {'India':>8} {'Australia':>12} {'Winner':>10}")
print("-" * 42)
for i in range(len(india_scores)):