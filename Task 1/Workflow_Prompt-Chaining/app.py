
from marketing import (
    generate_content,
    review_content,
    translate_content
)

print("=" * 55)
print("       AI MARKETING CONTENT GENERATOR")
print("=" * 55)

# Get user inputs
print("\nEnter Product Details")

product = input("Product Name: ")

description = input("Product Description: ")

audience = input("Target Audience: ")

print("\nSelect Marketing Tone:")
print("1. Professional")
print("2. Friendly")
print("3. Persuasive")
print("4. Creative")

tone_options = {
    "1": "Professional",
    "2": "Friendly",
    "3": "Persuasive",
    "4": "Creative"
}

tone_choice = input("Enter your choice (1-4): ")
tone = tone_options.get(tone_choice)

print("\nSelect Translation Language:")
print("1. Tamil")
print("2. Hindi")
print("3. French")
print("4. Spanish")
print("5. German")

language_options = {
    "1": "Tamil",
    "2": "Hindi",
    "3": "French",
    "4": "Spanish",
    "5": "German"
}

language_choice = input("Enter your choice (1-5): ")
language = language_options.get(language_choice)


# Validate inputs
if not product or not description or not audience:
    print("\nPlease fill in all product details.")

elif tone is None or language is None:
    print("\nInvalid tone or language selection.")

else:
    try:

        # STEP 1: Generate Content
        print("\n" + "=" * 55)
        print("STEP 1: GENERATING MARKETING CONTENT")
        print("=" * 55)

        generated = generate_content(
            product, description, audience, tone
        )

        print("\nGenerated Content:")
        print(generated)


        # STEP 2: Review Content
        print("\n" + "=" * 55)
        print("STEP 2: REVIEWING MARKETING CONTENT")
        print("=" * 55)

        reviewed = review_content(generated)

        print("\nReviewed Content:")
        print(reviewed)


        # STEP 3: Translate Content
        print("\n" + "=" * 55)
        print("STEP 3: TRANSLATING MARKETING CONTENT")
        print("=" * 55)

        translated = translate_content(
            reviewed, language
        )

        print(f"\nTranslated Content ({language}):")
        print(translated)


        print("\n" + "=" * 55)
        print("ALL THREE STAGES COMPLETED SUCCESSFULLY!")
        print("=" * 55)

    except Exception as e:
        print(f"\nSomething went wrong: {e}")
