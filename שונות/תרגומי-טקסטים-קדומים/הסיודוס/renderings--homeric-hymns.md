# The Homeric Hymns – renderings (Round 15 run 6, 2026-12-26)

Binds projects 4–8 (keys DM, AP, HR, AF, HY). Everything in `renderings.md` binds them too: the names §3, the grammar
mapping §4, the key terms §5, the LXX layer §6, the reserved words §7, the formulas §8 and the merged lists §11 and §14.
This file holds only what the hymns add. `hesiod_tools.py` reads §3.1, §3.2, §8 and §10 of it for the hymn keys only.
The rows are the coordinator's drafts: a translator who has a better word says so, with the reason, in his proposals.

## 1. The texts and the base

| KEY | Text | Folder | Lines |
|---|---|---|---|
| DM | to Demeter (hymn 2) | `4-ההימנון-לדמטר/` | 498 (1–495, 137a, 236a, 403a) |
| AP | to Apollo (3), Delian and Pythian | `5-ההימנון-לאפולון/` | 552 |
| HR | to Hermes (4) | `6-ההימנון-להרמס/` | 586 |
| AF | to Aphrodite (5) | `7-ההימנון-לאפרודיטה/` | 293 |
| HY | hymns 1 and 6–33, labels `<hymn>.<line>` | `8-ההימנונות-הקצרים/` | 413 |

Base: Evelyn-White 1914 (Perseus). Word analysis: AGDT for DM, GLAUx (automatic; its lemmas err) for the rest, ours for hymn 8.
**The base's marks, and the Hebrew:**
- `[ ]` inside a line: the one manuscript of Demeter is torn at 387–401 and 462–470, and the words in `[ ]` are the editors'. A Hebrew word is
  bracketed when its stem is theirs; never inside a word.
- `{השלמה}` + the whole line in one pair of `[ ]`: a line that stands in no manuscript; a modern editor wrote it for a place where he thought a line lost.
- `{חשודה}`: a line that Evelyn-White brackets as a doublet or an addition (AP 136–138, HY 18.12).
- `[…]` at the head of a line: lines are lost before it. `†` in the Greek: a corrupt place; the Hebrew marks the word with `?` or `*…*`.

## 2. What the hymns are, for the translator
- A hymn **opens** by naming the god and **closes** by greeting it (χαῖρε) and passing to "another song": it was the prelude to a longer recital. The openings and the closings are the table §8, one Hebrew for each Greek string.
- **Demeter:** the rape is told in the text's own verb, ἁρπάζω `חטף`, "against her will", with Zeus's consent: line, heading and note neither soften nor enlarge it. No "wedding" where the text has none. The Descents of Inana and Ištar, Baal and Mot are named in notes only.
- **Hermes is comic**, and the Hebrew must laugh with it: the baby's solemn oaths, legal language about stolen cows, epic epithets on a tortoise. Keep the high formula high; the joke is the contrast. No slang.
- **Aphrodite:** her own shame (αἶσχος, ὄνειδος) and the word "love" stay what the Greek says.
- Greece had no contact with Israel in these poems: a shared motif, or a word that the Septuagint uses.

## 3. Names

### 3.1 The table (Lemma as the word analysis has it, slips included | Hebrew | ★ always vocalized | note)
A Hebrew string without its last letter (`קִילֵנ`) serves the noun and the adjective (`קִילֵנָה`, `הַקִּילֵנִי`).

| Lemma | Hebrew | ★ | Note |
|---|---|---|---|
| Δήμητηρ | דֶּמֶטֶר |  | slip for Δημήτηρ |
| Ἀιδωνεύς | אַיְדוֹנֵאוּס |  | the long form of Hades' name |
| Δηώ | דֵּאוֹ |  | Demeter's short name |
| Μαιάς | מָאיָה |  | = Μαῖα |
| Κυλλήνη / Κυλλήνιος | קִילֵנ |  | the mountain in Arcadia; "of Kyllene" `הקילני` |
| Ἀγχίσης | אַנְכִיסֵס |  |  |
| Δῆλος / Δήλιος / Δηλιάς | דֵּלוֹס / דֵּלִי / דֵּלִי |  | "of Delos" `הדלי`, pl. f. `הדליות`: write `של דֵּלוֹס` where `הדלי` ("the bucket") would be heard |
| Κελεός | קֶלֵאוֹס |  |  |
| Μετανείρα | מֶטָנֵירָה |  |  |
| Πύλος / Πυλοιγενής | פִּילוֹס |  |  |
| Πελοπόννησος | פֶּלוֹפּוֹנֶסוֹס |  |  |
| Κρῖσα / Κρισαῖος | קְרִיסָה |  | also "collapse": vocalize at every place |
| Παρνασός | פַּרְנָסוֹס |  |  |
| Κρής | כְּרֵתִים |  | the men of Crete: `אנשי כרתים` |
| Ἀλφειός | אַלְפֵיאוֹס |  |  |
| Ἐλευσίς / Ἐλευσίνιος | אֶלֶאוּסִיס |  | the Eleusinians: `אנשי אלאוסיס` |
| Τελφούσα / Τελφοῦσα / Τελφούσιος | טֶלְפוּסָה |  | nymph and spring |
| Λητοΐδης / Λητοίδης | בֶּן־לֵטוֹ |  | Apollo |
| Πολυσημάντωρ | מוֹשֵׁל־הָרַבִּים |  | Hades: "who gives orders to many" |
| Πολυδέγμων | מְקַבֵּל־הָרַבִּים |  | Hades: "who receives many" |
| Πολυδέκτης | קוֹלֵט־הָרַבִּים |  | Hades, the same thought in another word |
| Τριπτόλεμος | טְרִיפְּטוֹלֶמוֹס |  |  |
| Διοκλέης / Διόκλος | דִּיּוֹקְלֵס |  |  |
| Πολύξεινος | פּוֹלִיקְסֵינוֹס |  |  |
| Εὔμολπος | אֶאוּמוֹלְפּוֹס |  | "good singer" (a note) |
| Δολίχος | דּוֹלִיכוֹס |  |  |
| Καλλιδίκη / Κλεισιδίκη / Δημώ / Καλλιθόη | קַלִּידִיקָה / קְלֵיסִידִיקָה / דֵּמוֹ / קַלִּיתוֹאָה |  | the daughters of Keleos |
| Ἰάμβη | יַמְבָּה |  |  |
| Δήμοφων / Δημοφόων | דֶּמוֹפוֹאוֹן |  |  |
| Περσαῖος | פֶּרְסַיְאוֹס |  |  |
| Κύνθος / Κύνθιος | קִינְת |  | write `קִינְתוֹס`; "Kynthian" `הקינתי` |
| Ἴδη | אִידָה | ★ | the mountain; bare, "Yiddish"-like or `אידה` |
| Ὀγχηστός / Ὀγχηστόνδε | אוֹנְכֶסְטוֹס |  |  |
| Ἀρκαδία | אַרְקַדְיָה |  |  |
| Τυνδαρίδης / Τυνδαρίς | בְּנֵי־טִינְדָּרֵאוֹס |  | the Dioskouroi (HY 33.2 lemma is a slip) |
| Κάστωρ | קַסְטוֹר |  |  |
| Πολυδεύκης | פּוֹלִידֶאוּקֵס |  |  |
| Λήδη | לֵדָה | ★ | also "birth": a footnote |
| Ταύγετον | טָאִיגֶטוֹס |  |  |
| Πάρος | פָּארוֹס |  |  |
| Εὔβοια | אֶאוּבוֹיָה |  | as WD |
| Αἰγαί | אַיְגַי |  |  |
| Θρᾷξ | תְּרַקְיָה |  | "Thracian": `של תרקיה` |
| Σάμος / Χίος / Κλάρος / Μίλητος / Νάξος | סָמוֹס / כִיּוֹס / קְלָרוֹס / מִילֵטוֹס / נַקְסוֹס |  |  |
| Ἰάονες | הָאִיּוֹנִים |  | [cognate] of `יָוָן` (Gen 10:2): in the note; `היוונים` would mean all Greeks |
| Λεύκιππος | לֶאוּקִיפּוֹס |  |  |
| Εὐρώπη | אֵירוֹפָּה |  | here the mainland north of the Isthmus: a footnote |
| Αἴγυπτος | מִצְרַיִם |  | the biblical name |
| Φοινίκη | פֶנִיקְיָה |  |  |
| Ὀτρεύς | אוֹטְרֵאוּס |  |  |
| Πάν | פָּאן |  |  |
| Εὐρυφάεσσα | אֶאוּרִיפָאֶסָּה |  | "wide-shining" (a note) |
| Τυφῶν | טִיפוֹאֶוּס |  | one Hebrew for Τυφάων and Τυφωεύς, as TH |
| Τροφώνιος / Ἀγαμήδης / Ἐργῖνος | טְרוֹפוֹנִיּוֹס / אָגָמֵדֵס / אֶרְגִינוֹס |  |  |
| Πύθιος | פִּית |  | write `הַפִּיתִי`; the pun with πύθω "rot" `הִרְקִיב` is told in a note |
| Δελφίνιος | דֶּלְפִינִי |  | write `הַדֶּלְפִינִי`; δελφίς `דּוֹלְפִין` |
| Κνωσσός / Κνωσός | קְנוֹסוֹס |  |  |
| Μινώϊος | מִינוֹס |  | "of Minos" |
| Ἰηπαιήων | אִיֵּה־פָּאָן |  | the cry and the god's title |
| Πυθών | פִּיתוֹ |  | HR 178 |
| Κύπρις | קִיפְּרִיס |  | "the Cyprian" |
| Πάφος | פָּאפוֹס |  |  |
| Φρυγία / Φρύξ | פְרִיגְיָה |  |  |
| Αἰνείας | אַיְנֵיאָס |  | from αἰνός "dreadful" `מחריד` (AF 198: the pun in a footnote) |
| Γανυμήδης | גָּנִימֵדֵס |  |  |
| Τιθωνός | טִיתוֹנוֹס |  |  |
| Σειληνός | הַסִּילֵנִים |  |  |
| Ἴλιος | אִילְיוֹס |  | Troy |
| Νύση / Νῦσα / Νύσιος | נִיסָה / נִיסָה / נִיסָה |  |  |
| Ἀσκληπιός | אַסְקְלֶפְּיוֹס |  |  |
| Κορωνίς | קוֹרוֹנִיס |  |  |
| Φλεγύης / Φλέγυες | פְלֶגִי |  | write `פְלֶגִיאָס`, pl. `הַפְלֶגִים` |
| Σαλαμίς | סָלָמִיס |  |  |
| Σμύρνα | סְמִירְנָה |  |  |
| Μέλητος | מֶלֵס |  | the river Meles |
| Ὑπεριονίδης | בֶּן־הִיפֶּרִיּוֹן |  |  |
| Ἁρμονία | הַרְמוֹנְיָה |  | as TH |
| Ἰνωπός | אִינוֹפּוֹס |  |  |
| Ὀρτυγία | אוֹרְטִיגִיָּה |  |  |
| Πήλιον / Σκῦρος / Λῆμνος / Λέσβος / Ἴμβρος | פֵּלִיּוֹן / סְקִירוֹס / לֵמְנוֹס / לֶסְבּוֹס / אִימְבְּרוֹס |  |  |
| Δελφοί | דֶּלְפִי |  |  |

Every other name (the islands and towns of AP 30–44, 409–439, the Oceanids of DM 418–423 …): by `renderings.md` §2.3; the Oceanids that TH 349–361 has, exactly as there (`lemma`, `grep`).

### 3.2 Speaking names translated (as `renderings.md` §3.2)

| Greek | Hebrew (name) | The common noun | Note |
|---|---|---|---|
| Ἠχώ | `הֵד` | ἠχώ `הֵד` | HY 19.21 |
| Πλοῦτος | `עֹשֶׁר` ★ | πλοῦτος `עֹשֶׁר` | DM 489, as TH 969 |

Helios is `שֶׁמֶשׁ` (masculine, a name), Selene `יָרֵחַ` (feminine), Dawn `שַׁחַר` (feminine), Earth `אֶרֶץ`: `renderings.md` §3.2.

## 5. Words fixed for the hymns (Greek | Hebrew | note)

| Greek | Hebrew | Note |
|---|---|---|
| ἁρπάζω, ἀναρπάζω | `חטף` | TH 914; the LXX's word for `חָטַף` (Judg 21:21) |
| ἀέκουσα, ἀεκαζομένη | `בעל כורחה` | |
| νηός | `מקדש` | as TH 990 (the gate is licensed). The LXX's ναός is `הֵיכָל`, reserved here: a note |
| ὕμνος / ὑμνέω | `הימנון` / `רינן` | WD 657 has `רינה` for the contest song: a split by sense |
| σεμνός / αἰδοῖος / πότνια | `נשגב` / `נערץ` / `גבירה` | |
| αἰδώς | `בושה` (shame) / `יראת־כבוד` (reverence) | by sense, as SH 354; σέβας `יראה` |
| χαῖρε, χαίρετε | `שלום לך` / `שלום לכם, לכן` | the LXX's χαίρειν = `שָׁלוֹם`; χαίρω "rejoice" `שמח` |
| ἱλάσκομαι, ἵλαμαι | `ריצה` | never the root כפר |
| ἑκάεργος / ἑκηβόλος, ἑκατηβόλος, ἕκατος | `פועל־מרחוק` / `פוגע־מרחוק` | |
| ἐριούνιος | `רב־התועלת` | the meaning is disputed: a footnote once |
| διάκτορος | `המוביל` | as WD 68 |
| κύδιμος, κυδρός / ἐρικυδής | `מפואר` / `רב־התפארת` | |
| κρατύς | `החזק` | κρατερός, καρτερός `עז` |
| πίων | `דשן` (temple, land) / `שמן` (meat) | |
| περικαλλής | `יפהפה` | |
| ἐυπλόκαμος, καλλιπλόκαμος | `יפת־הצמות`, `נאת־הצמות` | ἠύκομος `יפת־השיער`, καλλίκομος `נאת־השיער` |
| ἐυστέφανος / καλλιστέφανος | `יפת־העטרה` / `נאת־העטרה` | |
| βαθύζωνος / βαθύκολπος | `נמוכת־החגורה` / `עמוקת־החיק` | ἐύζωνος `יפת־החגורה` |
| καλυκῶπις | `שפניה כניצן` | |
| βοῶπις | `בעלת־עיני־הפרה` | as TH 355 |
| χρυσάορος | `זהוב־החרב`, `זהובת־החרב` | |
| ἀγλαόκαρπος / ἀγλαόδωρος / ὡρηφόρος | `מזהיר־הפרי` / `מזהירת־המתנות` / `מביאת־העונות` | |
| χρηστήριον | `אורקל` | μαντεία, μαντεῖον `ניבוי`, `מקום־ניבוי`; μάντις `חוזה־עתידות`; `נביא`, `נבואה`, `קסם` never |
| θεμιστεύω | `פסק את הדין` | |
| τρίπους | `חצובה` | as WD 657 |
| δράκαινα | `דרקונית` | δράκων `דרקון` |
| δελφίς | `דולפין` | |
| βοῦς (the stolen herd, feminine) | `פרה`, `פרות` | elsewhere `שור`, `בקר` as before |
| χέλυς, χελώνη | `צב` | |
| κίθαρις, κιθάρα | `קיתרוס` | [cognate: `קַיתְרוֹס`, Dan 3:5, is this very word]; φόρμιγξ `כינור`, λύρα `לִירָה` ★ (bare: the pound) |
| κλέπτης, φηλητής / ληιστήρ | `גנב` / `שודד` | |
| κερδαλέος / δόλιος / ποικιλομήτης, αἱμυλομήτης | `נכלולי` / `ערמומי` / free, recorded | |
| κηρύκειον, ῥάβδος | `מטה`, `שרביט` | σκῆπτρον is `שרביט`: ῥάβδος takes `מטה` |
| κυκεών | `קִיקֵאוֹן` ★ | a drink of barley, water and mint: a footnote |
| ὄργια / τελετή | `טקסים` / `טקס־כניסה` | "mysteries" only in notes |
| ἀγήρως, ἀγήραος | `אינו מזקין` | as TH 949 |
| νύμφη | `נימפה` | a bride: by sense, never `כלה` |
| ἔπος, μῦθος | `דבר`, `מילים` | |
| ἔκγονος, γόνος | `צאצא` | τέκνον too |

## 7. Reserved in the hymns beside `renderings.md` §7
Never in a line, a heading, an introduction, or a note as the text's own word: `הללויה`, `תהילים`, `מזמור`, `ישועה` and the root ישע, `חסד`, `סלה`, `אמן`, `משיח`, `תורה`, `מצווה`, `נביא`, `נבואה`, `קסם`, `מלאך`, `כפרה` and `כיפר`,
`גאולה`, `תמוז`, `תחייה`, `עצי עדן`. Demeter: no `ירידה לשאול`, no `אונס` or `כלולות` as the line's word (ἁρπάζω is `חטף`; γάμος `נישואים` only where γάμος stands).

## 8. Formulas (id | Greek regex | Hebrew regex | where)

| Id | Greek (regex) | Hebrew (regex) | Lines |
|---|---|---|---|
| H1 | `και αλλησ μνησομ αοιδησ` | `ואני אזכור גם (אותך\|אתכם\|אתכן) וגם שירה אחרת` | the closing of 12 hymns |
| H2 | `και συ μεν ουτω χαιρε` | `וכך שלום לך` | the farewell of 11 hymns |
| H3 | `σευ δ εγω αρξαμενοσ μεταβησομαι αλλον εσ υμνον` | `ואחרי שהתחלתי בך אעבור אל הימנון אחר` | AF 293, HY 9.9, 18.11 |
| H4 | `αρχομ αειδειν` | `אתחיל לשיר` | the opening of 8 hymns |
| H5 | `ιλαμαι δε σ αοιδη` | `ואני מרצה אותך בשירה` | HY 19.48, 21.5 |
| H6 | `ηματα παντα` | `כל הימים` | 13 |
| H7 | `επεα πτεροεντα προσηυδα` | `מכונפות` | say `פנה אליו במילים מכונפות` (SH) |
| H8 | `κελαινεφει κρονιωνι` | `בן־קרונוס שחור־העננים` | 7 |
| H9 | `τερπικεραυν` | `המתענג־בחזיז` | 4 |
| H10 | `αναξ εκαεργοσ απολλων` | `האדון אפולון הפועל־מרחוק` | 6 |
| H11 | `εκαεργ` | `פועל־מרחוק` | every ἑκάεργος |
| H12 | `εκηβολ\|εκατηβολ\|\bεκατοιο\|\bεκατου\b` | `פוגע־מרחוק` | every ἑκηβόλος, ἑκατηβόλος, ἕκατος |
| H13 | `αργυροτοξ` | `קשת־הכסף` | write `בעל־קשת־הכסף` |
| H14 | `εριουνι` | `רב־התועלת` | Hermes |
| H15 | `διακτορ` | `המוביל` | Hermes |
| H16 | `κυδιμ` | `מפואר` | Hermes |
| H17 | `ερικυδ` | `ר(ב\|בת)־התפארת` | Leto, Apollo |
| H18 | `κρατυσ αργειφοντησ` | `קוטל־ארגוס החזק` | 5 |
| H19 | `ευσκοπ` | `חד־המבט` | 3+ |
| H20 | `μητιετα` | `רב־התבונה` | 7 |
| H21 | `βαρυκτυποσ ευρυοπα ζευσ` | `זאוס כבד־הרעם רחב־המבט` | DM 3, 334, 441, 460 |
| H22 | `ευρυοπα ζευσ\|ευρυοπα ζην` | `רחב־המבט` | 6 |
| H23 | `τεληεσσασ εκατομβασ` | `זבחי־מאה שלמים` | 5 |
| H24 | `αλσεα δενδρηεντα` | `חורשות עתירות־עצים` | 5 |
| H25 | `πιονα νηον\|πιονι νηω` | `מקדש(י\|)( \|־\|)?(ה\|)(דשן)\|מקדש.? דשן\|מקדש(ך\|י\|ו) הדשן` | 9 |
| H26 | `περικαλλεα νηον` | `מקדש יפהפה` | 4 |
| H27 | `επιχθονιων ανθρωπων` | `בני האדם אשר על פני האדמה` | 5; TH 416 |
| H28 | `θνητων ανθρωπων\|θνητοισ ανθρωποισ\|θνητουσ τ ανθρωπουσ` | `בני האדם בני־התמותה` | 14; TH 588, 887 |
| H29 | `θεων αιειγενεταων` | `הקיימים לעד` | DM 36, 322, HR 537; TH 548 |
| H30 | `ζοφον ηεροεντα` | `האופל הערפילי` | DM 80, 403a, 446, 464; TH 653 |
| H31 | `ευστεφανοσ δημητηρ` | `דמטר יפת־העטרה` | 4 |
| H32 | `καλλιστεφανοσ` | `נאת־העטרה` | 3 |
| H33 | `ηυκομ` | `יפת־השיער` | |
| H34 | `ευπλοκαμ` | `יפת־הצמות` | |
| H35 | `λευκωλεν` | `צחורת־הזרועות` | |
| H36 | `βοωπισ` | `בעלת־עיני־הפרה` | AP 332, 348, 353 |
| H37 | `ευζων` | `יפת־החגורה` | Metaneira |
| H38 | `βαθυζων` | `נמוכ(ת\|ות)־החגורה` | |
| H39 | `φιλομμειδ` | `אוהבת־הצחוק` | |
| H40 | `γυναικων θηλυτεραων` | `הנשים הנקבות` | DM 119, 167, 222; TH 590 |
| H41 | `γλυκυν ιμερον` | `כיסוף מתוק` | 4 |
| H42 | `ερμησ μυθοισιν αμειβετο κερδαλεοισιν?` | `השיב הרמס במילים נכלוליות` | HR 162, 260, 463 |
| H43 | `και μιν προσ μυθον εειπε` | `ואמר(ה)? (לו\|לה\|אליו\|אליה) את הדבר הזה` | 4 |
| H44 | `εποσ τ εφατ εκ τ ονομαζεν` | `דבר אמר(ה)? וקרא(ה)? בשמ(ו\|ה)` | AF 144, 176 |
| H45 | `κυλληνησ μεδεοντα` | `המושל בקילנה` | HR 2, HY 18.2; TH 54 |
| H46 | `βοων ιφθιμα καρηνα` | `ראשי הפרות האיתנים` | HR 94, 302, 394, 402 |
| H47 | `διδου δ αρετην τε και ολβον` | `ותן מעלה ושפע` | HY 15.9, 20.8 |
| H48 | `βιοτον θυμηρ` | `מחיה משמחת־לב` | DM 494, HY 30.18, 31.17 |
| H49 | `κυανοχαιτ` | `כחול־הרעמה` | |
| H50 | `κυανοπεπλ` | `כחולת־הגלימה` | |
| H51 | `τανυσφυρ` | `דקת־הקרסוליים` | |
| H52 | `αγηρ(?:ωσ\|αον\|αοσ\|ων\|ω)` | `מזקי[ןנ]` | |
| H53 | `πελοποννησον πιειραν` | `פלופונסוס הדשנה` | AP 250, 290, 419, 432 |
| H54 | `ενθα και ενθα` | `לכאן ולכאן` | 6 |
| H55 | `μακαρ` | `מאושר` | |
| H56 | `^ωσ (?:αρ )?(?:εφη\|φατο\|εφατ\|εφαθ\|φαθ)` | `כך (אמר\|אמרה)` | |
| H57 | `^ωσ (?:αρα? )?(?:ειπων\|ειπουσα\|φωνησα)` | `כך (אמר\|אמרה\|דיבר\|דיברה)` | a participle: `כך אמר, ו…` |

Free strings that return (the first copy decides, the later ones copy): `brief` shows them as "=" and "~".

## 10. Self-test lines

| Line | Expect | Hebrew |
|---|---|---|
| DM 1 | ok | את דֶּמֶטֶר יפת־השיער, האֵלָה הנשגבת, אתחיל לשיר, |
| DM 1 | err | את דֶּמֶטֶר יפת־השיער, האלה הנשגבת, אתחיל לשיר, |
| DM 495 | ok | ואני אזכור גם אותך, וגם שירה אחרת. |
| DM 495 | err | ואני אזכור גם אותך, וגם מזמור אחר. |
| DM 38 | err | והדהדו פסגות ההרים ומעמקי הים |
| DM 137a | err | [הורו לי זאת בבירור, כדי שאדע,] |
| DM 137a | ok | {השלמה} [הורו לי זאת בבירור, כדי שאדע,] |
| HR 526a | ok | {השלמה} [שלח האב נשר; והוא נשבע: "אכן, אותך לבדך] |

## 11. Merged from the translators
