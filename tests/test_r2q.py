import os
from unittest.mock import Mock

import pytest

import R2Q
from R2Q import process_lines, replace_patterns, replace_vertical_bars


def test_process_lines_handles_parentheses_in_image_alt():
    line = (
        "![Caratheodory'sTheorem(ConvexHull)_Wiki]"
        "(https://example.com/Wiki.png)"
    )

    result = process_lines([line], [], ".")

    assert (
        '<img width=100% src="https://example.com/Wiki.png" '
        'alt="Caratheodory\'sTheorem(ConvexHull)_Wiki">'
    ) in result


def test_process_lines_handles_parentheses_in_image_url_and_multiple_images():
    line = (
        "before ![first](https://example.com/image_(1).png) "
        "after ![second](https://example.com/image-2.png)"
    )

    result = process_lines([line], [], ".")

    assert 'src="https://example.com/image_(1).png" alt="first"' in result
    assert 'src="https://example.com/image-2.png" alt="second"' in result


def test_replace_patterns_separates_brace_commands_from_following_letters():
    result = replace_patterns(r"\{x_1,\ldots,x_n\}X \left\{n\right\}y")

    assert result == (
        r"\lbrace x_1,\ldots,x_n\rbrace X \left\lbrace n\right\rbrace y"
    )


def test_replace_vertical_bars_separates_commands_from_following_letters():
    result = replace_vertical_bars(r"\|X\|y + \|x_k-L\|_2")

    assert result == r"\lVert X\rVert y + \lVert x_k-L\rVert_2"


def test_delimiters_do_not_add_unnecessary_spaces():
    source = r"\{\bar{m}\} + \{ x \}" + "\n" + r"\|\boldsymbol{x}\|_1 + \|2\|"
    expected = (
        r"\lbrace\bar{m}\rbrace + \lbrace x \rbrace"
        + "\n"
        + r"\lVert\boldsymbol{x}\rVert_1 + \lVert2\rVert"
    )
    assert replace_vertical_bars(replace_patterns(source)) == expected


@pytest.fixture
def articles(tmp_path, monkeypatch):
    monkeypatch.setattr(R2Q, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(R2Q, "latest_commit_counts", lambda _: R2Q.Counter())
    monkeypatch.setattr(R2Q.pyperclip, "copy", Mock())
    for name in ("20260101_First", "20260102_Second"):
        folder = tmp_path / name
        folder.mkdir()
        source = folder / "README.md"
        source.write_text(f"# Title\n\n{name}\n", encoding="utf-8")
        if name.endswith("Second"):
            os.utime(source, (1000000000, 1000000000))
    yield tmp_path
    for output in tmp_path.glob("*/Qiita.md"):
        output.chmod(0o666)


@pytest.mark.parametrize(
    "answers, selected",
    [
        ([""], "20260101_First"),
        (["n", "20260102"], "20260102_Second"),
    ],
)
def test_main_converts_all_once_and_copies_selection(
    articles, monkeypatch, answers, selected
):
    convert = Mock(wraps=R2Q.convert_readme_to_qiita)
    monkeypatch.setattr(R2Q, "convert_readme_to_qiita", convert)
    responses = iter(answers)

    def respond(prompt):
        assert len(list(articles.glob("*/Qiita.md"))) == 2
        return next(responses)

    monkeypatch.setattr("builtins.input", respond)
    R2Q.main()
    assert convert.call_count == 2
    output = (articles / selected / "Qiita.md").read_bytes()
    assert output.endswith(f"\n{selected}\n".encode())
    R2Q.pyperclip.copy.assert_called_once_with(output.decode("utf-8"))


def test_failed_article_never_copies_stale_output(articles, monkeypatch):
    target = articles / "20260101_First"
    (target / "README.md").write_text("invalid", encoding="utf-8")
    (target / "Qiita.md").write_text("old", encoding="utf-8")
    monkeypatch.setattr("builtins.input", lambda _: "")
    with pytest.raises(SystemExit, match="Clipboard unchanged"):
        R2Q.main()
    R2Q.pyperclip.copy.assert_not_called()
    assert (articles / "20260102_Second/Qiita.md").is_file()
