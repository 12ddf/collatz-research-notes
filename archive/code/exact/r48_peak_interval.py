"""R48. Rigorous lower and upper bounds for the largest unmasked record."""
from array import array
import argparse

UNIT = 1 << 40
PAD = 120

def step(layer, envelope, err):
    length = 3*len(layer)
    order = 2*len(layer)
    # Start from the lower bound zero at 2^PAD mod length.
    z = pow(2, PAD, length)
    value = 0
    output = array("Q", [0])*length
    for j in range(PAD + order):
        old = 3*layer[z//3] if z%3 == 1 else 0
        value = (value+old)//2
        z = (z+length*(z & 1))//2
        if j >= PAD:
            output[z] = value
    assert z == 1 and UNIT*3**16 <= (1<<PAD)
    new_err = 3*err + 2
    bounds = envelope*3
    peak, arg = 0, 1
    for a in range(1, 2*length, 2):
        index = a % length
        diff = output[index] - bounds[index]
        if diff > 0:
            bounds[index] = output[index]
            if diff * arg > peak * a:
                peak, arg = diff, a
    return output, bounds, new_err, (arg, max(0,peak//arg-new_err), peak//arg+1+new_err)

def experiment(n):
    layer = envelope = array("Q", [UNIT])
    err, last = 0, None
    print("n lower_table_arg lower_peak upper_peak (units 2^-40)")
    for h in range(1,n+1):
        layer,envelope,err,row = step(layer,envelope,err)
        print(h,*row,flush=True)
        if last and row[1] > last[2]:
            print("  peak increased",flush=True)
        last = row

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("depth",type=int,choices=range(1,15),nargs="?",default=12)
    experiment(parser.parse_args().depth)
