# Sitges Observatory / Observatori de Sitges

Public, independent civic explainers by United for Sitges. The private personal bulletin is a separate document and is never exported here.

## Publish a reviewed article

1. Add original English and Catalan text to `data/observatory.json`, with sources, publication and last-checked dates. Match the article's status to the editorial decision.
2. Link primary documents when available. Label factual findings, attributed positions, analysis and open questions separately. Distinguish proposals, adopted decisions and delivery.
3. Use the same evidence standards for government and opposition. Include different interests without assigning political views by nationality or treating any group as one bloc. No party endorsements, unsupported allegations, or invented positions for Giuseppe.
4. Use original artwork or authorised images. Never include subscriber newspaper pages, article translations, close paraphrases, screenshots, personal bulletin links or private notes.
5. Optional: an article may also carry a Spanish (`es`) version, published at `/observatory/es/<slug>/` and linked from its English and Catalan pages (there is no Spanish listing). A paragraph item may be a chart, `{"figure": "/observatory/assets/...svg", "caption": "..."}`, whose SVG is inlined; a section may set `nav` for its entry in the reading menu, and an article language may set `byline`.
6. Run `python3 scripts/build_observatory.py`. This exports only published entries in English and Catalan. Draft content is **not private merely because it is unlinked**: keep unpublished editorial drafts outside this static-assets repository until approved.
7. Check the generated pages, language links, sources and mobile layout. Follow the repository's existing Cloudflare deployment process.
8. After the article is live, create or update its Facebook teaser with the real article URL. Verify the Facebook permalink before preparing a WhatsApp announcement that links to it. Do not invent URLs, timestamps, publication states or automatic publishing.

## Updates and corrections

Keep the article URL stable. Record substantive changes with the evidence and new last-checked date. Retain the source that supports each claim. An inaccessible source or conflicting account remains a stated limit, not a reason to assert certainty.

The initial launch contains youth-plan and tourism explainers dated 3 December 2026. The youth Facebook post is already public; the tourism Facebook teaser remains an editorial draft for the organiser to review. Subsequent public posts require their own explicit publication instruction.
