# Steno Memory

### What if AI memory systems borrowed from the oldest real-time compression system humans ever built?

---

Court reporters have solved high-fidelity, real-time information compression for over a century. They capture human speech, every word, every pause, every objection, in a structured shorthand that compresses by 7–10x and is deterministically expandable back to readable transcript. This system is used in courts, legislatures, and legal proceedings worldwide.

AI memory research has largely overlooked this lens.

**Steno Memory** is a specification and reference implementation for a **reversible semantic shorthand** layer designed to sit between raw conversation and long-term AI memory. It is not a replacement for readable knowledge files. It is not a secret AI language. It is an internal compression format, with a codebook and a deterministic decode path, for the massive amount of interaction residue that is currently either thrown away or carried forward as expensive verbose prose.

---

## The Problem

Most AI memory approaches focus on retrieval or storage:

| Approach | Strength | Weakness |
|----------|----------|----------|
| Larger context windows | More fits | Doesn't solve cost at scale |
| RAG / vector retrieval | Good recall | Opaque, no audit trail |
| Rolling summaries | Readable | Verbose, lossy, expensive to carry |
| Graph memory | Preserves relationships | Not token-efficient for carry-forward |
| Provider-native memory | Convenient | Vendor lock-in, no portability |
| Latent compression | Compact | Completely opaque |

One underexplored layer is the **representation layer**.

Between raw conversation and permanent knowledge, there is a massive middle tier of context:

- Session carry-forward state
- Back-and-forth interaction residue
- Compacted working memory
- Medium-value context too expensive to keep in full prose
- Repeated entities, states, and decisions

This middle tier is **too useful to discard, too expensive to keep verbatim, and not important enough to promote into formal documentation.**

---

## The Proof

We tested this on a real 27-page scientific paper (Bai et al. 2026, *Movement Ecology*).

Three representations of the same document:

| Format | Tokens | % of Raw | Compression |
|--------|--------|----------|-------------|
| **Raw PDF text** | 14,511 | 100% | 1x |
| **Markdown prose** | 3,332 | 23.0% | 4.4x |
| **Steno shorthand** | 1,930 | 13.3% | 7.5x |

**The steno version is 7.5x smaller than raw text and 1.7x smaller than clean markdown, designed to preserve all recorded data points, statistical results, and method parameters.**

The steno format is deterministically expandable. Open `examples/03_steno_version.md` and compare it against `examples/02_markdown_version.md`. The facts decode back under codebook assumptions.

> The insight isn't the compression ratio. It's that this problem was solved in another domain and AI memory research hasn't borrowed from it yet.

---

## Why This Matters

The compression ratio is not the point. The point is the combination:

| Property | Embeddings / Latents | Prose Summaries | **Steno** |
|----------|---------------------|-----------------|-----------|
| Compact | ✅ | ❌ | **✅** |
| Human-auditable | ❌ | ✅ | **✅** |
| Portable across systems | ❌ | ✅ | **✅** |
| Deterministically expandable | ❌ | ❌ | **✅** |

Plenty of systems achieve **compact + opaque**. Plenty achieve **readable + expensive**. Very few even attempt **compact + inspectable + portable**. That's the gap steno occupies.

You can open a steno file, read it, verify it's correct, move it between providers, inject it into any context window, and expand it back to prose, all without proprietary tooling or model-specific infrastructure.

---

## How It Works

### Three-Layer Architecture

```text
┌─────────────────────────────────────────────────┐
│ Layer 1: Durable Human-Readable Memory          │
│ ─────────────────────────────────────────────── │
│ Markdown / wiki / journals / project docs       │
│ Important decisions, curated knowledge,         │
│ legal records, project state humans inspect     │
├─────────────────────────────────────────────────┤
│ Layer 2: Compressed Internal Memory ← THIS      │
│ ─────────────────────────────────────────────── │
│ Court-reporter-inspired semantic shorthand      │
│ Session carry-forward, interaction residue,     │
│ compaction artifacts, repeated entity state     │
├─────────────────────────────────────────────────┤
│ Layer 3: Expansion / Decode Layer               │
│ ─────────────────────────────────────────────── │
│ Shorthand → plain English / markdown /          │
│ structured records via codebook + rules         │
└─────────────────────────────────────────────────┘
```

### Steno Format Anatomy

Every steno document has three parts:

**1. Codebook**: abbreviation definitions, always at the top.

```md
## CODEBOOK
- SP: species (*R. labralis*)
- LW: Lévy walk
- TPL: truncated power-law
- Q: queen(s)
- W: worker(s)
- PB: physical blocking
```

**2. Structured shorthand**: compressed content using codebook symbols and dense notation.

```md
## CORE_FINDING
SP iso(N=1): both Q+W exhibit intrinsic LW templates
Q-μ=1.36±0.04 vs W-μ=1.08±0.03 (t₈=4.903,P<.01)
↑SD → PB truncates LW→BiEx multi-phasic dynamics
W retain mobility resilience; Q→rapid entrapment
```

**3. Deterministic decode path**: the codebook plus notation conventions make expansion mechanical, not inferential. The model doesn't “fill in” what it thinks was meant. It expands what was recorded.

### Design Principles

1. **Codebook-first.** Every abbreviation is defined before use. No ambiguity.
2. **High-fidelity reversible.** If a fact was worth recording, it should survive the round-trip under codebook expansion.
3. **Human-auditable.** A domain expert can read the steno and verify correctness without expansion.
4. **Hierarchical keys.** Sections use semantic headers like `## METHODS` and `## RESULTS` for navigability.
5. **Notation is conventional, not invented.** Arrow (→) for causation/transition, pipe (|) for delimiters, parentheses for stats, plus (+) for conjunction.

---

## Where This Fits

Steno Memory is not a replacement for other memory systems. It is a compression layer that works alongside them:

```text
┌──────────────────────────────────────────────────────┐
│ AI Memory Stack                                      │
│                                                      │
│ ┌─────────────┐ ┌──────────────┐ ┌──────────────┐    │
│ │ Markdown /  │ │ Steno        │ │ Graph /      │    │
│ │ Wiki        │ │ Shorthand    │ │ Relations    │    │
│ │             │ │              │ │              │    │
│ │ Durable     │ │ Compact      │ │ Dependency   │    │
│ │ readable    │ │ internal     │ │ & evidence   │    │
│ │ knowledge   │ │ memory       │ │ structure    │    │
│ └─────────────┘ └──────────────┘ └──────────────┘    │
│                                                      │
│ ┌─────────────────────────────────────────────────┐  │
│ │ Raw Logs, audit / history / replay              │  │
│ └─────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────┘
```

The strongest memory system uses **all four layers**, each doing what it's best at:

| Layer | Purpose | Token Cost | Auditability |
|-------|---------|------------|-------------|
| Markdown/Wiki | Human-readable durable knowledge | High | Full |
| **Steno** | **Compact carry-forward context** | **Low** | **High** |
| Graph/Relations | Dependency and evidence structure | Medium | Structural |
| Raw Logs | Audit trail and replay | Highest | Complete |

---

## Repository Structure

```text
steno-memory/
├── README.md
├── LICENSE
├── spec/
│   ├── STENO_SPEC.md
│   ├── CODEBOOK_CONVENTIONS.md
│   └── NOTATION_GUIDE.md
├── examples/
│   ├── 01_raw_pdftext.txt
│   ├── 02_markdown_version.md
│   ├── 03_steno_version.md
│   └── README.md
├── tools/
│   ├── token_counter.py
│   ├── steno_encoder_prompt.md
│   └── steno_decoder_prompt.md
├── benchmarks/
│   └── bai2026_results.md
└── .github/
    └── CONTRIBUTING.md
```

---

## Quick Start

### Run the benchmark yourself

```bash
git clone https://github.com/850Media/Steno-Memory.git
cd Steno-Memory
pip install tiktoken
python tools/token_counter.py
```

### Encode your own document

Use the system prompt in `tools/steno_encoder_prompt.md` with any LLM.

```text
Input: Any document, transcript, or conversation
Output: Steno-formatted compressed version with codebook
```

### Decode back to prose

Use the system prompt in `tools/steno_decoder_prompt.md`.

```text
Input: Steno document
Output: Full prose expansion using codebook definitions
```

---

## Why Court Reporters?

Court reporters solved **exactly this problem** over a century ago:

| Requirement | Court Reporting | AI Memory |
|------------|----------------|-----------|
| Capture high-bandwidth input in real time | ✅ | ✅ |
| Compress dramatically vs. longhand | ✅ 7–10x | ✅ 7.5x measured |
| High-fidelity reconstruction on demand | ✅ Legal record | ✅ Codebook + rules |
| Trained community understands the format | ✅ Stenographers | ✅ LLMs + domain experts |
| Standardized notation with known grammar | ✅ Steno theory | ✅ Spec + conventions |
| Works across domains | ✅ Any testimony | ✅ Any content |

The AI memory community is looking at compression through the lens of ML (embeddings, quantization) and software engineering (caching, summarization, retrieval). **The lens of established human information compression professions, court reporting, stenography, shorthand systems used since the 1800s, appears largely unexplored.**

---

## Status

This project is in **RFC / proof-of-concept** stage.

- [x] Core concept and specification
- [x] First benchmark (7.5x compression, high-fidelity reversibility)
- [x] Encoder/decoder prompt templates
- [x] Token counting tool
- [ ] Multi-document benchmark suite
- [ ] Domain-specific codebook libraries (legal, medical, technical)
- [ ] Integration examples with existing memory frameworks (MemGPT/Letta, Zep)
- [ ] Automated encode/decode fidelity scoring
- [ ] Round-trip loss measurement tooling

---

## Contributing

See `.github/CONTRIBUTING.md` for guidelines.

The most valuable contributions right now:

1. **Benchmark your own documents.** Run the encoder on content from your domain and report the compression ratio + fidelity.
2. **Domain codebooks.** Propose standard abbreviation sets for specific fields.
3. **Integration sketches.** Show how steno would plug into existing memory systems.
4. **Round-trip testing.** Encode → decode → compare. Measure what survives.

---

## FAQ

**Isn't this just summarization?**  
No. Summarization is lossy by design, it decides what's important and discards the rest. Steno compression is designed to preserve all recorded facts in a denser notation. The codebook makes expansion deterministic, not inferential. Whether fidelity is truly lossless in practice depends on the encoder, which is why round-trip testing matters.

**Why not just use embeddings?**  
Embeddings are great for retrieval but terrible for auditing. You can't open a vector and read what it “remembers.” Steno is compact and human-auditable. They solve different problems and work well together.

**Does this scale to long conversations?**  
That's the primary use case. A 50-turn working session might generate 20K+ tokens of context. Steno could carry forward the essential state in 2–3K tokens, cheap enough to inject into every subsequent context window.

**Can an LLM encode and decode this reliably?**  
The encoder prompt is designed to produce structured, repeatable output, and the codebook helps constrain decoding. The encode step is the creative one, deciding what notation to use. The decode step is deterministic, expanding abbreviations using definitions.

**Why not just train a model to compress internally?**  
Because then you've recreated the opacity problem. The whole point is that a human can inspect the compressed memory and verify it's correct. Latent compression is a black box. Steno is a glass box.

---

## License

MIT

---

## Origin

This concept was developed by [Michael Cadenhead](https://www.linkedin.com/in/michaelcadenhead/), a pest control operator and AI systems builder with 40 years of field experience, who noticed that the problem AI memory systems are trying to solve was already solved by court reporters. The first benchmark used a termite movement ecology paper because that's his domain.

> *"The tools are available to everyone, the domain expertise is not."*
