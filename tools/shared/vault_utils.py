"""Shared vault utilities — extracted from vault-scan.py."""
import os
import re
from pathlib import Path
from collections import defaultdict

VAULT_ROOT = Path(__file__).resolve().parent.parent.parent

EXCLUDE_DIRS = {".obsidian", ".git", ".claude", ".claudian", "node_modules", ".trash", "tools"}
ATTACHMENT_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf", ".mp3", ".mp4", ".wav", ".mov", ".zip"}
DOC_FILES = {"CLAUDE.md", "CHANGELOG.md", "lint-guide.md", "query-guide.md", "learning-skill.md"}

SYSTEM_STATE = VAULT_ROOT / "dashboard/系统状态.md"
JOURNAL_DIR = VAULT_ROOT / "journal/daily"
LEARNING_ROOT = VAULT_ROOT / "learning"


def strip_code_blocks(text: str) -> str:
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = re.sub(r'`[^`]+`', '', text)
    return text


def find_md_files(root: Path = None) -> list[Path]:
    """Find all .md files in vault, excluding system dirs."""
    if root is None:
        root = VAULT_ROOT
    files = []
    for f in root.rglob("*.md"):
        if any(part in EXCLUDE_DIRS for part in f.relative_to(root).parts):
            continue
        files.append(f)
    return files


def find_attachments(root: Path = None) -> list[Path]:
    if root is None:
        root = VAULT_ROOT
    files = []
    for f in root.rglob("*"):
        if f.suffix.lower() in ATTACHMENT_EXTS:
            if any(part in EXCLUDE_DIRS for part in f.relative_to(root).parts):
                continue
            files.append(f)
    return files


def parse_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    """Parse YAML frontmatter. Returns (data, body, error)."""
    if not text.startswith("---"):
        return None, text, None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text, "Frontmatter 未闭合"
    try:
        import yaml
        data = yaml.safe_load(parts[1])
    except ImportError:
        data = _parse_simple_yaml(parts[1])
    except Exception as e:
        return None, parts[2], f"YAML 解析错误: {e}"
    return data if isinstance(data, dict) else {}, parts[2], None


def read_frontmatter(filepath: Path) -> dict | None:
    """Read and parse frontmatter from a file. Returns dict or None."""
    text = filepath.read_text(encoding="utf-8", errors="ignore")
    data, _, _ = parse_frontmatter(text)
    return data


def write_frontmatter(filepath: Path, fm: dict, body: str) -> None:
    """Write frontmatter + body back to file."""
    try:
        import yaml
        fm_text = yaml.dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, indent=2)
    except ImportError:
        fm_text = _dump_simple_yaml(fm)
    content = f"---\n{fm_text.strip()}\n---\n{body}"
    filepath.write_text(content, encoding="utf-8")


def _dump_simple_yaml(data: dict) -> str:
    """Simple YAML serializer for flat+list structures."""
    lines = []
    for key, value in data.items():
        if isinstance(value, list):
            lines.append(f"{key}:")
            for item in value:
                if isinstance(item, dict):
                    lines.append(f"  - {_dump_inline_dict(item)}")
                else:
                    lines.append(f'  - "{item}"')
        elif isinstance(value, dict):
            lines.append(f"{key}:")
            for k, v in value.items():
                lines.append(f'  {k}: {_format_yaml_value(v)}')
        elif isinstance(value, bool):
            lines.append(f"{key}: {str(value).lower()}")
        elif isinstance(value, (int, float)):
            lines.append(f"{key}: {value}")
        else:
            lines.append(f'{key}: "{value}"')
    return "\n".join(lines)


def _dump_inline_dict(d: dict) -> str:
    parts = []
    for k, v in d.items():
        parts.append(f"{k}: {_format_yaml_value(v)}")
    return "{" + ", ".join(parts) + "}"


def _format_yaml_value(v) -> str:
    if isinstance(v, bool):
        return str(v).lower()
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, list):
        return "[" + ", ".join(f'"{x}"' for x in v) + "]"
    return f'"{v}"'


def _parse_simple_yaml(text: str) -> dict:
    """Simple YAML parser for flat key:value and list structures."""
    result = {}
    current_key = None
    current_list = []
    in_list = False
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" in stripped and not stripped.startswith("- "):
            if in_list and current_key:
                result[current_key] = current_list
                current_list = []
                in_list = False
            key, _, val = stripped.partition(":")
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if not val:
                in_list = True
                current_key = key
                current_list = []
            else:
                result[key] = _cast_value(val)
        elif stripped.startswith("- ") and in_list:
            current_list.append(stripped[2:].strip().strip('"').strip("'"))
    if in_list and current_key:
        result[current_key] = current_list
    return result


def _cast_value(val: str):
    if val.lower() in ("true", "false"):
        return val.lower() == "true"
    try:
        return int(val)
    except ValueError:
        pass
    try:
        return float(val)
    except ValueError:
        pass
    return val


def extract_wikilinks(text: str) -> list[tuple[str, str, bool]]:
    """Extract wikilinks. Returns [(full_match, target, is_embed), ...]."""
    pattern = r'(!?)\[\[([^\]#|]+)(?:[#|][^\]]*)?\]\]'
    links = []
    for m in re.finditer(pattern, text):
        is_embed = m.group(1) == "!"
        target = m.group(2).strip().rstrip("\\")
        links.append((m.group(0), target, is_embed))
    return links


def build_file_index(md_files: list[Path], attachment_paths: list[Path]) -> dict:
    """Build unified file index: relpath + basename -> Path."""
    all_files = set(md_files) | set(attachment_paths)
    index = {
        "by_relpath": {},
        "by_basename": defaultdict(list),
        "by_relpath_noext": {},
    }
    for f in all_files:
        rel = str(f.relative_to(VAULT_ROOT)).replace("\\", "/")
        index["by_relpath"][rel.lower()] = f
        index["by_basename"][f.stem].append(f)
        rel_noext = os.path.splitext(rel)[0].lower()
        index["by_relpath_noext"][rel_noext] = f
    return index


def resolve_link(link_target: str, source_file: Path, file_index: dict) -> Path | str | None:
    """Resolve a wikilink target. Returns Path, 'DIR', or None."""
    target = link_target.strip()

    for root in [VAULT_ROOT, VAULT_ROOT / "zhishiku", VAULT_ROOT / "learning"]:
        if (root / target).is_dir():
            return "DIR"
    if (source_file.parent / target).is_dir():
        return "DIR"

    target_lower = target.lower().replace("\\", "/")

    try:
        normalized = (source_file.parent / target).resolve().relative_to(VAULT_ROOT)
        normalized_str = str(normalized).replace("\\", "/")
        normalized_lower = normalized_str.lower()
        if normalized.exists():
            return normalized
    except (ValueError, OSError):
        normalized_lower = None

    search_keys = [target_lower]
    if normalized_lower:
        search_keys.append(normalized_lower)
    for prefix in ["", "zhishiku/", "learning/"]:
        for sk in search_keys:
            key = (prefix + sk).lstrip("/")
            for k in [key, key + ".md"]:
                if k in file_index["by_relpath"]:
                    return file_index["by_relpath"][k]
                if k in file_index["by_relpath_noext"]:
                    return file_index["by_relpath_noext"][k]

    candidates = []
    source_dir = source_file.parent
    for stem, files in file_index["by_basename"].items():
        if stem.lower() == target_lower:
            candidates.extend(files)
        elif stem.lower().endswith(target_lower):
            candidates.extend(files)
    if not candidates:
        for stem, files in file_index["by_basename"].items():
            if target_lower in stem.lower():
                candidates.extend(files)

    if candidates:
        if len(candidates) == 1:
            return candidates[0]
        same_dir = [c for c in candidates if c.parent == source_dir]
        return same_dir[0] if same_dir else candidates[0]

    return None
