from collections import defaultdict
from itertools import pairwise
from json import dump

from music21 import corpus


frequencies = defaultdict(lambda: defaultdict(int))

for chorale_id in corpus.chorales.ChoraleList().byBWV:
    chorale = corpus.parse(f'bach/bwv{chorale_id}')
    for part in chorale.parts:
        for note_a, note_b in pairwise(part.recurse().notes):
            a = f'{note_a.name}{note_a.octave}'
            b = f'{note_b.name}{note_b.octave}'
            frequencies[a][b] += 1


with open('model.json', 'w') as file:
    dump(frequencies, file)
