# Workspace organization — 2 November 2026

The [manifest](manifest.json) records the 22 original paths, destinations,
SHA-256 checksums and file modes before organization. It also contains both
repositories' original commits, working-tree status and diffs, plus aggregate
content checksums for the repositories, Python environment and firmware archive.
No pre-existing missing Markdown links were found in the ten root documents.

[Originals](originals/) contains byte-for-byte copies of the ten Markdown
documents and the renderer before editing. Their links intentionally reflect
their original locations, so this backup directory is excluded from the active
documentation link check.

The move retained all original filenames. Markdown changes are limited to
navigation and historical-status labels. PDFs, images and the old environment
configuration were preserved byte-for-byte. The source repositories, installed
environment and firmware snapshots remain at their original paths.

To reverse the organization, first preserve any subsequent edits, then use the
manifest's source/destination pairs to move files back without overwriting
existing files. Restore the original Markdown and renderer from `originals/`
only when those later edits have been accounted for. Added navigation files
are listed separately in the verification record.

See [verification results](verification.json) for the completed checks.
