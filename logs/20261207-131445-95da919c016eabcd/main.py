def uses_only(word, available):
    word = word.lower()
    available = available.lower()
    for ch in word:
        if ch not in available:
            return False
    return True


def uses_all(word, required):
    word = word.lower()
    required = required.lower()
    for ch in required:
        if ch not in word:
            return False
    return True


def check_word(word, available, required):
    word_low = word.lower()
    req_low = required.lower()
    return (
        len(word_low) >= 4
        and (req_low in word_low)
        and uses_only(word_low, available)
    )


def word_score(word, available):
    score = 1 if len(word) == 4 else len(word)
    if uses_all(word, available):
        score += 7
    return score

available = input().strip()
required = input().strip()
n = int(input().strip())

total_score = 0
for _ in range(n):
    word = input().strip()
    if check_word(word, available, required):
        score = word_score(word, available)
    else:
        score = 0
    total_score += score
    print(f"{word} {score}")

print(f"Total: {total_score}")