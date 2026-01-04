from groq import Groq

API_KEY = "masukkan API groq"
MODEL = "llama-3.3-70b-versatile"

print("="*70)
print("GPT3MIX-STYLE DEMO (via Groq Llama-3.3) - INTERACTIVE MODE")
print("="*70)

try: 
    client = Groq(api_key=API_KEY)
    print("\n Connected to Groq API")
except Exception as e:
    print(f"\n API Error: {e}")
    exit()

print("\n" + "="*70)
print("INSTRUCTIONS:")
print("="*70)
print("Masukkan prompt Anda untuk LLM.")
print("Tekan Enter 2x (blank line) untuk submit.")
print("Ketik 'quit' untuk keluar.")
print("="*70)

demo_count = 0

while True:
    demo_count += 1
    
    print(f"\n{'='*70}")
    print(f"DEMO {demo_count}")
    print("="*70)
    
    print("\nMasukkan prompt Anda (Enter 2x untuk submit, 'quit' untuk keluar):")
    print("-" * 70)
    
    lines = []
    while True: 
        line = input()
        if line. lower() == 'quit':
            print("\n✅ Exiting...")
            exit()
        if line == '' and len(lines) > 0:
            break
        if line:
            lines.append(line)
    
    prompt = '\n'.join(lines)
    
    if not prompt. strip():
        print(" Empty prompt, skipping...")
        continue
    
    print("\n[YOUR PROMPT]")
    print("-" * 70)
    print(prompt)
    print("-" * 70)
    
    print("\n[Generating...]")
    
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )
        
        print("\n[LLM OUTPUT]")
        print("="*70)
        print(response.choices[0].message. content)
        print("="*70)
        
    except Exception as e:
        print(f" Error: {e}")

    print("\n" + "="*70)
    continue_choice = input("Generate lagi? (y/n): ").strip().lower()
    if continue_choice != 'y':
        print("\n✅ Demo complete!")
        break