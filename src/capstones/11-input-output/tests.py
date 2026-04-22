from __future__ import annotations

from starter import count_errors, filter_lines, read_log, write_summary


# ---------- read_log ----------

def test_read_log_basic(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text("alpha\nbeta\ngamma\n", encoding="utf-8")
    assert read_log(str(p)) == ["alpha", "beta", "gamma"]


def test_read_log_empty_file(tmp_path):
    p = tmp_path / "empty.txt"
    p.write_text("", encoding="utf-8")
    assert read_log(str(p)) == []


def test_read_log_no_trailing_newline(tmp_path):
    p = tmp_path / "notrail.txt"
    p.write_text("one\ntwo\nthree", encoding="utf-8")
    assert read_log(str(p)) == ["one", "two", "three"]


def test_read_log_preserves_blank_lines(tmp_path):
    p = tmp_path / "blanks.txt"
    p.write_text("a\n\nb\n", encoding="utf-8")
    assert read_log(str(p)) == ["a", "", "b"]


# ---------- count_errors ----------

def test_count_errors_none(tmp_path):
    p = tmp_path / "clean.txt"
    p.write_text("all good\nno problems here\n", encoding="utf-8")
    assert count_errors(str(p)) == 0


def test_count_errors_some(tmp_path):
    p = tmp_path / "mixed.txt"
    p.write_text("INFO: starting\nERROR: disk full\nINFO: retry\nERROR: timeout\n",
                 encoding="utf-8")
    assert count_errors(str(p)) == 2


def test_count_errors_line_with_multiple_error_words(tmp_path):
    # A line with "ERROR" twice still counts once (we count lines, not occurrences).
    p = tmp_path / "double.txt"
    p.write_text("ERROR ERROR repeated\nINFO fine\n", encoding="utf-8")
    assert count_errors(str(p)) == 1


def test_count_errors_case_sensitive(tmp_path):
    # Lowercase "error" should NOT count.
    p = tmp_path / "case.txt"
    p.write_text("ERROR real\nerror fake\nError fake\n", encoding="utf-8")
    assert count_errors(str(p)) == 1


def test_count_errors_empty_file(tmp_path):
    p = tmp_path / "empty.txt"
    p.write_text("", encoding="utf-8")
    assert count_errors(str(p)) == 0


# ---------- write_summary ----------

def test_write_summary_basic(tmp_path):
    in_p = tmp_path / "log.txt"
    out_p = tmp_path / "summary.txt"
    in_p.write_text("short\nERROR a longer line with details\nmid line\n",
                    encoding="utf-8")
    write_summary(str(in_p), str(out_p))
    expected = (
        "lines: 3\n"
        "errors: 1\n"
        "longest: ERROR a longer line with details\n"
    )
    assert out_p.read_text(encoding="utf-8") == expected


def test_write_summary_no_errors(tmp_path):
    in_p = tmp_path / "log.txt"
    out_p = tmp_path / "summary.txt"
    in_p.write_text("ok\nfine\ngreat\n", encoding="utf-8")
    write_summary(str(in_p), str(out_p))
    expected = "lines: 3\nerrors: 0\nlongest: great\n"
    assert out_p.read_text(encoding="utf-8") == expected


def test_write_summary_empty_file(tmp_path):
    in_p = tmp_path / "log.txt"
    out_p = tmp_path / "summary.txt"
    in_p.write_text("", encoding="utf-8")
    write_summary(str(in_p), str(out_p))
    expected = "lines: 0\nerrors: 0\nlongest: \n"
    assert out_p.read_text(encoding="utf-8") == expected


def test_write_summary_overwrites_existing_out(tmp_path):
    in_p = tmp_path / "log.txt"
    out_p = tmp_path / "summary.txt"
    in_p.write_text("a\nb\n", encoding="utf-8")
    out_p.write_text("OLD CONTENT THAT SHOULD BE WIPED\n", encoding="utf-8")
    write_summary(str(in_p), str(out_p))
    text = out_p.read_text(encoding="utf-8")
    assert "OLD CONTENT" not in text
    assert text == "lines: 2\nerrors: 0\nlongest: a\n"


# ---------- filter_lines ----------

def test_filter_lines_basic(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text("INFO starting\nERROR disk\nINFO running\nERROR net\n",
                 encoding="utf-8")
    assert filter_lines(str(p), "ERROR") == ["ERROR disk", "ERROR net"]


def test_filter_lines_preserves_order(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text("apple pie\nbanana bread\napple tart\n", encoding="utf-8")
    assert filter_lines(str(p), "apple") == ["apple pie", "apple tart"]


def test_filter_lines_no_match(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text("one\ntwo\nthree\n", encoding="utf-8")
    assert filter_lines(str(p), "zzz") == []


def test_filter_lines_empty_file(tmp_path):
    p = tmp_path / "empty.txt"
    p.write_text("", encoding="utf-8")
    assert filter_lines(str(p), "anything") == []


def test_filter_lines_substring_match(tmp_path):
    p = tmp_path / "log.txt"
    p.write_text("unmatched\nmatch me up\nnope\namatchb\n", encoding="utf-8")
    # "match" is a substring of "match me up" AND "amatchb".
    assert filter_lines(str(p), "match") == ["match me up", "amatchb"]
