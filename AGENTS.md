# AGENTS.md

This file is the primary working agreement for Codex and other coding agents operating in this repository.

## External-link validation

- Validate every external link from the user's local computer before adding it to repository content or presenting it to the user. Do not rely solely on model memory, search-result text, bibliographic metadata, or a URL reported by a third-party index.
- Open or retrieve the exact URL, follow redirects, and confirm that the final page exists, represents the resource described, and is not an error page, parked domain, advertising page, or unrelated destination.
- Where practicable, verify both the technical HTTP response and the visible page content. An HTTP 200 response alone does not establish that a link is correct.
- For Digital Object Identifiers (DOIs) and scholarly sources, confirm that the destination title, authors, or another unambiguous identifier matches the citation.
- If access requires authentication, is region-restricted, or cannot be tested from the local computer, label the link as not fully verified; do not describe it as a working public-access link.
- Before publication, run a local link check across the complete rendered site and manually investigate every error, redirect, and ambiguous result.

## Scientific content

- Write public-facing knowledge-base content in scientific English.
- Use linked author-date citations for scientific claims and distinguish measured evidence from interpretation, design inference, and developer claims.

## Reading editions and builds

- Use the ordinary public-safe website and its complete reading/PDF edition for routine delivery. Run `node tools/build-site.mjs` without `--private-images`; the normal build includes `reading.html` and the existing PDF export controls.
- Do not generate, refresh or offer the separate private tablet/image edition unless the user explicitly requests it again. This preference was set on 22 September 2026 and supersedes earlier routine site-plus-private-tablet workflows.
- For third-party game images without documented republication permission, retain source links rather than embedding private review images. Original and cleared illustrations remain permitted under the editorial policy.
- Preserve existing private exports and downloaded literature; stopping the private edition is not permission to delete files, publish private material or change literature-acquisition practice.

## Scientific review skill

### Shared article filenames (user decision, 29 September 2026)

- Use the T1D Simulator naming convention for all newly acquired reading copies: `Surname_Year[_RW]_ShortTitle.ext`, for example `Lieberman_2001_RW_InteractiveHealthGames.pdf`. Use ASCII filenames without spaces; `RW` is reserved for review articles and is omitted for primary studies. Prefer PDF; complete HTML/XML remain accepted alternatives.
- This rule supersedes the older `FirstAuthor Year - RW - Short Title.pdf` convention in acquisition-skill references. Keep the existing storage locations: `private-literature/articles/` for knowledge-base literature and the sibling simulator's `docs/references/` for shared physiological reading copies.
- Do not rename existing files as part of routine acquisition. Any future bulk rename must update dependent references and acquisition registers together and preserve the original content.

- For scientific audits, literature updates and evidence-based chapter revisions, use [.agents/skills/t1d-kb-scientific-review/SKILL.md](.agents/skills/t1d-kb-scientific-review/SKILL.md). Verify that sources support the actual claims; a citation or successful link check alone is insufficient.
- Acquire used full texts when lawfully available and record unresolved sources in the existing full-text wishlist. Keep acquisition records separate from public explanatory prose.

### Local machine-readable literature

- Whenever an agent searches, reads or adds archived articles, use the shared `scientific-article-handling` skill. Its version-controlled source is `tools/literature/skill/scientific-article-handling/SKILL.md`; the discoverable copy is installed in the user's `.codex/skills/scientific-article-handling/` directory. Maintain the repository source and installed copy together.
- Run `& ./tools/literature/archive.ps1` once before archive use and again after adding a batch of canonical articles. It incrementally updates both projects' shared reading index, with at most 10 new PDFs per run. Inspect pending/blocked results; use `-Check` for read-only diagnostics. No background watcher or scheduled task is wanted (user decision, 3 October 2026). Raw inbox files require identity/completeness checks and archiving first; they are not automatically renamed or converted.
- The private PDF-to-Markdown workflow is documented in `tools/literature/README.md`. Its latest reading index is `private-literature/derived/docling-torch-v4/index.json`; shared simulator PDFs are deduplicated by file hash.
- Use the structured Markdown and independent `native-text.md` to find relevant passages. Before using substantive scientific claims, check the original passage and its qualifications. Inspect original page images for quantitative claims, equations, table associations and figure interpretation; machine extraction may omit or reorder text. Read the article's `conversion.json` warnings and manual quality notes. Preserve reusable checks at claim level, not as a blanket approval of an article.
- Keep derivatives private and preserve source PDFs. Conversion success is not bibliographic verification or scientific appraisal. Do not merge experimental generative transcription into the source evidence silently.
