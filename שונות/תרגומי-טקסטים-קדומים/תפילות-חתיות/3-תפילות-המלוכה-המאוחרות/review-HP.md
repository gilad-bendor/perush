### Round 10 run 4, independent review, HP
Written into this file, not `project.md`, at the coordinator's request; `proposals-HP-PD.md` and `annotated-PD*` untouched.
I read all 200 entries against the composite (the manuscripts from `data HP` wherever a bracket was in doubt), with HPM's
German as a check. Afterwards `verify HP --strict` gives 0 problems, and `check_bible_quotes.py` on `annotated-HP.rtl.md`
and `translation--intro-HP.rtl.md` gives 0 problems.

**The translator kept editing during the review.** The HP translator was still revising `annotated-HP.rtl.md` while I
worked (around 07:07). They changed 1:86, 1:100, 1:104 (`גוברים`), 1:120, 1:135, 2:19 and 2:24. Their fixes to 1:120,
2:19 and 2:24, which removed brackets inside Hebrew words (`[…]תי`, `ו[…]י`, `[…]נו`), match what I had planned. I edited
on top of their version with exact-string replacements.

**Tool-fix escapes in MW and MK (as instructed).** I removed the three escapes that the tool fixes made unnecessary: MW
96b (`רועה`, *ú-e-eš-ta-*), MW 133b (`יראה`, *a-uš-*) and MK 38 (`השבועה`, *NIŠ*). No `[היתר …]` is left in MW or MK.
`verify MW MK --strict` gives 0 problems.

**Lines changed in HP (`>` lines, 11):**
- Brackets (6): 1:17, 1:27, 1:30, 1:64, 1:100, 1:154.
- Tense or mood (1): 1:10.
- Fidelity (3): 1:41, 1:123, 2:20.
- Hebrew (1): 1:28.

I also changed the פירוק bullets of these entries to match. Separately, 8 lines of notes and intro were changed for
reserved words and the Hebrew.

**Notable fixes.**
- Brackets:
  - 1:17 `[… ההשפלה, אם בנפש] הייתה` → `[… ההשפלה, אם] בנפש הייתה`. The ZI sign is partly preserved (`Z]I-an-za`), so the
    line now matches 1:16 and 1:33.
  - 1:27 `[אֵלַת־הַשֶּׁמֶשׁ שֶׁל] אֲרִינָּה` → `[… של] אֲרִינָּה`. The Sun-goddess is restored only in HPM's German, and
    the composite has an empty break there. In the same line, `[EGIR-p]a` keeps only its last sign, so it becomes
    `[בחזרה]`.
  - 1:30: removed a `[…]` after *nini[kta]*, which the composite does not have.
  - 1:64 *ḫa-[an-da-aš]* (only one sign preserved) → `[למען]`.
  - 1:100 `{URU}n[e-ri-iq-qa-an URU-an]` → `[את העיר נֵרִיק]`. Only the first sign survives, and the translator's
    `את [העיר] נֵרִיק` left the restored name unbracketed.
  - 1:154 `[{URU}ḫa-at-tu]-ša-aš` (only the ending is preserved) → `[של חַתּוּשָׁה]`.
- Tense or mood: 1:10 *mān* "if" (HPM "falls"): `וכאשר` → `ואם`. The king does not concede that his father offended the
  gods.
- Fidelity:
  - 1:41 is a relative clause that depends on 1:42 (HPM "welcher Gottheit er … gab, [auch] in jenen Befehl …"). The
    draft made it a main clause. It now reads `… לאיזה אֵל שהיה נותן (אותם) –`.
  - 1:123 addresses two deities with a 2pl verb (*iyatten*). The draft's singular feminine `ואילו אַתְּ,` was dropped.
  - 2:20 *ANA NINDA.KAŠ* is a dative: `ולחם־השכר` → `וללחם־השכר`.
- Hebrew: 1:28 `לִמְשֹׁךְ` is now unvocalized `למשוך`, as in 1:60.
- Reserved words in the notes' own prose:
  - 1:6 note: `שורת שבח` (`שבח` is gated to *walliya-*) → `מליצה`.
  - 1:46 note: `שם השאול` → `שם העולם התחתון`, as in the MW review.
  - 1:97 note: `בתהום` → `במצולות`.
  - 1:106 note: `מה שהאל רצה` → `ביקש`.
  - 1:116 note: `שבועה של נאמנות` (*aggallu* is not *lingai-*) → `הצהרה`.
  - 1:58 note: `האשמה` → `האחריות`.
  - 1:13 note: `באשמת כשפים` → `כמכשפה`.
  - Intro: `אינו מודה באשמה` → `אינו מודה בדבר`.
- Names: in the 1:13 note, `שֻׁפִּילוּלִיוּמָה` → `שׁוּפִּילוּלִיוּמָה`, the P1 form.

**Left open for the coordinator.**
- *uttar* is rendered `עניין` throughout HP (1:53–1:61, 1:155–1:163; PD 1:83), against `דבר` in the rest of the Hittite
  corpora. Inside HP it separates *uttar* from *memiya-* `דבר`, but HP 1:112 has *uddār* `הדברים`. I left this to the
  lead.
- Some partial restorations are borderline and I left them as drafted. Each keeps the first sign or most of the stem:
  1:16 `and[a k]wiš`, 1:25 `[n=a]t` `[ואותו]`, 1:40 `d[ašket]` `[היה לוקח]`, 1:43 `{f}da-n[u-ḫé-pa]`, 1:89 `š[akti]`,
  1:91 `{URU}ḫa-at-[tu-ša-an]`, 1:128 `da[liyaši]`.
- `ואַתְּ,` before a vocative and an imperative (1:59, 1:127, 1:130, 1:138) adds a pronoun the Hittite lacks. AR, GA and
  PD do the same, so I kept it as house style.
- 1:61 *parā iya-* `קידם` (HPM "begangen") stands; 1:53 and 1:55 have plain *iya-* `עשה`.
- The translator's gate and name bugs and cruxes are in `proposals-HP-PD.md`, not repeated here.
