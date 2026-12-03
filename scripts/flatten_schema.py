"""Flatten include_files/FundsXML4.xsd (with all xs:include, recursively) into the production FundsXML4.xsd.

    python3 scripts/flatten_schema.py            # writes FundsXML4.xsd next to include_files/
    python3 scripts/flatten_schema.py . out.xsd  # repository folder and output file

Needs lxml.
Order: the imports, the global elements (FundsXML4 first), complex types, simple types, then any other
component kind, each group sorted by name without case. Every component is copied as it is in its module.
"""
import re
import sys
from pathlib import Path

from lxml import etree

XS = "http://www.w3.org/2001/XMLSchema"
Q = lambda n: f"{{{XS}}}{n}"
KIND_ORDER = ["element", "complexType", "simpleType"]


def collect(path: Path, seen: set, comps: list, imports: dict, nsmap: dict):
    path = path.resolve()
    if path in seen:
        return
    seen.add(path)
    root = etree.parse(str(path)).getroot()
    for p, uri in root.nsmap.items():
        if p in nsmap and nsmap[p] != uri:
            raise SystemExit(f"prefix {p} bound to {nsmap[p]} and {uri}")
        nsmap[p] = uri
    for c in root:
        if not isinstance(c.tag, str):
            continue
        if c.tag == Q("include"):
            collect(path.parent / c.get("schemaLocation"), seen, comps, imports, nsmap)
        elif c.tag == Q("import"):
            imports.setdefault(c.get("namespace"), Path(c.get("schemaLocation")).name)
        elif c.tag in (Q("redefine"), Q("override")):
            raise SystemExit(f"{path.name}: {etree.QName(c).localname} is not supported")
        else:
            comps.append((etree.QName(c).localname, c.get("name"), c, path.name))


def text_of(el) -> str:
    s = etree.tostring(el, encoding="unicode", with_tail=False)
    head_end = s.index(">")
    head = re.sub(r'\s+xmlns(:\w+)?="[^"]*"', "", s[:head_end])
    return head + s[head_end:]


def main():
    repo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else repo / "FundsXML4.xsd"
    comps, imports, nsmap = [], {}, {}
    collect(repo / "include_files" / "FundsXML4.xsd", set(), comps, imports, nsmap)
    keys = {}
    for kind, name, _, f in comps:
        k = (kind, name)
        if k in keys:
            raise SystemExit(f"{kind} {name} in {keys[k]} and {f}")
        keys[k] = f
    for ns, loc in imports.items():
        if not (repo / loc).exists():
            raise SystemExit(f"imported {loc} is missing next to the flattened schema")

    def order(c):
        kind, name = c[0], c[1] or ""
        rank = KIND_ORDER.index(kind) if kind in KIND_ORDER else len(KIND_ORDER)
        return (rank, kind, name != "FundsXML4", name.lower(), name)

    comps.sort(key=order)
    attrs = 'elementFormDefault="qualified" attributeFormDefault="unqualified" vc:minVersion="1.1"'
    decls = " ".join(f'xmlns:{p}="{u}"' if p else f'xmlns="{u}"' for p, u in sorted(nsmap.items(), key=lambda x: x[0] or ""))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             "<!-- Generated from include_files/FundsXML4.xsd and the modules it includes. Edit the modules, "
             "then regenerate this file. -->",
             f"<xs:schema {decls} {attrs}>"]
    for ns, loc in imports.items():
        lines.append(f'\t<xs:import namespace="{ns}" schemaLocation="{loc}"/>')
    for _, _, el, _ in comps:
        lines.append("\t" + text_of(el))
    lines.append("</xs:schema>")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{out}: {len(comps)} components from {len(set(f for *_, f in comps))} modules, imports {list(imports)}")


if __name__ == "__main__":
    main()
