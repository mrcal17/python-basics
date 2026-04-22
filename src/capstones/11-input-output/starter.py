"""Module 11 capstone: log_analyzer.

Implement the four functions below. Use a `with` statement every time
you open a file. Standard library only.
"""
from __future__ import annotations


def read_log(path):
    """Return a list of lines from the file at `path`, with trailing
    newlines stripped. An empty file yields an empty list.
    """
    # TODO: open the file with a `with` statement, iterate over it, and
    # return a list of newline-stripped lines.
    raise NotImplementedError


def count_errors(path):
    """Return the number of lines in the file at `path` that contain
    the substring "ERROR" (case-sensitive).
    """
    # TODO
    raise NotImplementedError


def write_summary(in_path, out_path):
    """Read the log at `in_path` and write a three-line summary to
    `out_path`:

        lines: <total line count>
        errors: <number of lines containing "ERROR">
        longest: <content of the longest line, newline-stripped>

    If the input file is empty, `longest` should be the empty string.
    """
    # TODO
    raise NotImplementedError


def filter_lines(path, keyword):
    """Return a list of every line in the file at `path` (newline-
    stripped) that contains `keyword` as a substring. Preserve order.
    """
    # TODO
    raise NotImplementedError
