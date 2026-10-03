# Shared archive operations

## Locations

On the user's current Windows machine, the knowledge-base root is `C:/Dropbox/Kristian/Diabetes/t1d-serious-games-knowledge-base`. The sibling simulator root is `C:/Dropbox/Kristian/Diabetes/Diabetes Simulator - Virtuel udforskning af din virkelighed`. Resolve these from the task/project configuration if the projects move; do not create substitute repositories at guessed locations.

1. Game, learning and multidisciplinary reading copies: KB `private-literature/articles/`.
2. Physiological reading copies: simulator `docs/references/`. Existing shared copies may remain in both collections; identical hashes are extracted once. Do not create an additional copy merely for indexing.
3. Reading index: KB `private-literature/derived/docling-torch-v4/index.json` and `index.html`.
4. Raw intake: the current supplied inbox is KB `private-literature/diabetes artikler rå - hentet Okt 2026/`. Compare arrivals with private intake records by content hash; check recorded ZIP members when applicable. The conversion script does not scan or rename this inbox: the agent handles identity checks and canonical archiving first. Retain the supplied location if the user later provides another inbox; do not silently ignore new raw arrivals because they are absent from the converter index.
5. Wishlist: KB `references/PAYWALLED-WISHLIST.md`; simulator `docs/references/_paywalled-wishlist.txt`.

## Entry point

From either project, use the absolute PowerShell script path (or its correctly resolved equivalent):

```powershell
& 'C:/Dropbox/Kristian/Diabetes/t1d-serious-games-knowledge-base/tools/literature/archive.ps1'
```

Run it as its own shell command: the wrapper returns the updater's process exit code. `-Check` performs a read-only check; `-Limit 10` is the default bound on newly converted PDFs. `-Python` can specify another already-configured interpreter. No installation is performed. The default interpreter is `%USERPROFILE%/.cache/t1d-literature/venv/Scripts/python.exe`.

The Python equivalent from the KB root is `python -B tools/literature/refresh.py --ensure`. The tool discovers PDFs in the two canonical directories and destinations explicitly recorded in private `intake-*.json` registers. It does not recurse through raw inboxes, benchmarks or earlier derivative directories. Uppercase `.PDF` is accepted. HTML/XML are read in their original format and are not passed to this converter.

Exit codes: `0` no pending conversion/inventory problem; `1` pending files remain after the batch limit; `2` blocked extraction or inventory problem. Exit 0 does **not** certify bibliographic identity, extraction accuracy, complete OCR or scientific validity. Inspect `conversion.json` and the compact index's `text_status` for the article being used. The private `refresh-status.json` and command output explain pending/blocked work.

The updater hashes sources, checks reading artifacts, retains existing derivatives and loads the local GPU pipeline only for new ordinary PDFs. Documents over 80 pages retain the labelled native-text-only route; scanned pages may require bounded OCR or original-page reading. No old derivative is overwritten to repair a failure. Partial/corrupt outputs and stale original links are withheld from the refreshed index and reported; inspect them before a separate repair. Source originals are never deleted. A leftover `.refresh.lock` must be investigated, not automatically removed while another agent could be working.

Routine checks cover source hashes, artifact existence and reading-text hashes, not every saved image byte. Run `python -B tools/literature/verify.py private-literature/derived/docling-torch-v4` for full derivative integrity when relevant. Integrity is still distinct from source fidelity.

## Recording an acquired article

After personally checking identity and completeness, add a record to a private `intake-YYYY-MM-DD.json` (preserve existing records). Minimal compatible structure:

```json
{
  "records": [{
    "archive_status": "canonical_reading_copy",
    "sha256": "actual 64-character SHA-256",
    "title": "Title verified in the original",
    "doi": null,
    "pmid": null,
    "publication_year": 2026,
    "version": "Verified document version, or unknown",
    "destinations": ["absolute canonical PDF path"],
    "raw_original_path": "original supplied/downloaded file path",
    "retrieved_at": "actual date",
    "retrieval_route": "user supplied, publisher or repository",
    "identity_check_basis": "what was inspected",
    "scientific_appraisal": "pending"
  }]
}
```

Do not fill missing identifiers or dates by inference. Preserve alternative manuscripts and corrections as separate byte versions linked by identifier. The converter also accepts PDFs without a verified intake record, but explicitly labels them identity-unverified. Conflicting bibliographic records for one hash require review rather than silent selection.

If the runtime is missing or model weights are unavailable, report that condition; do not install software or upload the library as an unannounced fallback. Technical commands and converters are maintained in KB `tools/literature/`, not duplicated inside the installed skill.
