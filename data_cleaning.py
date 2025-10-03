# Data cleaning and preparation

# Drop columns with too many missing values (optional)
missing_ratio = df.isnull().mean()
df = df.drop(columns=missing_ratio[missing_ratio > 0.5].index)

# Handle publish_time
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Add new feature: abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Cleaned dataset
df_clean = df.dropna(subset=['title', 'abstract', 'publish_time'])


