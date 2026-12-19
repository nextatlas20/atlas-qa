"""Official scoring script for AtlasQA predictions."""

import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pred", required=True)
    parser.add_argument("--gold", required=True)
    args = parser.parse_args()
    print(f"Scoring {args.pred} against {args.gold}")


if __name__ == "__main__":
    main()
