"""Git clean filter for the timestamp comment written by Java Properties.store."""

import re
import sys

TIMESTAMP = re.compile(
    rb"#(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) "
    rb"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) "
    rb"[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2} [^\s]+ [0-9]{4}"
)
REDACTED = b"#Last Read Date Redacted for Git Sanity"


def redact(data):
    # Properties accepts CR, LF and CRLF. Preserve the original terminators.
    parts = re.split(rb"(\r\n|\n|\r)", data)
    continued = False
    for i in range(0, len(parts), 2):
        line = parts[i]
        if not continued and line.lstrip(b" \t\f").startswith((b"#", b"!")):
            if TIMESTAMP.fullmatch(line):
                parts[i] = REDACTED
            continue
        continued = (len(line) - len(line.rstrip(b"\\"))) % 2 == 1
    return b"".join(parts)


if __name__ == "__main__":
    sys.stdout.buffer.write(redact(sys.stdin.buffer.read()))
