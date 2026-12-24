
def word_count(words):
    return len(words.split())


def character_count(words):
    return len(words)

def word_tally(words):   
    words = words.lower().split()
    tally = {}
    for word in words:
        if word in tally:
            tally[word] += 1    
        else:
            tally[word] = 1
    if not tally:
        return 'no words'
    highest_number = max(tally.values())
    winners = []
    for word, amount in tally.items():
        if amount == highest_number:
            winners.append(word)
    return winners


if __name__ == '__main__':
    words = input('Words: ')
    print(f'Word count: {word_count(words)}')
    print(f'Character count: {character_count(words)}')
    print(f'Most common word: {word_tally(words)}')