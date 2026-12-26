"""R50. Integer enclosures for the 3-bit signed test. Python 3.11."""
from collections import defaultdict
from argparse import ArgumentParser
from r49_signed_transfer import UNIT, PAD, next_rho, syracuse


def psi(a):
    return (0, 1, -2, 1)[(a % 8) // 2]


def decimal(a):
    v = abs(a)*10**9 // UNIT
    return ("-" if a < 0 else "") + "%d.%09d" % divmod(v, 10**9)


def run(depth):
    Y = 2 * 3**depth
    rho, corr = [UNIT], {}
    err = err_corr = 0
    print("n   M_H         M_U         U_3+U_7      2U_5        max_error")
    for n in range(1, depth+1):
        # U_n-H_n = P(U_{n-1}-H_{n-1}) + P[(1-eta)H_{n-1}]
        pushed = defaultdict(int)
        for x, mass in corr.items():
            pushed[syracuse(x)] += mass
        q = len(rho)
        for x in range(1, Y, 2):
            pushed[syracuse(x)] += rho[x % q] // (x * (3*x+1))
        corr = pushed
        err_corr += (Y//2) * (err+1)
        rho, err = next_rho(rho), 3*err+2
        q = len(rho)
        assert (2**n)*UNIT < 2**PAD
        assert 0 <= q*UNIT-sum(rho) <= q*err
        mh = pos = neg = 0
        for a in range(1, 2*q, 2):
            h = rho[a % q] // a
            mh += psi(a)*h
            term = psi(a)*(h+corr.get(a, 0))
            pos += max(term, 0)
            neg += max(-term, 0)
        scale = 10**9
        bound = 1 + (2*(err_corr+q*(err+1))*scale+UNIT-1)//UNIT
        bound += (55*n*10**7 + Y-1)//Y
        print(n, *(decimal(v) for v in (mh, pos-neg, pos, neg)), str(bound)+"e-9",
              flush=True)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("depth", type=int, choices=range(1, 13), nargs="?", default=11)
    run(parser.parse_args().depth)
