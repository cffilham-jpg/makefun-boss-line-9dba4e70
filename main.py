import os


ENTRY = "I see my slide got a raise when you put your name on it."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_dir + "/entry.txt", "wb") as entry_file:
        entry_file.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
