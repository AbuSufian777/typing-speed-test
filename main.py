import math
import random
import time

sentences = [
    "practice makes a person perfect in typing",
    "the quick brown fox jumps over the lazy dog",
    "learning to code takes time and patience",
    "typing fast is a useful skill for students",
    "small steps every day make a big difference",
]


def clean_time(time_taken):
    if isinstance(time_taken, bool):
        return None
    if not isinstance(time_taken, (int, float)):
        return None
    if not math.isfinite(time_taken):
        return None
    return time_taken


def calculate_wpm(typed, time_taken):
    if not isinstance(typed, str):
        return 0.0
    time_taken = clean_time(time_taken)
    if time_taken is None:
        return 0.0
    if time_taken < 0:
        return 0.0
    if time_taken == 0:
        time_taken = 1
    words = len(typed.split())
    result = words / time_taken * 60
    return result if math.isfinite(result) else 0.0


def calculate_net_wpm(sentence, typed, time_taken):
    if not isinstance(sentence, str) or not isinstance(typed, str):
        return 0.0
    time_taken = clean_time(time_taken)
    if time_taken is None:
        return 0.0
    if time_taken < 0:
        return 0.0
    if time_taken == 0:
        time_taken = 1
    sentence_words = sentence.split()
    typed_words = typed.split()
    correct_words = 0
    for i in range(min(len(sentence_words), len(typed_words))):
        if typed_words[i] == sentence_words[i]:
            correct_words += 1
    result = correct_words / time_taken * 60
    return result if math.isfinite(result) else 0.0


def calculate_accuracy(sentence, typed):
    if not isinstance(sentence, str) or not isinstance(typed, str):
        return 0.0
    if not sentence:
        return 100.0 if not typed else 0.0
    correct = 0
    for i in range(min(len(sentence), len(typed))):
        if typed[i] == sentence[i]:
            correct += 1
    total = max(len(sentence), len(typed))
    return correct / total * 100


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
    wpm = calculate_wpm(typed, time_taken)
    net_wpm = calculate_net_wpm(sentence, typed, time_taken)
    accuracy = calculate_accuracy(sentence, typed)

    print("\nTime taken:", round(time_taken, 2), "seconds")
    print("Words per minute:", round(wpm, 2))
    print("Correct words per minute:", round(net_wpm, 2))
    print("Accuracy:", round(accuracy, 2), "%")


if __name__ == "__main__":
    main()
