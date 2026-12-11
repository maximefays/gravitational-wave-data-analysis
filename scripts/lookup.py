#!/usr/bin/env python3
"""Find individual records in the installed gravitational-wave skill (stdlib only)."""
import argparse
import json
import math
import posixpath
import re
import textwrap
import unicodedata
from collections import Counter
from dataclasses import dataclass
from itertools import islice
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF = Path("references")
METHOD = REF / "methodology"
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
IDENTIFIER = re.compile(r"(?:[a-z][a-z0-9]*-)+[0-9]{3}|(?:paper|doc|supp|thesis)-[a-z0-9-]+", re.I)
STOP = set("a an and are as at by for from how in is it of on or the to what with".split())


@dataclass
class Record:
    key: str
    title: str
    path: Path
    excerpt: str
    sources: str
    labels: str = ""
    line: int = 0
    details: str = ""


def words(value):
    """Fold accents, equivalent spellings and common GW search notation."""
    value = unicodedata.normalize("NFKD", value.casefold())
    value = "".join(c for c in value if not unicodedata.combining(c))
    value = re.sub(r"\\(?:mathrm|rm|mathcal)\b\s*", "", value)
    value = value.translate(str.maketrans("", "", "{}$\\"))
    value = re.sub(r"\bh[\s_]*rss\b", "hrss", value)
    value = re.sub(r"\b(machine[- ]learning|neural[- ]networks?|learned)\b", "ml", value)
    value = re.sub(r"\btwo[- ]site\b", "two detector", value)
    value = re.sub(r"\bcalibrat(?:e|ed|ing|ion)\b", "calibration", value)
    value = re.sub(r"\bnormali[sz](?:e|ed|ing|ation)\b", "normalization", value)
    value = re.sub(r"\b(efficiencies|efficiency)\b", "efficiency", value)
    value = re.sub(r"\b(\d+)\s*%", r"\1percent", value)
    tokens = re.findall(r"[^\W_]+", value)
    return [t[:-1] if len(t) > 4 and t.endswith("s") and not t.endswith(("ss", "is")) else t
            for t in tokens if t not in STOP]


def rows(path):
    with (ROOT / path).open(encoding="utf-8") as handle:
        for line in handle:
            yield json.loads(line)


def portable_links(value, directory):
    def rebase(match):
        label, href = match.groups()
        if "://" not in href:
            href = posixpath.normpath((directory / href).as_posix())
        return f"[{label}]({href})"

    return LINK.sub(rebase, value)


def glossary():
    path = METHOD / "GLOSSARY.md"
    section = None
    references = []
    with (ROOT / path).open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if line.startswith("## "):
                section = line[3:].strip()
                references = []
            elif section and line.startswith("| ") and not line.startswith("| Term and aliases |"):
                title, definition = line.strip().strip("|").split("|", 1)
                yield Record(title.strip(), "", path, portable_links(definition.strip(), METHOD),
                             " · ".join(references), line=number)
            elif section and not line.startswith("|"):
                # Include each section citation, with its precise locator and edition.
                # Inline citations in individual definitions remain in the excerpt.
                for match in LINK.finditer(line):
                    references.append(portable_links(match.group(), METHOD))


def bibliography():
    path = REF / "sources.md"
    keys = json.loads((ROOT / "assets/publication-keys.json").read_text(encoding="utf-8"))
    # Stop at the next heading, skipping reciprocal links to scientific entries.
    with (ROOT / path).open(encoding="utf-8") as handle:
        record = None
        for number, line in enumerate(handle, 1):
            if line.startswith("#"):
                if record:
                    yield record
                record = None
                if line.startswith("## "):
                    key = line[3:].strip()
                    fields = keys.get(key, {})
                    labels = "\n".join(fields.get("authors", []) +
                                      [fields.get("doi") or "", fields.get("arxiv_id") or ""])
                    record = Record(key, "", path, "", "", labels, number)
            elif record and line.strip() and not line.startswith("- "):
                if not record.excerpt:
                    record.excerpt = line.strip()
                else:
                    record.sources = (record.sources + " " + line.strip()).strip()
        if record:
            yield record


def relationships(query, direction):
    path = REF / "relationships.jsonl"
    endpoints = ("source", "target") if direction == "either" else (direction,)
    implementation_paths = {
        label.split(" — ")[0]: posixpath.normpath((REF / href).as_posix())
        for label, href in LINK.findall((ROOT / REF / "experiments.md").read_text(encoding="utf-8"))
        if label.startswith("IMPL-")
    }
    for number, edge in enumerate(rows(path), 1):
        if any(edge[k].casefold() == query.casefold() for k in endpoints):
            source, target = edge["source"], edge["target"]
            paths = [implementation_paths.get(key, f"{REF.as_posix()}/{key}.md") for key in (source, target)]
            yield Record(f"{source} {edge['type']} {target}", "", path, edge["conditions"],
                         "Endpoints · " + " · ".join(paths), line=number)


def concepts(query):
    terms = set(words(query))
    exact_id = IDENTIFIER.fullmatch(query)
    evidence = {r["id"]: r for r in rows(REF / "evidence.jsonl")}
    for path in sorted((ROOT / REF).glob("domain-*.md")):
        for section in path.read_text(encoding="utf-8").split("\n## ")[1:]:
            heading, summary, names, *_ = section.strip().split("\n\n")
            title, filename = LINK.fullmatch(heading).groups()
            key, aliases = names.split(" · ", 1)
            if exact_id and key.casefold() != query.casefold():
                continue
            row = evidence[key]
            # Consult a concept body only after its catalogue metadata matches.
            detail = ""
            if not exact_id and terms.intersection(words(" ".join((key, title, aliases, summary)))):
                body = (ROOT / REF / filename).read_text(encoding="utf-8").split("---", 2)[2]
                detail = body.split("\n## Analysis workflows")[0]
            yield Record(key, title, REF / filename, summary,
                         ", ".join(row["sources"]) + " · " + row["status"], aliases, details=detail)


def failures(query):
    failure_id = query.upper().startswith("FAIL-") and IDENTIFIER.fullmatch(query)
    catalog = (ROOT / REF / "failures.md").read_text(encoding="utf-8")
    for line in catalog.splitlines():
        if line.startswith("- "):
            link = LINK.match(line, 2)
            title, filename = link.groups()
            path = REF / filename
            if failure_id and path.stem.casefold() != query.casefold():
                continue
            _, front, detail = (ROOT / path).read_text(encoding="utf-8").split("---", 2)
            sources = re.findall(r"\bPAPER-[A-Z0-9-]+", front)
            related = re.findall(r"\b[A-Z][A-Z0-9-]+-\d{3}\b", front)
            yield Record(path.stem, title, path, line[link.end():].lstrip(". "),
                         ", ".join(sources), " ".join(related), details=detail)


def workflows(query):
    query_words = set(words(query))
    catalog = list(rows(METHOD / "index.jsonl"))
    exact = [row for row in catalog if row["id"].casefold() == query.casefold()]
    for row in exact or catalog:
        if row["id"] in {"GLOSSARY", "REPORTING"}:
            continue
        path = METHOD / row["path"]
        body = (ROOT / path).read_text(encoding="utf-8")
        offset = body.index("---\n", 4) + 4
        paragraphs = []
        for number, line in enumerate(body[offset:].splitlines(), body[:offset].count("\n") + 1):
            if line.startswith("## Related references"):
                break
            if len(line) > 80 and not line.startswith("#"):
                # Labels are searchable. Linked filenames and URLs are not evidence of relevance.
                plain = LINK.sub(r"\1", line).strip(" |")
                paragraphs.append((number, plain))
        # Return a task-specific passage; retain its line number in the workflow.
        def relevance(item):
            terms = words(item[1])
            overlap = set(terms).intersection(query_words)
            # Table cells and bold lead-ins often name the decision this passage supports.
            lead = re.split(r" \||\.\*\*", item[1], maxsplit=1)
            label_matches = query_words.intersection(words(lead[0])) if len(lead) > 1 else set()
            return len(overlap) + 2 * len(label_matches), sum(min(terms.count(t), 3) for t in overlap)

        number, passage = max(paragraphs, key=relevance)
        headings = " ".join(line.lstrip("# ") for line in body.splitlines() if line.startswith("## "))
        labels = " ".join([headings, *row["concepts"]])
        sources = row["sources"] + row.get("supporting_sources", [])
        yield Record(row["id"], row["title"], path, passage, ", ".join(sources), labels, line=number)


def search(records, query, mode):
    terms = words(query)
    if not terms:
        return []
    query_words = set(terms)
    # Exact identifiers and glossary aliases should return only their own records.
    exact = [r for r in records if r.key.casefold() == query.casefold() or
             (mode == "glossary" and any(words(a) == terms for a in r.key.split(","))) or
             (mode == "failure" and query.upper() in r.labels.split())]
    if exact or IDENTIFIER.fullmatch(query):
        return exact

    fields = []
    frequency = Counter()
    for r in records:
        title = set(words(r.key + " " + r.title))
        labels = set(words(r.labels))
        body = set(words(r.excerpt + " " + r.details + (" " + r.sources if mode == "bibliography" else "")))
        fields.append((title, labels, body))
        frequency.update((title | labels | body) & query_words)
    weights = {t: 1 + math.log((len(records) + 1) / (frequency[t] + 1)) for t in terms}
    scored = []
    pairs = set(zip(terms, terms[1:]))
    required = len(query_words) if mode == "bibliography" else math.ceil(len(query_words) / 2)
    for r, (title, labels, body) in zip(records, fields):
        overlap = query_words & (title | labels | body)
        if len(overlap) < required:
            continue
        if mode == "bibliography":
            # Keep each omitted author's name separate, even in a large collaboration.
            parts = [r.key, r.excerpt, r.sources, *r.labels.splitlines()]
            if not any(query_words.issubset(words(part)) for part in parts):
                continue
        score = sum(weights[t] * (4 if t in title else 3 if t in labels else 1) for t in overlap)
        # Reward coverage of the whole question and exact subject tokens in a
        # concept identifier (e.g. DSP-PSD-001 vs. a paper merely mentioning PSD).
        score *= (len(overlap) / len(query_words)) ** 2
        if mode in {"concept", "workflow", "failure"}:
            score += sum(2 * weights[t] for t in overlap.intersection(words(r.key)))
            # A compound such as "long-duration" or "two detector" in the
            # catalogue is stronger evidence than scattered words in a body.
            metadata = (r.title, r.labels, r.excerpt if mode != "workflow" else "")
            for field_weight, field in zip((5, 2, 2), metadata):
                tokens = words(field)
                matched_pairs = pairs.intersection(zip(tokens, tokens[1:]))
                score += sum(weights[a] + weights[b] for a, b in matched_pairs) * field_weight
        scored.append((score, r))
    scored.sort(key=lambda hit: -hit[0])
    # Each bibliography hit already matches a complete query within one field.
    # Preserve all such hits up to --limit, including authors absent from paper IDs.
    if mode == "bibliography":
        return [r for _, r in scored]
    return [r for score, r in scored if score >= 0.75 * scored[0][0]]


def snippet(passage, query):
    # Begin at a matching sentence so a long opening formula does not hide the hit.
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z*])", passage)
    terms = set(words(query))
    start = max(range(len(sentences)), key=lambda i: len(terms.intersection(words(sentences[i]))))
    excerpt = " ".join(sentences[start:])
    return textwrap.shorten(excerpt, width=370, placeholder=" …")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["glossary", "bibliography", "relationship", "concept",
                                         "workflow", "failure"])
    parser.add_argument("query", nargs="+", help="term, phrase, publication or concept identifier")
    parser.add_argument("--limit", type=int, default=5, help="maximum results (default 5)")
    parser.add_argument("--direction", choices=["either", "source", "target"],
                        help="relationship endpoint (default either)")
    args = parser.parse_args()
    query = " ".join(args.query).strip()
    if args.limit < 1 or not query:
        parser.error("supply a nonempty query and a positive result limit")
    if args.direction and args.mode != "relationship":
        parser.error("--direction applies to relationship lookup")
    if args.mode == "relationship":
        results = relationships(query, args.direction or "either")
    else:
        if args.mode == "bibliography":
            query = re.sub(r"^(?:(?:doi|arxiv):\s*|https?://(?:doi\.org/|arxiv\.org/abs/))", "", query, flags=re.I)
        loaders = dict(glossary=glossary, bibliography=bibliography, concept=lambda: concepts(query),
                       failure=lambda: failures(query), workflow=lambda: workflows(query))
        results = search(list(loaders[args.mode]()), query, args.mode)
    found = False
    for result in islice(results, args.limit):
        if found:
            print()
        found = True
        print(result.key + (" — " + result.title if result.title else ""))
        print(result.path.as_posix() + (f":{result.line}" if result.line else ""))
        if args.mode == "workflow":
            print(snippet(result.excerpt, query))
        else:
            print(result.excerpt)
        print(result.sources)
    if not found:
        print("No matching records.")


if __name__ == "__main__":
    main()
