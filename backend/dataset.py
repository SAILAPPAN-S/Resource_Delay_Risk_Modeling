import pandas as pd
import numpy as np
np.random.seed(42)

n = 5000
data = {
    'team_size': np.random.randint(1, 21, n),
    'workload_hours': np.random.exponential(150, n).astype(int) + 50,
    'complexity_score': np.random.beta(2, 5, n) * 9 + 1,
    'deadline_gap': np.random.normal(15, 20, n).astype(int),
    'past_delay': np.random.binomial(1, 0.25, n)
}

df = pd.DataFrame(data)
df['workload_per_person'] = df['workload_hours'] / df['team_size']
df['base_risk'] = (
    (df['workload_per_person'] > 35).astype(int) * 0.3 +
    (df['complexity_score'] > 7).astype(int) * 0.25 +
    (df['deadline_gap'] < 7).astype(int) * 0.2 +
    df['past_delay'] * 0.15 +
    np.random.uniform(0, 0.1, n)
)
df['delayed'] = (df['base_risk'] > np.random.uniform(0.3, 0.7, n)).astype(int)
df['deadline_gap'] = np.clip(df['deadline_gap'], -30, 60)  # Realistic bounds

df.to_csv('operations_synthetic.csv', index=False)
print(df.head())
print(df['delayed'].value_counts(normalize=True))  # ~30% delayed
