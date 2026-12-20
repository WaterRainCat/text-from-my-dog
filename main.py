#!/usr/bin/env python3
"""Write the text your dog would send you to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR if set and non-empty, otherwise
/output. The write is atomic (temp file in the same directory, fsynced
before os.replace, then the directory is fsynced) and the resulting
file has mode 0644. Standard library only.
"""

import os
import tempfile

LINE = (
    "hi. you have been gone 11 minutes, which is 77 in my years. the "
    "squirrel knows. i barked. bring cheese and we never speak of this."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(LINE + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
        dir_fd = os.open(output_dir, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
