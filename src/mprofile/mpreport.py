"""Aggregate filtered samples and print how often each query was running."""

import fileinput
import json
from collections import Counter


def report(lines):
    """
    Return (percentage, query) pairs, most frequent first.

    >>> report([
    ...     '[{"Info": "SELECT ?"}, {"Info": "UPDATE t SET a=?"}]',
    ...     '[{"Info": "SELECT ?"}]',
    ...     '[]',
    ...     '[{"Info": "SELECT ?"}, {"Info": null}]',
    ... ])
    [(75.0, 'SELECT ?'), (25.0, 'UPDATE t SET a=?')]
    """
    sql_cnt = Counter()
    samples = 0
    for line in lines:
        samples += 1
        for row in json.loads(line):
            if row["Info"]:
                sql_cnt[row["Info"]] += 1
    return [(cnt / samples * 100, sql) for sql, cnt in sql_cnt.most_common()]


def main():
    for pct, sql in report(fileinput.input()):
        print(f"{pct:.3f}:{sql}")


if __name__ == "__main__":
    main()
