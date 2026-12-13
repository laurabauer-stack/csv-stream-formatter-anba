"""Simple CLI entrypoint."""
import argparse
import json

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    print(json.dumps({"ok": True, "check": args.check}))

if __name__ == "__main__":
    main()
