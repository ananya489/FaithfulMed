from datasets import load_dataset

print("Loading PubMedQA...")

dataset = load_dataset(
    "qiaojin/PubMedQA",
    "pqa_labeled"
)

print(dataset)

# Save locally inside your project
dataset.save_to_disk("data/pubmedqa")

print("\nDataset saved to: data/pubmedqa")

print("\nFIRST SAMPLE:\n")
print(dataset["train"][0])