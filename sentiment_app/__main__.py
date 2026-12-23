import argparse

from .predict import predict


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--version", action="version", version="Rayon 1.0.0")
    cli.add_argument("command", choices=["predict"])
    cli.add_argument("text")
    print(predict(cli.parse_args().text))


if __name__ == "__main__":
    main()
