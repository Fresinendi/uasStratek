import random
import nltk
from nltk.corpus import wordnet

nltk.download('wordnet', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)

def get_synonyms(word):
    """Get synonyms from WordNet"""
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonym = lemma.name().replace('_', ' ')
            if synonym. lower() != word.lower():
                synonyms.add(synonym)
    return list(synonyms)

def synonym_replacement(sentence, n=1):
    """Replace n words with synonyms"""
    words = sentence.split()
    new_words = words. copy()
    random_word_list = list(set([word for word in words]))
    random.shuffle(random_word_list)
    num_replaced = 0
    
    for random_word in random_word_list: 
        synonyms = get_synonyms(random_word)
        if len(synonyms) >= 1:
            synonym = random.choice(list(synonyms))
            new_words = [synonym if word == random_word else word for word in new_words]
            num_replaced += 1
        if num_replaced >= n:
            break
    
    return ' '. join(new_words)

def random_deletion(sentence, p=0.1):
    """Randomly delete words with probability p"""
    words = sentence.split()
    if len(words) == 1:
        return sentence
    
    new_words = []
    for word in words:  
        if random.uniform(0, 1) > p:
            new_words. append(word)
    
    if len(new_words) == 0:
        return random. choice(words)
    
    return ' '.join(new_words)

def random_swap(sentence, n=1):
    """Randomly swap two words n times"""
    words = sentence.split()
    for _ in range(n):
        if len(words) >= 2:
            idx1, idx2 = random.sample(range(len(words)), 2)
            words[idx1], words[idx2] = words[idx2], words[idx1]
    return ' '.join(words)

print("="*70)
print("EDA DEMO (Rule-Based Augmentation) - INTERACTIVE MODE")
print("="*70)

print("\nMasukkan kalimat yang ingin di-augment (atau tekan Enter untuk skip):")
print("(Contoh: This research discusses text data augmentation methods)")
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

print("\n" + "="*70)
print("RESULTS:")
print("="*70)

for i, sent in enumerate(sentences, 1):
    print(f"\n[Original {i}] {sent}")
    
    print(f"  [Aug 1 - Synonym] {synonym_replacement(sent, n=1)}")
    print(f"  [Aug 2 - Swap] {random_swap(sent, n=1)}")
    print(f"  [Aug 3 - Deletion] {random_deletion(sent, p=0.2)}")

print("\n" + "="*70)
print("DONE!")