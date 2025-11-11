import argparse
from calculator import add, subtract, multiply, divide, mod, power

OPS = {
    "add": add,
    "sub": subtract,
    "mul": multiply,
    "div": divide,
    "mod": mod,
    "pow": power,
}

def main():
    parser = argparse.ArgumentParser(prog="calculator", description="Simple CLI calculator")
    parser.add_argument("op", choices=OPS.keys(), help="operation")
    parser.add_argument("a", type=float, help="first operand")
    parser.add_argument("b", type=float, help="second operand")
    args = parser.parse_args()

    func = OPS[args.op]
    try:
        result = func(args.a, args.b)
    except Exception as exc:
        print("Error:", exc)
    else:
        print(result)

if __name__ == "__main__":
    main()