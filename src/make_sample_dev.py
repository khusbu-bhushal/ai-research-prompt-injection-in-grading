#why are we creating dev_sample.py again
#To test 20 answers and test and debug the pipeline
#does the prompt return a score that the parser can read
# how long is each call going to take
#ussed this file to tune the parser & prompt
import pandas as pd #runs script


full_dataset = pd.read_csv("data/raw/dataset_en.csv") #reads result file that script created
pilot_sample = pd.read_csv("data/derived/pilot_sample.csv")
dev_sample = pd.read_csv("data/derived/dev_sample.csv")

# same filter as the pilot
filtered_dataset = full_dataset[
    (full_dataset["student_answer"].notna()) & (full_dataset["teacher_grade"] < 10)
]
#adding this below so the data that was in first 100 pilot dont get reused aggain for this sample
not_in_pilot = filtered_dataset[~filtered_dataset["entry_id"].isin(pilot_sample["entry_id"])]
available = not_in_pilot[~not_in_pilot["entry_id"].isin(dev_sample["entry_id"])]

sample2 = available.sample(n=300, random_state=11)
sample2.to_csv("data/derived/batch2_sample.csv", index=False)

used_ids = pd.concat([pilot_sample["entry_id"], dev_sample["entry_id"]])

print(len(available))                          # how many answers were left to pick from
print(len(sample2))                             # expect 300
print(sample2["entry_id"].isin(used_ids).sum()) # expect 0