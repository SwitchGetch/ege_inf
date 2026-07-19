n = 2045
tape_str = bin(n)[2:]
from collections import defaultdict
tape_dict = defaultdict(lambda: 'λ')
for i, ch in enumerate(tape_str):
    tape_dict[i] = ch

pos = -1
state = 'q0'
rules = {
    ('q0','λ'): ('λ','R','q1'),
    ('q1','λ'): ('0','R','q2'),
    ('q1','0'): ('0','R','q1'),
    ('q1','1'): ('1','R','q1'),
    ('q2','λ'): ('0','R','q3'),
    ('q3','λ'): ('λ','S','q3'),
}

while True:
    sym = tape_dict[pos]
    write, move, newstate = rules[(state, sym)]
    tape_dict[pos] = write
    pos += 1 if move == 'R' else 0
    state = newstate
    if state == 'q3' and move == 'S':
        break

keys = sorted(k for k in tape_dict if tape_dict[k] != 'λ')
result = ''.join(tape_dict[k] for k in range(keys[0], keys[-1]+1))
print(int(result, 2))