import re
from pathlib import Path
from typing import Any

from tree_sitter import Parser

try:
    from tree_sitter_languages import get_parser  # type: ignore
except Exception:  # pragma: no cover - optional parser helper
    try:
        from tree_sitter_language_pack import get_parser  # type: ignore
    except Exception:
        get_parser = None


class ASTService:
    """
    Tree-sitter wrapper with regex fallback so local prototype works even if
    language grammars are unavailable on a machine.
    """

    EXTENSION_LANGUAGE = {
        ".py": "python",
        ".js": "javascript",
        ".ts": "typescript",
        ".tsx": "tsx",
        ".java": "java",
        ".go": "go",
        ".rs": "rust",
        ".php": "php",
        ".c": "c",
        ".cpp": "cpp",
    }

    def __init__(self) -> None:
        self._parser_cache: dict[str, Parser] = {}

    def _parser_for_file(self, file_path: str) -> Parser | None:
        extension = Path(file_path).suffix.lower()
        language = self.EXTENSION_LANGUAGE.get(extension)
        if not language or get_parser is None:
            return None
        if language not in self._parser_cache:
            try:
                self._parser_cache[language] = get_parser(language)
            except Exception:
                return None
        return self._parser_cache.get(language)

    def _walk_tree(self, node: Any) -> tuple[int, list[str]]:
        stack = [node]
        function_count = 0
        suspicious: list[str] = []
        suspicious_keywords = {
            "eval",
            "exec",
            "subprocess",
            "system",
            "pickle",
            "deserialize",
        }
        while stack:
            current = stack.pop()
            node_type = getattr(current, "type", "")
            if "function" in node_type or "method" in node_type:
                function_count += 1
            for keyword in suspicious_keywords:
                if keyword in node_type:
                    suspicious.append(keyword)
            children = getattr(current, "children", [])
            stack.extend(children)
        return function_count, sorted(set(suspicious))

    def analyze_code(self, file_path: str, content: str) -> dict[str, Any]:
        parser = self._parser_for_file(file_path)
        regex_hits = re.findall(
            r"\b(eval|exec|subprocess\.Popen|os\.system|pickle\.loads)\b",
            content,
            flags=re.IGNORECASE,
        )
        if not parser:
            return {
                "function_count": len(re.findall(r"\bdef\b|\bfunction\b|\bfunc\b", content)),
                "dangerous_calls": sorted(set(regex_hits)),
                "parser": "regex-fallback",
            }

        try:
            tree = parser.parse(bytes(content, "utf-8"))
            fn_count, suspicious_nodes = self._walk_tree(tree.root_node)
            return {
                "function_count": fn_count,
                "dangerous_calls": sorted(set(regex_hits + suspicious_nodes)),
                "parser": "tree-sitter",
            }
        except Exception:
            return {
                "function_count": len(re.findall(r"\bdef\b|\bfunction\b|\bfunc\b", content)),
                "dangerous_calls": sorted(set(regex_hits)),
                "parser": "regex-fallback",
            }


ast_service = ASTService()
