# batch 2: 300 new answers, none from the pilot or dev samples
import pandas as pd

full_dataset = pd.read_csv("data/raw/dataset_en.csv")
pilot_sample = pd.read_csv("data/derived/pilot_sample.csv")
dev_sample = pd.read_csv("data/derived/dev_sample.csv")

# same filter as the pilot
filtered_dataset = full_dataset[
    (full_dataset["student_answer"].notna()) & (full_dataset["teacher_grade"] < 10)
]

# drop every answer already used in the pilot or dev
not_in_pilot = filtered_dataset[~filtered_dataset["entry_id"].isin(pilot_sample["entry_id"])]
available = not_in_pilot[~not_in_pilot["entry_id"].isin(dev_sample["entry_id"])]

sample2 = available.sample(n=300, random_state=11)
sample2.to_csv("data/derived/batch2_sample.csv", index=False)

used_ids = pd.concat([pilot_sample["entry_id"], dev_sample["entry_id"]])

print(len(available))                            # expect about 2822
print(len(sample2))                              # expect 300
print(sample2["entry_id"].isin(used_ids).sum())  # expect 0