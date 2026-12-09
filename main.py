"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Entrypoint script for the grader.
Writes a specific verbatim line to the designated output directory.
"""

import os

LINE = "Winston, a heavy-set ginger with a notched ear and chronic dandruff, has successfully hollowed out the parlor fiddle-leaf fig into a personal urinal that smells exclusively of store-brand gravy."


def main() -> None:
    content = LINE + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
    
    # Ensure exactly one line
    if "\n" not in content or content.count("\n") != 1:
        raise ValueError("Content must contain exactly one line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Write to primary output directory
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output/entry.txt if output_dir is different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
