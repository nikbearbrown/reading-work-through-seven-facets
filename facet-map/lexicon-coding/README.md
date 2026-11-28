# Blind coding of lexicon concepts

**Two blind model coders assigned a facet to every lexicon concept the facet map could not place by crosswalk or rule: 688 skills and 15 abilities.** Where they agree, the concept is mapped. Where they disagree, it is marked contested with both candidates. Coded 2026-11-28. Results: [agreement.md](agreement.md).

## What was done

1. **The concepts.** [concepts.json](concepts.json) holds the 703 concepts, from the [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) at commit `5a2b44df`. Each has an id, a name, a kind and the lexicon's own short definition. They were shuffled with seed 20261128 and cut into 29 batches of 25 (the last has 3). Every coder got the same batches.
2. **The guide.** [CONCEPT-GUIDE.md](CONCEPT-GUIDE.md) was frozen before any concept was coded. It uses the coder guide's facet definitions, adds "-" for a trait that names no act, and sets out 12 rules. Its examples are invented, and none of them is a lexicon concept.
3. **The coders.** [code_concepts.py](code_concepts.py) made one headless Claude Code call (`claude -p`) per batch on a subscription plan, not an API key:
   - no tools, settings, MCP servers or memory, run from an empty folder;
   - structured output checked against [schema/reply.schema.json](schema/reply.schema.json);
   - one retry allowed, with the errors attached;
   - the coders were Claude Sonnet 5.5 and Claude Opus 5.5, at high effort, and each reply records the model that actually served it.

   Neither coder saw the other's codes.
4. **Scoring.** [score.py](score.py) writes:
   - each coder's codes: `codes-sonnet-5-5.tsv`, `codes-opus-5-5.tsv`;
   - the decision per concept: `merged.tsv`;
   - [agreement.md](agreement.md): percent agreement and Cohen's kappa on the primary facet, kappa per facet, and agreement by confidence.
5. **Merging.** `../build_facet_map.py` reads `merged.tsv` into the lexicon layer. Agreed concepts take the facet. Disagreements become `contested`, with both candidates listed.

Raw replies, with each coder's notes and run metadata, are in [replies/](replies/).

## Rerun or add a coder

```bash
python3 code_concepts.py --coder <name> --model <model id> --workers 2
python3 score.py sonnet-5-5 <name>
```

Finished batches are skipped, so a rerun resumes after a usage limit. A coder that is a person, or a model from another provider, can code the same batches from the same guide and hand in a TSV with the columns `id`, `facet`, `facet2`, `conf` and `note`.

## Limits

- **The coders are both Claude models.** Their agreement is an upper bound, not human reliability.
- **They worked from short definitions,** not from how the concepts are used in postings.
- **Agreement is not correctness.** Contested concepts are the ones to review first.
