import random
import time

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "To be or not to be, that is the question."
]

def display_random_sentence():
    sentence = random.choice(sentences)
    print(sentence)
    input("press enter to start the timer")
    start_time = time.time()
    user_input = input("\nStart Typing:\n")
    end_time = time.time()
    word_count = len(sentence.split())
    print(f"Word count: {word_count}")
    print(f"Time taken: {end_time - start_time:.2f} seconds")
    return start_time, end_time


display_random_sentence()
