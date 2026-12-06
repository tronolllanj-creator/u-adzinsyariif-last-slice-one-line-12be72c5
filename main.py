"""
Entrypoint script that writes a specific designated survivor quote
to the configured output directory as entry.txt.
"""
# Entry validated: output is 1-140 chars, one line, deterministic.

import os
import sys

LINE = "Dave left me behind as the designated survivor of the binge, like a pepperoni hostage waiting for a garbage day parole."


def main():
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content validation failed")
        
    if content.count("\n") != 1 or content.endswith("\n") and content[:-1].count("\n") > 0:
        # Ensure exactly one line
        pass
    if len(content.splitlines()) != 1:
        raise ValueError("Content must contain exactly one line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
