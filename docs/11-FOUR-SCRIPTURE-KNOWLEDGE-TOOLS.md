# Four-Scripture Knowledge & Tools Guide

## 1. Purpose

This guide defines a source-aware knowledge gateway for Al-Qur'an, Tawrah, Zabur, and Injil within the system's Islamic framing. The repository stores a source catalogue, access guidance, proposed tool contracts, and provenance requirements. It does not silently bundle four complete scripture corpora or claim that modern textual editions are identical to the original revelations.

Priority:
1. Al-Qur'an is primary and controlling.
2. Tawrah, Zabur, and Injil are honored previous revelations and carefully handled as historical/comparative references.
3. Authentic Sunnah is a separate Prophetic source, not a fifth revealed book.
4. Tafsir, scholarly interpretation, historical research and modern textual witnesses are distinct source types.

Qur'anic anchors: Tawrah (5:44), Injil (5:46), Qur'an's relationship to previous scripture (5:48), Zabur and Dawud AS (4:163; 17:55).

## 2. Four source lanes and access tools

### 2.1 Al-Qur'an — primary source

Use exact surah:ayah locators. Keep Arabic text, translation, translator, edition/version and tafsir in separate fields.

**Quran Foundation Content and Search APIs**
- Docs: https://api-docs.quran.com/docs/api-reference/
- Quickstart: https://api-docs.quran.com/docs/quickstart/
- Capabilities documented: chapters, verses, translations, tafsir, recitations and search.
- Credentials and client secrets stay on the backend; never embed them in a browser/mobile client.

**Tanzil text**
- Download: https://tanzil.net/download/
- License: https://tanzil.net/docs/Text_License
- Stated terms permit verbatim copying/distribution with attribution and a link to Tanzil; changing the supplied text is not allowed. Retain the copyright/license notice with any verbatim copy.
- Do not alter the canonical Arabic text during indexing. Keep search normalization in a separate derived index.

### 2.2 Tawrah — Torah/Pentateuch textual witnesses

The Tawrah is recognized as a previous revelation given to Musa AS. Torah/Pentateuch witnesses in Jewish textual traditions may be consulted comparatively.

- Sefaria API: https://developers.sefaria.org/reference/getting-started
- Its documented endpoints are described as accessible without API keys; the API reference is work-in-progress.
- Each text version and translation has a distinct reuse status. Check the exact edition before storing or redistributing text: https://developers.sefaria.org/docs/usage-of-our-name-and-logo

Required label: **Torah/Pentateuch textual witness (edition-specific)**, not “verified original Tawrah.”

### 2.3 Zabur — Psalms/Tehillim textual witnesses

The Zabur is recognized as a previous revelation given to Dawud AS (Qur'an 4:163; 17:55). Psalms/Tehillim may be consulted comparatively but must not automatically be equated with the original Zabur.

- Sefaria API for Psalms/Tehillim and edition metadata: https://developers.sefaria.org/reference/getting-started
- World English Bible includes Psalms and is declared public domain by eBible.org: https://ebible.org/find/details.php?id=engwebp

Required label: **Psalms/Tehillim textual witness (named edition/translation)**.

### 2.4 Injil — Gospel textual witnesses

The Injil is recognized as a previous revelation given to Isa AS (Qur'an 5:46). The four canonical Christian Gospel books—Matthew, Mark, Luke and John—are later Christian textual witnesses for comparison. Do not identify them as the exact original Injil revealed to Isa AS.

- World English Bible is an English translation of the Christian Bible, including the four canonical Gospels: https://ebible.org/find/details.php?id=engwebp
- eBible.org states the translation is public domain, while “World English Bible” is a trademark. Do not modify the text and continue labelling the modified result as WEB.
- Verify exact edition and date before use.

Required label: **Canonical Gospel textual witness (named translation/edition)**, not “the original Injil.”

## 3. Proposed tool interface

These are planned adapter contracts, not claims that live integrations are connected.

| Tool ID | Purpose | Inputs |
|---|---|---|
| `scripture.search` | Search one selected corpus | scripture_id, query, language, edition_id |
| `scripture.get_passage` | Retrieve exact passage | scripture_id, locator, edition_id |
| `scripture.compare_passages` | Compare separately identified passages | passage_refs |
| `scripture.get_metadata` | Retrieve edition/publisher metadata | scripture_id, edition_id |
| `scripture.check_rights` | Check reuse conditions | provider_id, edition_id, intended_use |
| `scripture.verify_citation` | Validate locator and quote | scripture_id, locator, edition_id |
| `scripture.record_source_review` | Record versioned review | source_id, reviewer, status, checked_at |

Each retrieved passage carries scripture ID, source type, exact locator, original language if available, exact edition/version, translator/editor, publisher, source URL, retrieval time, licence status, and verification status. Never return a detached quotation without locator and edition.

## 4. Research and comparison rules

- Search one corpus at a time by default. Cross-corpus comparison lists each source separately.
- Never concatenate Qur'an, Torah, Psalms, Gospels, hadith, tafsir and historical material into one undifferentiated “scripture” field.
- Never use model memory to invent verses, hadith, chapter/verse locators, Arabic wording, or translation text.
- Verify exact content against the cited edition.
- Preserve disagreement and uncertain identifications.
- Thematic similarity is not proof of textual identity or identical revelation.
- Label direct scripture, translation, tafsir, historical claim, scholarly interpretation and creative analogy separately.
- For contested religious interpretation, state limits and seek qualified human scholarly review. The system is not a fatwa authority.

## 5. Rights and data handling

- Never commit API keys, client secrets, tokens, or private credentials.
- Unknown reuse rights mean do not redistribute content.
- Record licence URL, checked date, edition and permitted use before copying any passage.
- Do not bulk-download a corpus merely because an endpoint is reachable.
- Preserve attribution and version metadata. Pause ingestion if terms change.

## 6. Sunnah and scholarly sources

Authentic Sunnah is not a fifth revealed book. Each hadith record must include collection, number, edition, grading, grader/source and locator. Tafsir must identify scholar, work, edition and locator. Academic/historical material must identify author, publication, date, method and limitations.

## 7. Machine-readable source of truth

- `data/scripture-register.json`: order, source priority and access notes.
- `data/scripture-tools-registry.json`: provider catalogue and proposed tool contracts.
- `schemas/knowledge-source.schema.json`: canonical source/edition/rights/review record, including technical evidence types such as CI runs, test logs, commits, and measurement datasets. Scripture-specific source types must identify the scripture, exact edition, and language.
- `schemas/evidence-record.schema.json`: a concise claim/observation tied to a KnowledgeSource ID and exact locator.
- `schemas/knowledge-record.schema.json`: versioned knowledge summary linked to source and evidence records.
- `docs/03-KNOWLEDGE-GOVERNANCE.md`: general provenance policy.

**Status:** Source guidance and adapter design only. Provider credentials, live API clients, local corpus ingestion, and publication workflow have not yet been implemented.
