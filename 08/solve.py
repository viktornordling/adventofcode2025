import uuid
from functools import cache

file = open("input.txt", "r")

lines = file.readlines()

junctions = []
for line in lines:
    parts = line.split(',')
    x = int(parts[0])
    y = int(parts[1])
    z = int(parts[2])
    junctions.append((x, y, z))


junction_id_to_circuit_id = {}


class Circuit:
    def __init__(self, junctions):
        self.junctions = junctions

    def __repr__(self):
        return f"Chain(junctions={self.junctions})"


@cache
def calc_dist(t1, t2):
    return abs(t1[0] - t2[0]) + abs(t1[1] - t2[1]) + abs(t1[2] - t2[2])


def calc_dist_between_junctions(j1, j2):
    return (j1[0] - j2[0]) ** 2 + (j1[1] - j2[1]) ** 2 + (j1[2] - j2[2]) ** 2


def calc_dist_between_circuits(c1: Circuit, c2: Circuit):
    min_chain_dist = float("inf")
    for t1 in c1.junctions:
        for t2 in c2.junctions:
            dist = (t1[0] - t2[0])**2 + (t1[1] - t2[1])**2 + (t1[2] - t2[2])**2
            print(f"Dist between {t1} and {t2} is {dist}")
            min_chain_dist = min(min_chain_dist, dist)
    return min_chain_dist


pairs_connected = set()
circuits = {}
for i, junction in enumerate(junctions):
    ident = uuid.uuid4()
    circuits[ident] = Circuit(junctions=[i])
    junction_id_to_circuit_id[i] = ident


def connect(j1, j2):
    pairs_connected.add((j1, j2))
    cid1 = junction_id_to_circuit_id[j1]
    cid2 = junction_id_to_circuit_id[j2]
    if cid1 == cid2:
        return
    circuit1 = circuits[cid1]
    circuit2 = circuits[cid2]
    new_circuit = Circuit(circuit1.junctions + circuit2.junctions)
    new_ident = uuid.uuid4()
    circuits[new_ident] = new_circuit
    for junction_id in new_circuit.junctions:
        junction_id_to_circuit_id[junction_id] = new_ident
    del circuits[cid1]
    del circuits[cid2]


all_dists = []
num_junctions = len(junctions)
for i in range(num_junctions):
    for j in range(i + 1, num_junctions):
        dist = calc_dist_between_junctions(junctions[i], junctions[j])
        all_dists.append((dist, i, j))
all_dists.sort()

for c in range(1000):
    print(f"c = {c}")
    min_dist = float("inf")
    j1 = None
    j2 = None
    for i, junction1 in enumerate(junctions):
        for j in range(i + 1, len(junctions)):
            junction2 = junctions[j]
            if (i, j) in pairs_connected:
                continue
            dist = calc_dist_between_junctions(junction1, junction2)
            if dist < min_dist:
                j1 = i
                j2 = j
                min_dist = dist
    connect(j1, j2)


lengths = []
for circuit in circuits.values():
    lengths.append(len(circuit.junctions))
sorted_lengths = sorted(lengths)
sorted_lengths.reverse()
res = 1
print(f"sorted_lengths = {sorted_lengths}")
for length in sorted_lengths[0:3]:
    print(f"length = {length}")
    res *= length
print(f"Part 1: {res}")
