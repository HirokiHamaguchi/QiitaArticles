# Readme 2 Qiita

from collections import Counter
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import quote, unquote

import pyperclip  # type: ignore[import]


REPO_ROOT = Path(__file__).resolve().parent
GITHUB_RAW_BASE_URL = "https://raw.githubusercontent.com/HirokiHamaguchi/QiitaArticles/main/"


def get_target_directory(date_str, base_dir):
    matching_dirs = [
        d
        for d in os.listdir(base_dir)
        if os.path.isdir(os.path.join(base_dir, d)) and d.startswith(date_str)
    ]
    if len(matching_dirs) != 1:
        raise ValueError(
            "The directory matching the date string is not unique or does not exist."
        )
    return os.path.join(base_dir, matching_dirs[0])


def latest_commit_counts(base_dir: str) -> Counter[str]:
    # pre-commit can refresh unrelated files' timestamps when restoring edits.
    try:
        paths = subprocess.check_output(
            ["git", "log", "-1", "--first-parent", "--format=", "--name-only", "-z"],
            cwd=base_dir,
            encoding="utf-8",
            errors="replace",
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        return Counter()

    return Counter(path.split("/", 1)[0] for path in paths.split("\0") if "/" in path)


def recommend_directory(base_dir: str) -> str:
    ignored_dirs = {
        ".git",
        ".lake",
        ".mypy_cache",
        ".pytest_cache",
        ".venv",
        "__pycache__",
        "node_modules",
    }
    candidates = [
        d
        for d in os.listdir(base_dir)
        if d.startswith("20") and os.path.isfile(os.path.join(base_dir, d, "README.md"))
    ]
    if not candidates:
        raise ValueError("No article directories with README.md found.")

    counts = latest_commit_counts(base_dir)
    highest = max(counts[d] for d in candidates)
    candidates = [d for d in candidates if counts[d] == highest]
    if len(candidates) == 1:
        return os.path.join(base_dir, candidates[0])

    # With no matching changes all counts are zero, so every article is eligible.
    def get_dir_latest_file_mtime(dir_path):
        # Regenerating Qiita.md also updates its parent directory on creation.
        mtime = os.path.getmtime(os.path.join(dir_path, "README.md"))
        for root, dirs, files in os.walk(dir_path):
            dirs[:] = [d for d in dirs if d not in ignored_dirs]
            for file in files:
                if file == "Qiita.md":
                    continue
                file_path = os.path.join(root, file)
                mtime = max(mtime, os.path.getmtime(file_path))
        return mtime

    latest = max(
        candidates, key=lambda d: get_dir_latest_file_mtime(os.path.join(base_dir, d))
    )
    return os.path.join(base_dir, latest)


def read_file(file_path):
    with open(file_path, "r", encoding="UTF-8") as f:
        return f.read()


def load_json(file_path):
    with open(file_path, "r", encoding="UTF-8") as f:
        return json.load(f)


def get_language_from_extension(filename):
    """ファイル拡張子からプログラミング言語を推定する"""
    ext_to_lang = {
        ".py": "python",
        ".js": "javascript",
        ".ts": "typescript",
        ".java": "java",
        ".c": "c",
        ".cpp": "cpp",
        ".cc": "cpp",
        ".cxx": "cpp",
        ".h": "c",
        ".hpp": "cpp",
        ".cs": "csharp",
        ".php": "php",
        ".rb": "ruby",
        ".go": "go",
        ".rs": "rust",
        ".kt": "kotlin",
        ".swift": "swift",
        ".scala": "scala",
        ".r": "r",
        ".R": "r",
        ".m": "matlab",
        ".sh": "bash",
        ".bash": "bash",
        ".ps1": "powershell",
        ".html": "html",
        ".css": "css",
        ".scss": "scss",
        ".sass": "sass",
        ".xml": "xml",
        ".json": "json",
        ".yaml": "yaml",
        ".yml": "yaml",
        ".sql": "sql",
        ".tex": "latex",
        ".md": "markdown",
        ".txt": "text",
        ".lean": "lean",
    }

    ext = os.path.splitext(filename)[1].lower()
    return ext_to_lang.get(ext, "text")


def find_closing_delimiter(text, opening_index, opening, closing):
    depth = 1
    index = opening_index + 1
    while index < len(text):
        if text[index] == "\\":
            index += 2
            continue
        if text[index] == opening:
            depth += 1
        elif text[index] == closing:
            depth -= 1
            if depth == 0:
                return index
        index += 1
    raise ValueError(f"Unclosed Markdown image delimiter: {text}")


def find_markdown_image(line, start=0):
    start_idx = line.find("![", start)
    if start_idx == -1:
        return None

    alt_open_idx = start_idx + 1
    alt_close_idx = find_closing_delimiter(line, alt_open_idx, "[", "]")
    url_open_idx = alt_close_idx + 1
    if url_open_idx >= len(line) or line[url_open_idx] != "(":
        raise ValueError(f"Invalid Markdown image format: {line}")
    url_close_idx = find_closing_delimiter(line, url_open_idx, "(", ")")

    alt = line[alt_open_idx + 1 : alt_close_idx]
    url = line[url_open_idx + 1 : url_close_idx]
    return start_idx, url_close_idx + 1, alt, url


def process_lines(lines, links, target_dir):
    res = ["<!-- markdownlint-disable MD041 -->", ""]
    mathBlockOpen = False
    nextIgnore = False
    for line in lines:
        if line.strip() == "$$":
            res.append("\n```math" if not mathBlockOpen else "```\n")
            mathBlockOpen = not mathBlockOpen
        elif line.strip() == "> $$":
            res.append(">" if not mathBlockOpen else "> ```")
            res.append("> ```math" if not mathBlockOpen else ">")
            mathBlockOpen = not mathBlockOpen
        elif line.strip().startswith(
            "<!-- PROGRAM_INSERTION:"
        ) and line.strip().endswith("-->"):
            # <!-- PROGRAM_INSERTION: filename --> パターンを処理
            filename_match = re.search(
                r"<!-- PROGRAM_INSERTION:\s*(.+?)\s*-->", line.strip()
            )
            if filename_match:
                filename = filename_match.group(1).strip()
                file_path = os.path.join(target_dir, filename)

                if os.path.exists(file_path):
                    try:
                        file_content = read_file(file_path)
                        language = get_language_from_extension(filename)
                        res.append(f"```{language}")
                        res.append(file_content.rstrip())
                        res.append("```")
                    except Exception as e:
                        raise ValueError(f"Error reading file {file_path}: {e}")
                else:
                    raise ValueError(f"File not found: {file_path}")
            else:
                raise ValueError(f"Invalid PROGRAM_INSERTION format: {line}")
        elif "![" in line:
            if nextIgnore:
                res.append(line)
                nextIgnore = False
                continue
            search_start = 0
            while image := find_markdown_image(line, search_start):
                start_idx, end_idx, alt, url = image
                if url.startswith("http"):
                    src = url
                elif any(alt == link["alt"] for link in links):
                    link = next(link for link in links if alt == link["alt"])
                    src = link["src"]
                else:
                    image_path = (Path(target_dir) / unquote(url)).resolve()
                    if not image_path.is_file() or not image_path.is_relative_to(REPO_ROOT):
                        raise ValueError(f"Image not found: {alt=}, {url=}")
                    # Unregistered local images use this repository's public Raw view.
                    # https://docs.github.com/en/repositories/working-with-files/using-files/viewing-and-understanding-files
                    relative_path = image_path.relative_to(REPO_ROOT).as_posix()
                    src = GITHUB_RAW_BASE_URL + quote(relative_path, safe="/")
                image_tag = f'<img width=100% src="{src}" alt="{alt}">'
                line = line[:start_idx] + image_tag + line[end_idx:]
                search_start = start_idx + len(image_tag)
            res.append(line)
        elif line.strip() == "<!-- ignore -->":
            print("!")
            nextIgnore = True
        else:
            res.append(line)
    return "\n".join(res) + "\n"


def delimiter_command(command: str, match: re.Match[str]) -> str:
    # A TeX control word needs a separator only before another ASCII letter.
    following = match.string[match.end() : match.end() + 1]
    return command + (" " if following.isascii() and following.isalpha() else "")


def replace_patterns(res):
    res = (
        res.replace("\n\n\n", "\n\n")
        .replace("\n\n\n", "\n\n")
        .replace("\n\n\n", "\n\n")
    )
    res = res.replace("\\coloneqq", "\\mathrel{\\vcenter{:}}=")
    res = res.replace("\\coloneq", "\\mathrel{\\vcenter{:}}=")
    res = res.replace("\\eqcolon", "=\\mathrel{\\vcenter{:}}")
    res = res.replace("\\eqqcolon", "=\\mathrel{\\vcenter{:}}")
    res = res.replace("{dcases}", "{cases}")
    braces = {"{": r"\lbrace", "}": r"\rbrace"}
    res = re.sub(r"\\([{}])", lambda m: delimiter_command(braces[m[1]], m), res)
    if res.count("\\,"):
        print("Warning: \\, found. Use \\ instead.")
    return res


def replace_vertical_bars(res):
    cnt = res.count("\\|")
    if cnt % 2 == 1:
        raise ValueError(f"Odd number of \\| found: {cnt}")
    lastIdx = 0
    res2 = ""
    for vertNum, resIdx in enumerate(re.finditer(r"\\\|", res)):
        res2 += res[lastIdx : resIdx.start()]
        command = r"\lVert" if vertNum % 2 == 0 else r"\rVert"
        res2 += delimiter_command(command, resIdx)
        lastIdx = resIdx.end()
    res2 += res[lastIdx:]
    return res2


def convert_readme_to_qiita(target_dir):
    content = read_file(os.path.join(target_dir, "README.md"))

    images_json_path = os.path.join(target_dir, "images.json")
    links = load_json(images_json_path) if os.path.exists(images_json_path) else []

    lines = content.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError("README.md doesn't start with '# '")

    if len(lines) < 2 or lines[1].strip() != "":
        raise ValueError("README.md format is unexpected")

    lines = lines[2:]

    res = process_lines(lines, links, target_dir)
    res = replace_patterns(res)
    res = replace_vertical_bars(res)

    qiita_path = os.path.join(target_dir, "Qiita.md")

    if os.path.exists(qiita_path):
        if Path(qiita_path).read_bytes() == res.encode("utf-8"):
            return res
        os.chmod(qiita_path, 0o666)

    with open(qiita_path, "w", encoding="UTF-8", newline="\n") as f:
        f.write(res)
    os.chmod(qiita_path, 0o444)

    return res


def run_all() -> dict[str, str]:
    directories = sorted(d for d in REPO_ROOT.glob("20*") if d.is_dir())
    converted = {}
    for directory in directories:
        try:
            converted[directory.name] = convert_readme_to_qiita(directory)
        except Exception as e:
            print(f"Error converting {directory.name}: {e}")

    print(f"Converted {len(converted)}/{len(directories)} articles.")
    return converted


def main():
    converted = run_all()
    if not converted:
        raise SystemExit("No articles converted. Clipboard unchanged.")

    base_dir = str(REPO_ROOT)
    article = Path(recommend_directory(base_dir)).name
    answer = input(f"Copy {article}/Qiita.md to the clipboard? [Y/n] ")
    if answer.strip().lower() not in ("y", ""):
        date_str = input("Enter the date string (e.g., 20000101): ").strip()
        article = Path(get_target_directory(date_str, base_dir)).name

    if article not in converted:
        raise SystemExit(f"Conversion failed for {article}. Clipboard unchanged.")
    pyperclip.copy(converted[article])
    print(f"Copied {article}/Qiita.md to the clipboard.")


if __name__ == "__main__":
    main()
