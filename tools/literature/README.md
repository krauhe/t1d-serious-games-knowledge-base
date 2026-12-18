# Local literature conversion

Create searchable reading derivatives without modifying the source PDFs or uploading articles to an external inference service. Model weights are downloaded during initial setup; inference then runs locally.

## Outputs and provenance

Each article keeps its canonical filename stem. Standard output contains page-indexed Markdown, a local HTML reader, extracted figures, rendered PDF pages, structural JSON and conversion metadata. Long documents use the explicitly labelled text-only route described below. The source PDF remains authoritative. Figure captions are transcribed source content, not generated interpretation. Graph values are not automatically reconstructed.

Metadata records the input SHA-256, converter/model versions, elapsed time, page coverage and warnings. A cached conversion is reusable only when both the source hash and conversion settings match. Conversions with missing pages, suspicious text loss or unreadable sources are flagged; conversion completion is not scientific appraisal.

## Quality gate

The pilot in `pilot.json` includes modern two-column articles, historical print, mathematical notation, dense tables and multi-panel figures. Compare selected rendered PDF pages with the resulting Markdown and figure references. Check numeric cells, units, column order and captions. Formula recognition is not assumed accurate: retain the original page/region for verification before using an equation quantitatively.

Do not run unrestricted bulk conversion until the pilot establishes which extraction path is acceptable. Use direct/native text through the standard document pipeline where possible. A generative document model is a separate fallback experiment, not permission to paraphrase a source, fill gaps or silently substitute guessed values.

## Storage

The Python environment and model cache live outside Dropbox, under the user's `.cache/t1d-literature/`. All copyrighted reading derivatives stay under the already ignored `private-literature/derived/` directory. A shared physiological PDF need only be converted once: its source hash identifies the same content in both projects.

Historical files are not renamed, deleted or overwritten by conversion. Documents without verified bibliographic metadata retain an explicit identity-unverified status rather than acquiring guessed citation details.

## Run locally (Windows)

For routine archive use, run this from the knowledge-base root before searching and after archiving new articles:

```powershell
& ./tools/literature/archive.ps1
```

The shared `scientific-article-handling` skill and both projects' agent rules require this preflight. Nothing runs in the background or merely because a human opens a PDF. `-Check` is read-only; `-Limit 10` bounds new conversions (default 10). Repeat deliberately if pending work remains. Exit codes are 0 for no pending/inventory problem, 1 for pending work and 2 for blocked work. The private `refresh-status.json` records details; a zero exit code does not establish extraction accuracy or scientific validity.

The updater scans canonical PDFs and all dated `private-literature/intake-*.json` registers. It handles uppercase `.PDF`, deduplicates by SHA-256 and creates only missing reading copies. Raw inboxes are excluded: verify identity and completeness, assign the shared filename, archive and register the source first. HTML/XML full texts remain in their original format outside this PDF converter. Sources without a verified intake record can be extracted, but are labelled identity-unverified. Conflicting identity records are reported rather than silently accepted.

Cached derivatives are checked without loading GPU models. Changed text, incomplete outputs and broken original-PDF links are reported and excluded from the refreshed index, not overwritten. Current intake metadata updates the index; historical conversion manifests remain unchanged. The routine check verifies source and reading-text hashes plus artifact existence; use `verify.py` for full image/artifact integrity. An exclusive lock prevents concurrent updaters. Investigate a leftover lock before removing it.

Refresh uses the existing local runtime and cached model weights. Remote inference is disabled; the updater also blocks ordinary Python socket fallback and sets Hugging Face offline mode. Missing dependencies or weights require separate setup, not automatic installation or cloud substitution. This process-level safeguard is not an operating-system network sandbox.

For integrity tests or deliberately selected conversion experiments, use the isolated interpreter:

```powershell
$conversionPython = "$env:USERPROFILE/.cache/t1d-literature/venv/Scripts/python.exe"
& $conversionPython tools/literature/convert.py --scope pilot
& $conversionPython tools/literature/verify.py private-literature/derived/docling-torch-v4
& $conversionPython -m unittest discover -s tools/literature -p 'test_*.py'
```

`setup.ps1 -Python <existing-python.exe>` creates the environment if needed. The default conversion uses local Docling layout/table models and RapidOCR with PyTorch on the GPU. It does not use a chat model or a remote inference API. `--device cpu --ocr-backend onnxruntime --output private-literature/derived/cpu-run` provides a separate CPU output. Model weights require an initial download.

`--scope all-pdfs` includes PDF files directly in this project's `private-literature/articles/` and the sibling simulator's `docs/references/`; raw download inboxes and earlier derivatives are excluded. Identical bytes are processed once across both collections. Different PDF editions of the same article are retained as distinct sources. HTML/XML sources are not converted by this PDF pipeline.

Documents longer than 80 pages use a labelled text-layer-only path by default. This avoids loading entire theses or proceedings into the layout/OCR pipeline. Their Markdown and HTML include links to every original PDF page, but no extracted figure images or OCR. Scanned pages with little or no text are flagged. `--native-over-pages 0` disables this limit for a deliberately selected test; use a separate output directory when changing extraction mode.

Open `private-literature/derived/docling-torch-v4/index.html` directly in a browser. No web server is needed. Standard output has a structured Markdown file and `native-text.md`, an independent, uncorrected PDF text-layer extraction. The HTML reader exposes that second extraction under each page. Text-only output uses its main Markdown file for the native text. Absolute source locations are recorded in metadata; moving the collection can break original-PDF links unless the relative directory layout is preserved.

Completed outputs are reused after hash and settings checks. Partial outputs are never overwritten automatically. Inspect a failed directory before moving it aside and retrying. `--reuse-layout` can re-export a previous private conversion whose model settings and artifact hashes match; the source of reused layout is recorded. A change to manual quality notes requires a new output directory or an explicitly reviewed re-export.

## Pilot findings and use by agents

The 3 October 2026 pilot covered seven articles and 88 PDF pages. Selected-page inspection found useful text and figures but also reading-order errors, omitted paragraphs, merged table rows and misread footnote symbols. Two table-heavy historical articles therefore use original table images in the structured reading copy. The second text extraction provides another retrieval path; it is not proof that all omissions are recovered.

A separate Granite-Docling 258M experiment on a mathematical appendix changed equation symbols and a denominator. Its output remains an unmerged experimental candidate. `probe_vlm.py` is for explicit single-page experiments, not the default conversion workflow.

Agents should use Markdown to locate passages, then check the original PDF page for quantitative claims, units, equations, table associations and graph interpretation. Search both text representations if a passage is absent. Neither a successful conversion nor a clean integrity report certifies transcription accuracy. Graph digitisation and validated equation transcription require separate, targeted work.

The shared skill also requires original-passage checks for substantive non-numerical claims, including the source's qualifications. Record reusable checks by source hash and exact claim/context. For difficult tables or equations, prepare a legible upright region retaining headers and footnotes before model escalation. Keep any generative transcription as a separate, unverified candidate; never silently replace the local extraction. The tested regional improvements do not establish library-wide accuracy.

The skill's maintained source is `tools/literature/skill/scientific-article-handling/`; the installed user-level copy lives in `.codex/skills/scientific-article-handling/`. Keep them identical when changing the skill. Its references contain intake and claim-record examples; scientific appraisal and chapter writing remain the responsibility of the existing project review skills.

`index.json` is a compact lookup register, not the full extraction dataset. Locate an article there, inspect its `conversion.json` warnings, then read only the relevant Markdown pages. Detailed page checks and artifact hashes remain in individual manifests rather than being repeated in the index.

`verify.py` checks source and artifact hashes, page coverage, readable PNGs/JSON and local HTML links. It reports extraction warnings separately from integrity failures. Bibliographic identity is inherited only from the intake register; historical files are explicitly labelled unverified by this converter.

`repair_links.py <output-directory>` fixes the narrow legacy export case where a bare `www` host became a local link. It preserves the address as plain text, verifies the affected files before editing and updates their hashes and formatting audit records. External links copied from article text are not automatically verified or endorsed.


## Moving the archive between computers (16 October 2026)

A historical absolute path may name a different drive or computer. The inventory now tolerates a missing registered alias only when an identical SHA-256 is present in a current canonical directory. A cached derivative is reusable only when its text hashes pass and **every local original-PDF link in its reader resolves to the expected source hash**. A present but changed historical source remains blocked. Historical intake records, conversion manifests, reading text and page images are not rewritten to disguise relocation.

`archive.ps1 -IndexOnly -Python <existing-python.exe>` updates only the private `index.json`, `index.html` and `refresh-status.json` (plus its temporary exclusive lock). It does not install software, load conversion models, create reading derivatives or modify originals. This bounded mode can use a standard Python interpreter when the extraction environment is absent. Missing conversions remain pending; the command returns a nonzero status while pending/blocked work remains. `-Check -Python <existing-python.exe>` is entirely read-only. The ordinary mode retains its ten-new-PDF bound and still requires the configured extraction dependencies and cached weights.
