from transformers import pipeline

print("AI TEXT TOOLKIT")
print("1 - Text Generation")
print("2 - Sentiment Analysis")

choice = input("Choose option: ")
if choice =="1":
    generator = pipeline("text-generation", model = "gpt2")

    prompt = input("Enter prompt: ")

    result = generator(
        prompt,
        max_new_tokens=40,
        temperature=0.7
    )

    print("\nGenerated text:")
    print(result[0]["generated_text"])

elif choice =="2":
    classifier = pipeline("sentiment-analysis")

    text = input("Enter text: ")

    result= classifier(text)

    print("\nSentiment:")
    print(result)
else:
    print("Invalid option")