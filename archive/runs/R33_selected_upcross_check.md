# R33｜统一门槛及改图终点的精确复算

2026-12-02（Asia/Shanghai）。前半逐一验证七个选定门槛下的真首穿和首次半高倒读位置。后半核对稀疏改图的有限块、连接、样本门槛，以及这些终点可补成的真正逆字。两个部分全部用整数。不用有限数据推断真实逃逸或局部极限。

~~~powershell
$case=@'
def step(x):
    z = 3*x+1
    power = z & -z
    return z//power, power.bit_length()-1

def chosen_gate(n):
    base = 3**n
    cumulative = [(3**i).bit_length()-1 for i in range(1, n+1)]
    residue = sum(3**i * pow(2, -m, base)
                  for i, m in enumerate(cumulative)) % base
    lift = base + residue
    if lift % 2 == 0:
        lift += base
    return (2*base-1 if 2*lift <= 3*base+1 else base), lift, cumulative

print(' n threshold word_lift true_gate_ends max_backward_exit')
for n in range(3, 10):
    floor, lift, cumulative = chosen_gate(n)
    assert not (floor < lift and 2*lift <= 3*floor+1)
    targets = set()
    max_j = 0
    for start in range(1, floor+1, 2):
        x, seen, vals, states = start, set(), [], []
        while x <= floor and x not in seen:
            seen.add(x)
            states.append(x)
            x, r = step(x)
            vals.append(r)
        if x <= floor or len(states) < n:
            continue
        targets.add(x)
        backward = states[-n:][::-1]
        j = next(i for i, a in enumerate(backward, 1) if 2*a <= x)
        assert j >= 2
        assert 3*backward[j-1] > x-1
        total = 0
        for i, r in enumerate(vals[-n:][::-1][:j], 1):
            total += r
            assert total == cumulative[i-1]-(i == j)
        max_j = max(max_j, j)
    print(f'{n:2} {floor:9} {lift:9} {len(targets):14} {max_j:17}')

def model_block(L):
    word = (1, 1, 2)*L + (1, 1)
    P = 1 << (4*L+3)
    root = -19*pow(11, -1, P) % P
    for k in range(1, 13):
        x = root + k*P
        if x % 3 != 2:
            continue
        states = [x]
        for e in word:
            x, r = step(x)
            assert r == e
            states.append(x)
        if x % 8 == 5:
            assert x == max(states)
            return states
    raise AssertionError('CRT check')

def odd_unit_parent(x):
    for r in range(1, 5):
        num = (x << r)-1
        if num % 3 == 0 and num % 9 != 0:
            return num//3
    raise AssertionError('missing unit predecessor')

def depth(floor):
    n, power = 0, 1
    while 3*power <= floor:
        n, power = n+1, power*3
    return n, power

previous = model_block(500)
all_states = set(previous)
hits = connectors = max_prep = 0
for L in range(502, 514, 2):
    states = model_block(L)
    assert not any(x in all_states for x in states)
    all_states.update(states)
    x0, old_top, new_top = states[0], previous[-1], states[-1]
    assert x0 < old_top < new_top
    y = 4*x0
    while 2*y < old_top:
        y *= 4
    assert old_top <= 2*y <= 4*old_top and y % 3 == 2
    connectors += 1
    floors = {old_top, (old_top+new_top)//2, new_top-1}
    for n in range(depth(old_top)[0], depth(new_top)[0]+1):
        Y, _, _ = chosen_gate(n)
        if old_top <= Y < new_top:
            floors.add(Y)
    for Y in sorted(floors):
        i, b = next((i,b) for i,b in enumerate(states) if b>Y)
        n, modulus = depth(Y)
        prefix = list(states[max(0, i-n):i])
        x = x0
        missing = n-len(prefix)
        max_prep = max(max_prep, missing)
        for _ in range(missing):
            x = odd_unit_parent(x)
            prefix.insert(0,x)
        assert len(prefix) == n and all(a <= Y for a in prefix)
        backwards = 0
        residue = 0
        inv2 = pow(2, -1, modulus)
        inv_power, pow3 = 1, 1
        for j, x in enumerate(reversed(prefix), 1):
            nxt = b if j == 1 else prefix[-j+1]
            reached, e = step(x)
            assert reached == nxt
            backwards += e
            inv_power = inv_power * pow(inv2, e, modulus) % modulus
            residue = (residue + pow3*inv_power) % modulus
            pow3 *= 3
            assert 1 << backwards < pow3
        assert (b-residue) % modulus == 0
        hits += 1
    previous = states
print('model connectors:', connectors, 'gate samples:', hits,
      'max prepended steps:', max_prep)
'@
$case | python -
if ($LASTEXITCODE -ne 0) { throw 'R33 run failed' }
~~~

实际输出

~~~text
 n threshold word_lift true_gate_ends max_backward_exit
 3        27        47              0                 0
 4        81       155              1                 2
 5       243       479              1                 4
 6       729      1451              3                 2
 7      4373      2909             18                 6
 8      6561     11657             18                 4
 9     19683     37901             42                 7
model connectors: 6 gate samples: 54 max prepended steps: 35
~~~
