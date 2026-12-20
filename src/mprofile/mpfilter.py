"""Replace variable parameters in queries with placeholders."""

import fileinput
import json
import re

INFO1 = re.compile(
    r"""(?<=\W)-?(?:0x[0-9a-f]+|[0-9\.]+)|'.*?[^'\\]'|".*?[^\\]\"""", re.IGNORECASE
)
INFO2 = re.compile(r"""(\s+IN\s+)\([\?,\s]+\)""", re.IGNORECASE)
INFO3 = re.compile(r"""(\s+VALUES\s+)[\(\)\?\,\s]+""", re.IGNORECASE)


def normalize(info):
    """
    >>> normalize("SELECT * FROM t WHERE id=5 AND name='foo'")
    'SELECT * FROM t WHERE id=? AND name=?'
    >>> normalize("SELECT * FROM t WHERE id IN (1, 2, 3)")
    'SELECT * FROM t WHERE id IN (...)'
    >>> normalize("INSERT INTO t (a, b) VALUES (1, 'x'), (2, 'y')")
    'INSERT INTO t (a, b) VALUES ...'
    """
    info = INFO1.sub("?", info)
    info = INFO2.sub(r"\1(...)", info)
    info = INFO3.sub(r"\1...", info)
    return info


def filter_line(line):
    rows = json.loads(line)
    for row in rows:
        if row["Info"]:
            row["Info"] = normalize(row["Info"])
    return json.dumps(rows)


def main():
    for line in fileinput.input():
        print(filter_line(line), flush=True)


if __name__ == "__main__":
    main()
