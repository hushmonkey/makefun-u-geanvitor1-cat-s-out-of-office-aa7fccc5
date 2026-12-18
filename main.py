#!/usr/bin/env python3
"""Cat's Out-of-Office: writes a funny one-line auto-reply from a cat."""

import os

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    # The funniest cat out-of-office auto-reply
    # Cat ignores human from sunbeam; red dot (laser pointer) also on vacation
    line = "Out of office: currently ignoring you from a sunbeam. The red dot is on vacation too."
    
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()