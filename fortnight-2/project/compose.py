from json import load
from random import choices

from music21.note import Note
from music21.stream import Stream


def weighted_choice(population, weights):
    return choices(population, weights)[0]


with open('model.json') as file:
    frequencies = load(file)

melody = choices([*frequencies], k=1)
for _ in range(8):
    prev = melody[-1]
    melody += choices(list(frequencies[prev]), frequencies[prev].values(), k=1)

stream = Stream([Note(n) for n in melody])
stream.show('lily.pdf')
stream.write('midi', 'out.midi')
