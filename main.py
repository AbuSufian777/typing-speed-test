# typing speed test - chhoto ekta python project
import random
import time

sentences = [
    "practice makes a person perfect in typing",
    "the quick brown fox jumps over the lazy dog",
    "learning to code takes time and patience",
    "typing fast is a useful skill for students",
    "small steps every day make a big difference",
]


def main():
    print("Typing Speed Test")
    print("Type the sentence below as fast as you can.\n")

    sentence = random.choice(sentences)
    print(sentence)
    print()

    input("Press Enter when you are ready...")
    start = time.time()
    typed = input("Start typing: ")
    end = time.time()

    time_taken = end - start
    if time_taken <= 0:
        time_taken = 1  # just to avoid division by zero

    words = len(typed.split())
    wpm = words / time_taken * 60

    # accuracy check, character by character
    correct = 0
    for i in range(min(len(sentence), len(typed))):
        if typed[i] == sentence[i]:
            correct += 1
    accuracy = correct / len(sentence) * 100

    print("\nTime taken:", round(time_taken, 2), "seconds")
    print("Words per minute:", round(wpm, 2))
    print("Accuracy:", round(accuracy, 2), "%")


if __name__ == "__main__":
    main()
