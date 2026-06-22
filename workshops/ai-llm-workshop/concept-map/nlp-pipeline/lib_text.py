"""Stdlib text utilities for corpus + NLP pipeline."""
from __future__ import annotations

import html
import re
from html.parser import HTMLParser
from pathlib import Path

STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for", "of",
    "with", "by", "from", "as", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "could", "should",
    "may", "might", "must", "shall", "can", "need", "this", "that", "these", "those",
    "it", "its", "they", "them", "their", "we", "you", "your", "our", "not", "no",
    "yes", "if", "then", "than", "when", "where", "which", "who", "whom", "what",
    "how", "why", "all", "each", "every", "both", "few", "more", "most", "other",
    "some", "such", "only", "own", "same", "so", "too", "very", "just", "also",
    "into", "over", "after", "before", "between", "through", "during", "without",
    "within", "about", "above", "below", "up", "down", "out", "off", "again",
    "further", "once", "here", "there", "any", "both", "each", "few", "more",
    "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same",
    "than", "too", "very", "using", "use", "used", "like", "one", "two", "new",
    "get", "make", "way", "see", "know", "take", "come", "give", "look", "want",
    "example", "flow", "pattern", "see", "note", "section", "chapter", "guide",
}

# Multi-word tech terms to detect in text (longest first)
PHRASE_LEXICON = [
    "Model Context Protocol",
    "Retrieval Augmented Generation",
    "Retrieval-Augmented Generation",
    "Chain-of-Thought",
    "Chain of Thought",
    "Function Calling",
    "Tool Calling",
    "In-Context Learning",
    "Agentic RAG",
    "OpenAI",
    "Anthropic",
    "DeepSeek",
    "LangChain",
    "LlamaIndex",
    "LangGraph",
    "Vector Database",
    "Vector Store",
    "Expert System",
    "Machine Learning",
    "Deep Learning",
    "Scaling Laws",
    "Constitutional AI",
    "ReAct",
    "RLHF",
    "GPT-3",
    "GPT-4",
    "ChatGPT",
    "Claude",
    "Gemini",
    "Llama",
    "MCP",
    "RAG",
    "Embedding",
    "Transformer",
    "Mixtral",
    "MoE",
    "LoRA",
    "QLoRA",
    "HyDE",
    "GraphRAG",
    "CrewAI",
    "AutoGen",
    "vLLM",
    "Ollama",
    "Pinecone",
    "Milvus",
    "Weaviate",
    "Chroma",
    "FAISS",
    "Harness",
]

PHRASE_LEXICON.sort(key=len, reverse=True)

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9+./-]*(?:\s+[A-Za-z][A-Za-z0-9+./-]*){0,3}")
GLOSSARY_HEADING_RE = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)
BOLD_RE = re.compile(r"\*\*([^*]+?)\*\*")
CJK_RE = re.compile(r"[\u4e00-\u9fff]+")


def slugify(text: str) -> str:
    t = text.strip().lower()
    t = re.sub(r"[^\w\s-]", "", t, flags=re.UNICODE)
    t = re.sub(r"\s+", "-", t).strip("-")
    return t[:48] or "term"


class _HTMLText(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self._skip = False

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in ("script", "style", "nav", "footer", "header"):
            self._skip = True

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style", "nav", "footer", "header", "p", "div", "br", "li"):
            self._skip = False
            if tag in ("p", "div", "br", "li"):
                self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self._skip:
            self.parts.append(data)


def html_to_text(raw: str) -> str:
    p = _HTMLText()
    p.feed(raw)
    text = html.unescape("".join(p.parts))
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def split_paragraphs(text: str) -> list[str]:
    parts = re.split(r"\n\s*\n+", text)
    return [normalize_whitespace(p) for p in parts if len(p) > 40]


def extract_glossary_terms(md: str) -> list[dict]:
    """Parse ### Heading glossary entries (Microsoft-style)."""
    terms: list[dict] = []
    for m in GLOSSARY_HEADING_RE.finditer(md):
        title = m.group(1).strip()
        if len(title) < 2 or title in ("A", "B", "C"):
            continue
        start = m.end()
        next_h = GLOSSARY_HEADING_RE.search(md, start)
        end = next_h.start() if next_h else len(md)
        body = md[start:end].strip()
        if CJK_RE.search(title) and not re.search(r"[A-Za-z]{2,}", title):
            continue
        if re.search(r"[（(][MSA][）)]|备料|§|速查", title):
            continue
        if len(title) > 36:
            continue
        terms.append(
            {
                "term": title,
                "id": slugify(title),
                "source": "glossary_heading",
                "snippet": normalize_whitespace(body)[:240],
            }
        )
    return terms


def extract_bold_terms(md: str) -> list[str]:
    out: list[str] = []
    for m in BOLD_RE.finditer(md):
        t = strip_md_cell(m.group(1))
        if 2 <= len(t) <= 48 and not is_sentence_like(t):
            out.append(t)
    return out


def strip_md_cell(cell: str) -> str:
    cell = re.sub(r"（[^）]+）", "", cell)
    cell = re.sub(r"\([^)]*\)", "", cell)
    return normalize_whitespace(cell)


def is_sentence_like(text: str) -> bool:
    if len(text) > 42:
        return True
    if re.search(r"[。；？！.]{1}", text):
        return True
    if text.count("，") >= 2 or text.count(",") >= 3:
        return True
    return False


def find_phrases_in_text(text: str) -> set[str]:
    found: set[str] = set()
    low = text
    for phrase in PHRASE_LEXICON:
        if phrase.lower() in low.lower():
            found.add(phrase)
    return found


def tokenize_keywords(text: str) -> list[str]:
    """Single-token keywords (ASCII) from text."""
    words = re.findall(r"\b[A-Za-z][A-Za-z0-9+#.-]{1,}\b", text)
    out: list[str] = []
    for w in words:
        wl = w.lower()
        if wl in STOPWORDS or len(wl) < 3:
            continue
        if wl.isdigit():
            continue
        out.append(w)
    return out


def tf_idf_top_terms(docs: list[str], top_k: int = 40) -> list[tuple[str, float]]:
    """Pure-Python TF-IDF over keyword tokens."""
    doc_tokens: list[list[str]] = []
    df: dict[str, int] = {}
    for doc in docs:
        toks = list(dict.fromkeys(tokenize_keywords(doc)))
        doc_tokens.append(toks)
        for t in toks:
            df[t] = df.get(t, 0) + 1
    n = len(docs) or 1
    scores: dict[str, float] = {}
    for toks in doc_tokens:
        if not toks:
            continue
        tf: dict[str, int] = {}
        for t in toks:
            tf[t] = tf.get(t, 0) + 1
        for t, c in tf.items():
            idf = 1.0 + (n / (1 + df.get(t, 0)))
            scores[t] = scores.get(t, 0) + (c / len(toks)) * idf
    ranked = sorted(scores.items(), key=lambda x: -x[1])
    return ranked[:top_k]


def cooccurrence_edges(
    paragraphs: list[str],
    term_sets: list[set[str]],
    min_count: int = 2,
) -> list[tuple[str, str, int]]:
    """Count term pairs co-occurring in same paragraph."""
    pair_count: dict[tuple[str, str], int] = {}
    for para, terms in zip(paragraphs, term_sets, strict=False):
        items = sorted(terms, key=str.lower)
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                a, b = items[i], items[j]
                if a == b:
                    continue
                key = (a, b) if a < b else (b, a)
                pair_count[key] = pair_count.get(key, 0) + 1
    return [(a, b, c) for (a, b), c in pair_count.items() if c >= min_count]
