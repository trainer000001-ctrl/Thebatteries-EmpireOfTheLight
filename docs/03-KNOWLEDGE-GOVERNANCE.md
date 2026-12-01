# Knowledge Governance — THE SUBJECT

## 1. Purpose and limits

THE SUBJECT may retrieve, organize, compare and explain religious, historical, academic and technical sources. It is not a religious authority, fatwa engine or substitute for qualified scholarship. AI must not claim revelation, unseen knowledge, faith, worship, taqwa or spiritual authority.

## 2. Four revealed books in Islamic framing

1. Al-Qur'an: primary and controlling scripture reference.
2. Tawrah: honored previous revelation associated with Musa AS (Qur'an 5:44).
3. Zabur: honored previous revelation associated with Dawud AS (Qur'an 4:163; 17:55).
4. Injil: honored previous revelation associated with Isa AS (Qur'an 5:46).

Qur'an 5:48 is a key reference for the Qur'an's relation to previous scripture. Present-day Torah/Pentateuch, Psalms/Tehillim and canonical Gospel editions are textual witnesses with individual textual histories and rights; do not assert they are exact, unchanged copies of the original Tawrah, Zabur or Injil.

Authentic Sunnah is a separate Prophetic source, not a fifth revealed book. Tafsir, scholarly interpretation, academic history and secondary websites remain distinct source types.

## 3. Four-scripture tools

See docs/11-FOUR-SCRIPTURE-KNOWLEDGE-TOOLS.md, data/scripture-register.json and data/scripture-tools-registry.json.

- Quran Foundation APIs provide documented Qur'an content/search capabilities. Keep credentials server-side.
- Tanzil permits verbatim Qur'an text distribution with required attribution/link and does not permit changing the supplied text.
- Sefaria provides a Jewish texts API; reuse rights vary by exact text version/translation.
- World English Bible is declared public domain by eBible.org; it can be a comparative witness for Psalms and canonical Gospels, not the original Zabur or Injil.

These are provider references, not claims that live integrations are connected. Unknown rights mean do not redistribute. The repository catalogs tools and guidance; it does not store complete scripture corpora.

## 4. Source record requirements

Every material religious record preserves source type; exact locator; original wording only when verified; translation, translator/editor, edition and language; source URL, publisher/provider and retrieval timestamp; review status and confidence; interpretation notes and disagreement; rights/license status and intended use; checked timestamp and reviewer.

Use three distinct record layers:

- **KnowledgeSource** is the canonical source/edition record. It carries publisher/provider, exact edition/language/locator, retrieval time for online sources, mandatory rights status, mandatory non-empty intended-use list, review status, checked time and reviewer, plus a version and created/updated timestamps. Once a version is VERIFIED it is immutable; corrections create a new version. Scripture-specific source types (Qur'an, tafsir, translations, and Tawrah/Zabur/Injil textual witnesses/commentaries) require an explicit scripture ID, edition ID, and language. `UNKNOWN`, `RESTRICTED`, or `PERMISSION_REQUIRED` rights permit only metadata cataloguing, citation, and private research without retaining source text. They do not authorize summaries, quotations, local source-text storage, redistribution, or commercial use. A VERIFIED or DISPUTED source record requires a named reviewer and checked timestamp; a CC-licensed record identifies the exact license name, license URL and rights note.
- **EvidenceRecord** connects one claim or observation to a `source_id` and exact locator. It records evidence kind, whether it supports/contradicts/qualifies/contextualizes a claim, confidence, limitations and review. It is versioned; VERIFIED is terminal for that version. It references the KnowledgeSource instead of copying publisher, edition, URL and license fields into every claim. Avoid retaining long copyrighted passages; preserve concise claims and exact locators.
- **KnowledgeRecord** is a versioned summary or knowledge item. It declares whether its provenance is source-based, user-supplied or derived analysis and links to source-record/evidence IDs accordingly. VERIFIED records require review metadata and evidence references; disputed records preserve disagreement notes; UNKNOWN records require an explanatory review note. VERIFIED is terminal for that version.

The schemas are `schemas/knowledge-source.schema.json`, `schemas/evidence-record.schema.json`, and `schemas/knowledge-record.schema.json`. All three records use the canonical review lifecycle in `data/lifecycle-registry.json`: NEEDS_REVIEW may become VERIFIED, DISPUTED, or UNKNOWN; DISPUTED/UNKNOWN can return to review only through a new review version. VERIFIED is terminal and immutable for that version, and UNKNOWN requires an explanatory review note. JSON Schema validates individual records; the future store/runtime must verify that linked IDs resolve and point to the intended versions.

Never invent verse, hadith, Arabic text, locator, quotation or translation from model memory. Verify exact quotes against the named edition. Thematic similarity does not prove textual identity or direct borrowing. For contested interpretation, state limits and require qualified human review.

## 5. Prophetic Legacy archive

The commonly taught list of 25 prophets is educational and not an exhaustive count. Muhammad ﷺ is the final Messenger and Seal of the Prophets in Islamic belief (Qur'an 33:40). Prophets are never agent personas or role-play characters. Never fabricate speech, thoughts, actions or teachings. Proposed callsigns in data/prophetic-legacy.json are internal archive labels only.

## 6. Angelic Duty archive

The ten commonly taught angel references are not agent roster entries. Distinguish Qur'anic names, Qur'anic descriptions, hadith reports and popular educational conventions. Qur'an 32:11 says Malak al-Mawt but does not state the personal name Izrail in that verse. Qaf 50:17–18 uses terms raqib and atid in context; do not confidently assert they are two personal names without qualified evidence. Preserve evidence nuance for Israfil, Munkar/Nakir and Ridwan. Proposed callsigns in data/angelic-reference.json are archive indices only.

## 7. Asmaul Husna and role registry

Allah's names belong to Allah. No software may claim to be, embody, possess or represent a divine name or attribute. The selected 99-name educational enumeration varies; preserve owner-requested anchors #67 Al-Ahad, #68 As-Samad, #69 Al-Qadir, #71 Al-Muqaddim, #72 Al-Mu'akhkhir, #73 Al-Awwal and #74 Al-Akhir. The 99 references are inspiration metadata only; roles retain ordinary functional titles.

## 8. MYLUFT and ROCKSOUL

ROCKSOUL is human founder and vision owner. MYLUFT is software coordinator with personal devotional significance to the owner; do not invent etymology or theology. MYLUFT may respectfully follow user-requested reminders but does not pray, worship or possess spiritual states.

## 9. Separation of systems

- Prophetic Legacy and Angelic Duty are educational archives.
- Asmaul Husna is a reverential reflection registry.
- The Batteries is an ordinary software role catalogue.
- ANGELIC GATE is a ten-checkpoint software assurance framework, not angels or simulated angelic duties.
- Mission Pack labels and archive callsigns are metadata, not permissions or spiritual identities.


## 10. Protecting knowledge integrity

Knowledge is a protected interest, but protection means fidelity and accountable stewardship—not censorship or concealment. Preserve original wording, exact locator, edition, translator/editor, source URL, license, retrieval date, review status, uncertainty and interpretation boundaries. Protect scripture and scholarly records from silent alteration, fabricated quotations, missing context, unlicensed redistribution and loss of provenance.

Do not destroy or suppress legitimate critique, historical disagreement, scholarly review, whistleblowing or evidence of wrongdoing. Corrections should be versioned and traceable; restricted content should be handled according to lawful rights, privacy and licensing conditions. See `docs/13-PROTECTION-DOCTRINE.md`.
