import os

LINE = "When the Wi-Fi dies, I hire a neighborhood pigeon named Gary to transport my urgent Slack messages directly to my boss."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    content = LINE + "\n"
    total_chars = len(content)

    if not (1 <= total_chars <= 240) or content.count("\n") != 1:
        raise ValueError("Invalid length or newline count")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(f"Successfully processed {path} containing {total_chars} characters on line: {LINE}")


if __name__ == "__main__":
    main()
