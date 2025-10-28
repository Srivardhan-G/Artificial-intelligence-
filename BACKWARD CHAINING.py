kb = {
    'mammal': ['cat'],
    'vertebrate': ['duck'],
    'flying': ['duck']
}

rules = [
    ('mammal', 'vertebrate'),
    ('vertebrate', 'animal'),
    (['vertebrate','flying'], 'bird')
]

def backward_chain(goal):
    if goal in kb and kb[goal]:
        return True
    for rule in rules:
        if isinstance(rule[0], list):
            if rule[1] == goal and all(backward_chain(premise) for premise in rule[0]):
                return True
        else:
            if rule[1] == goal and backward_chain(rule[0]):
                return True
    return False

print(backward_chain('bird'))
print(backward_chain('animal'))
print(backward_chain('mammal'))
