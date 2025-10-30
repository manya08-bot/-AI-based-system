import pandas as pd
import re
from faker import Faker
import spacy


fake = Faker()
Faker.seed(42)
num_records = 1200

data = {
    "customer_id": [fake.unique.random_int(min=1, max=9999) for _ in range(num_records)],
    "feedback": [fake.sentence(nb_words=fake.random_int(min=8, max=18)) for _ in range(num_records)]
}

df = pd.DataFrame(data)

df.loc[10, "feedback"] = df.loc[1, "feedback"]
df.loc[20, "feedback"] = ""
df.loc[30, "feedback"] = None


df.drop_duplicates(subset=["feedback"], inplace=True)


df["feedback"] = df["feedback"].astype(str)
df["feedback"] = df["feedback"].apply(lambda x: re.sub(r'[^\w\s]', '', x))


nlp = spacy.load("en_core_web_sm")

def clean_text(text):
    doc = nlp(text.lower())
    tokens = [token.lemma_ for token in doc if not token.is_stop and token.is_alpha]
    return " ".join(tokens)

df["clean_feedback"] = df["feedback"].apply(lambda x: clean_text(x) if isinstance(x, str) else "")


df["clean_feedback"].replace("", pd.NA, inplace=True)
df.dropna(subset=["clean_feedback"], inplace=True)


df.to_csv("clean_feedback.csv", index=False)

print(f"Saved cleaned dataset with {len(df)} records to clean_feedback.csv")
