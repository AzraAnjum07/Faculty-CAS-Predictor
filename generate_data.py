import pandas as pd
import random
import os

if not os.path.exists('data'):
    os.makedirs('data')

data = []
for i in range(300):
    phd = random.choice([0, 1])
    exp = random.randint(0, 20)
    pubs = random.randint(0, 30)
    patents_f = random.randint(0, 5)
    patents_g = random.randint(0, 3)
    fdp = random.randint(0, 10)
    
    # LOGIC THE MODEL WILL LEARN:
    eligible = 0
    if phd == 1:
        if exp >= 0 and (pubs >= 12 or patents_g >= 1):
            eligible = 1
        # Standard Rule
        elif exp >= 5 and pubs >= 5:
            eligible = 1
            
    if random.random() < 0.02:
        eligible = 1 if eligible == 0 else 0

    data.append([phd, exp, pubs, patents_f, patents_g, fdp, eligible])

# Save to CSV
df = pd.DataFrame(data, columns=['phd', 'experience', 'publications', 'patents_filed', 'patents_granted', 'fdp', 'eligible'])
df.to_csv('data/data.csv', index=False)
print(f"Success! Generated {len(df)} rows in data/data.csv")