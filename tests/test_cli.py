"""Tests for telugu_code_lab.cli."""

from pathlib import Path

from telugu_code_lab import cli


def test_cli_list_and_show(capsys):
    code = cli.main(["list"])
    assert code == 0
    out = capsys.readouterr().out
    assert "kirana-shop-bill" in out
    assert "bus-pass-renewals" in out

    code = cli.main(["show", "kirana-shop-bill", "--te"])
    assert code == 0
    out = capsys.readouterr().out
    assert "కిరాణా షాప్" in out


def test_cli_check_and_hint(capsys, tmp_path: Path, monkeypatch):
    progress = tmp_path / "prog.json"
    monkeypatch.setattr(cli, "mark_completed", lambda slug: None)
    monkeypatch.setattr(cli, "next_hint_index", lambda slug, total: 0)
    assert not progress.exists()

    code = cli.main(
        ["check", "kirana-shop-bill", "exercises/python/kirana-shop-bill/solution.py"]
    )
    assert code == 0
    assert "PASS" in capsys.readouterr().out

    code = cli.main(["hint", "kirana-shop-bill", "--te"])
    assert code == 0
    assert "Hint 1/" in capsys.readouterr().out


def test_cli_missing_slug_returns_nonzero(capsys):
    code = cli.main(["show", "no-such-exercise"])
    assert code == 1
    assert "not found" in capsys.readouterr().err.lower()
