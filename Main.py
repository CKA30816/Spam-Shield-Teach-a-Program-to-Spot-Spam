SPAM_WORDS = {
    "free": 2, "winner": 3, "won": 3, "prize": 3, "lottery": 3,
    "urgent": 2, "click": 2, "claim": 2, "cash": 2, "verify": 2,
    "congratulations": 2, "offer": 1, "limited": 1, "now": 1, "account": 1,
}

THRESHOLD = 4
USE_LEET = False

LEET = str.maketrans("13450@$", "ieasoas")
PUNCTUATION = ".,!?:;\"'()"


# Step 2
def clean_word(word):
    word = word.lower()
    if USE_LEET:
        word = word.translate(LEET)
    return word.strip(PUNCTUATION)


def tokenize(message):
    # TODO: split the message, clean each word, keep only non-empty words
    return [clean_word(word) for word in message.split() if clean_word(word)]


# Step 3
def spam_score(message):
    # TODO: add up SPAM_WORDS.get(word, 0) for every word in tokenize(message)
    return sum(SPAM_WORDS.get(word, 0) for word in tokenize(message))


# Step 4
def classify(message):
    # TODO: return "SPAM" if the score is >= THRESHOLD, otherwise "SAFE"
    return "SPAM" if spam_score(message) >= THRESHOLD else "SAFE"


def explain(message):
    # TODO: return a list of the words in the message that are in SPAM_WORDS
    return [word for word in tokenize(message) if word in SPAM_WORDS]


# Step 5: Test data (already done for you)
TEST_MESSAGES = [
    ("Congratulations! You WON a free iPhone. Click now to claim", "SPAM"),
    ("URGENT: verify your account or it will be blocked", "SPAM"),
    ("Claim your cash prize before midnight", "SPAM"),
    ("Hey, are we still meeting at 5?", "SAFE"),
    ("Your free coding class starts at 5 PM today", "SAFE"),
    ("Mom says dinner is ready, come down now", "SAFE"),
    ("W1NNER!!! cl1ck here for your pr1ze", "SPAM"),
    ("Limited offer: free cash for new users, claim now", "SPAM"),
    ("Click the link in the class group to join the free quiz now", "SAFE"),
    ("Your bank account statement for March is ready", "SAFE"),
]


def run_tests():
    correct = false_positives = false_negatives = 0
    for message, expected in TEST_MESSAGES:
        result = classify(message)
        if result == expected:
            correct += 1
            mark = "OK"
        elif result == "SPAM":
            false_positives += 1
            mark = "FP"
        else:
            false_negatives += 1
            mark = "FN"
        print(f"{mark}  {result}  score={spam_score(message):>2}  {message}")
    print(f"\nAccuracy: {correct}/{len(TEST_MESSAGES)}")
    print(f"False positives (safe messages blocked): {false_positives}")
    print(f"False negatives (spam that got through): {false_negatives}")


# Step 6: Live checker (already done for you)
if __name__ == "__main__":
    run_tests()
    print("\nType a message to check it, or 'quit' to stop.")
    while True:
        message = input("\n> ")
        if message.strip().lower() == "quit":
            break
        print(f"{classify(message)} | score: {spam_score(message)} | flagged: {explain(message)}")
