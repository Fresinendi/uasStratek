from textattack.augmentation import Augmenter
from textattack.transformations import WordSwapEmbedding

print("="*70)
print("TEXTATTACK DEMO (Embedding-Based Augmentation) - INTERACTIVE MODE")
print("="*70)

print("\nMasukkan kalimat yang ingin di-augment (atau tekan Enter untuk skip):")
print("(Contoh: This research discusses text data augmentation methods)")
print("(NOTE: TextAttack works best with English text)")
print()

sentences = []

sent1 = input("Kalimat 1: ").strip()
if sent1:
    sentences.append(sent1)

sent2 = input("Kalimat 2: ").strip()
if sent2:
    sentences.append(sent2)

if not sentences:
    print("\n[Menggunakan contoh default...]")
    sentences = [
        "This research discusses text data augmentation methods",
        "The movie was really good"
    ]

print("\n[Loading embedding model...  (may take 1-2 minutes first time)]")
transformation = WordSwapEmbedding(max_candidates=5)
augmenter = Augmenter(transformation=transformation, transformations_per_example=3)

print("\n" + "="*70)
print("RESULTS:")
print("="*70)

for i, sent in enumerate(sentences, 1):
    print(f"\n[Original {i}] {sent}")
    augmented = augmenter.augment(sent)
    for j, aug in enumerate(augmented, 1):
        print(f"  [Aug {j}] {aug}")

print("\n" + "="*70)
print("DONE!")