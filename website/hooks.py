"""Build-time fixes applied to the manuscript without editing its files."""
import re

_FENCE = re.compile(r"^\s*(```|~~~)")
_INLINE_CODE = re.compile(r"(`+[^`]*`+)")


def _escape_c(text: str) -> str:
    # "<C>" (as in <C>ABCDE) would otherwise be treated as an unknown HTML tag
    # and disappear from the rendered page. Leave code spans untouched.
    parts = _INLINE_CODE.split(text)
    return "".join(p if p.startswith("`") else p.replace("<C>", "&lt;C&gt;") for p in parts)


def on_page_markdown(markdown, page, config, files):
    out, in_fence = [], False
    for line in markdown.split("\n"):
        if _FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        out.append(line if in_fence else _escape_c(line))
    return "\n".join(out)
