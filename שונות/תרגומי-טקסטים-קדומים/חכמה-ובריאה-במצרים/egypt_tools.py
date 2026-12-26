"""Tools of the Egyptian corpus (`חכמה-ובריאה-במצרים/`: the Instruction of Amenemope, the Egyptian creation texts, the
Book of the Heavenly Cow). Run with python3 -I -B from any folder.

    python3 -I -B egypt_tools.py units                    the texts (KEYs), their project folder and line counts
    python3 -I -B egypt_tools.py data KEY [FROM [TO]]     a translator's line data: each base line (with the bracket
                                                         marks), every word with its TLA lemma id, morphology and the
                                                         TLA's German gloss in context, the fixed lines (renderings §7)
                                                         and the lines of the corpus that repeat it, with their Hebrew
    python3 -I -B egypt_tools.py tr KEY [FROM [TO]]       the TLA's (or El Hawary's) German sentence translation: rank 3,
                                                         read only AFTER drafting the lines (guidelines §3)
    python3 -I -B egypt_tools.py fill FILE…               replace every `@` under a `### <label>` by the exact base line
    python3 -I -B egypt_tools.py lex '<regex>'            every corpus line whose transliteration or lemma id matches,
                                                         with its Hebrew: how a word was rendered so far
    python3 -I -B egypt_tools.py lemma TLA-ID|'<regex>'   the forms and German glosses of a TLA lemma (or the lemmas
                                                         whose German gloss matches) across the base texts
    python3 -I -B egypt_tools.py verify [KEY…] [--strict]
    python3 -I -B egypt_tools.py build [KEY…]             translation-<KEY>.rtl.md + each project's translation.rtl.md
    python3 -I -B egypt_tools.py grep '<regex>' [--all]   the unvocalized `>` lines of this corpus (--all: of every
                                                         corpus in the folder), with the source line
    python3 -I -B egypt_tools.py gates                    print the reserved / gated words, traps and formulas
    python3 -I -B egypt_tools.py selftest                 run the gates on the test lines of renderings.md §9

KEYs (renderings.md §1): AM (Amenemope, pBM EA 10474, labels page.line "1.1"…"28.1"), MK (Merikare E 130–138,
pPetersburg 1116A vs., labels "E130"…), MT (the Memphite Theology, Shabaka Stone, El Hawary's line labels "1a"…"64"),
PT571 PT486 PT527 PT600 (Pyramid Text spells, AED wall labels, e.g. "P/V/W.34"), HC (the Heavenly Cow, KV 17 Seti I,
columns "1"…"95"). Annotated file: <project>/annotated-<KEY>.rtl.md.

Base texts (../sources/): AED-TEI (TLA 2018, CC BY-SA 4.0) read through ../tools/aed2md.py; the Memphite Theology from
El-Hawary-2010--Wortschoepfung--OBO-243/memphite-transliteration.tsv (our transcription of El Hawary's edition).

verify checks, per file:
  1. every entry `### <label>` has exactly one `> ` line; entries follow the base's line list (none missing,
     duplicated or out of order; a placeholder `<!-- טרם תורגם: … -->` makes missing lines a note unless --strict);
  2. the backticked line under each heading equals the base line exactly (use `@` + fill);
  3. translation-<KEY>.rtl.md (if built) equals the `>` lines;
  4. RESERVED Hebrew strings in the bracket-free unvocalized `>` line: an error unless the line's licence text (its
     transliteration + TLA lemma ids) matches the licensing regex (renderings.md §5);
  5. TRAPS: unvocalized strings that read as another Hebrew word (renderings.md §5.3);
  6. FORMULAS: where the source line has a fixed formula, the Hebrew must have its fixed rendering (§6);
  7. FIXED lines (§7): the `>` line equals the fixed Hebrew (brackets, marks, punctuation and niqqud ignored), or the
     entry says `[סטייה מן הקבוע: <reason>]`;
  8. repeated lines (identical bracket-free source, 3+ words) with different Hebrew are listed (justify or fix).
Exit code 1 on any error of 1–7.
"""
import difflib
import functools
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import aed2md  # noqa: E402
sys.path.insert(0, HERE)
import ebers_tables  # noqa: E402

AED = os.path.join(ROOT, "sources", "AED-TEI")
MT_TSV = os.path.join(ROOT, "sources", "El-Hawary-2010--Wortschoepfung--OBO-243", "memphite-transliteration.tsv")
MT_DE = os.path.join(ROOT, "sources", "El-Hawary-2010--Wortschoepfung--OBO-243", "memphite-german.tsv")

P1 = "1-מוסר-אמנמופה"
P2 = "2-בריאה-במצרים"
P3 = "3-ספר-הפרה-השמימית"
# the tales and Book of the Dead 125 (Round 5 run 6, 2026-10-31)
P4 = "4-מעשה-בשני-האחים"
P5 = "5-פפירוס-וסטקר"
P6 = "6-ספר-המתים-של-נו"
P7 = "7-סינוהה"
P8 = "8-המלח-הנטרף"
# the Instruction for Merikare, whole (Round 6 run 2, 2026-11-06)
P9 = "9-מוסר-למריכרע"
# the Pyramid Texts of Unas, the whole pyramid (Round 8 run 1, 2026-11-13)
P10 = "10-טקסטי-הפירמידה-של-אונאס"
# the Instructions, each whole papyrus (Round 9 run 4, 2026-11-16)
P11 = "11-פפירוס-פריס"
P12 = "12-פפירוס-סאלייה-2"
P13 = "13-מוסר-אני"
P14 = "14-נבואת-נפרתי"
P15 = "15-תלונות-חחפרעסנב"
# the great discourses and the Late Ramesside Letters (Round 10 run 3, 2026-12-21)
P16 = "16-הכפרי-צח-הלשון"
P17 = "17-שיחת-האיש-עם-הבא-שלו"
P18 = "18-דברי-איפואר"
P19 = "19-מכתבי-סוף-ימי-רעמסס"
# pBremner-Rhind whole, the Victory Stela of Piye, the Heqanakht letters, letters to the dead (Round 11 run 3, 2026-12-23)
P20 = "20-פפירוס-ברמנר-רינד"
P21 = "21-אסטלת-הניצחון-של-פיי"
P22 = "22-מכתבי-חקא-נחט"
P23 = "23-מכתבים-אל-המתים"
# the love songs, the harpers' songs, papyrus Chester Beatty IV, the Aten hymns (Round 12 run 4, 2026-12-23)
P24 = "24-שירי-האהבה"
P25 = "25-שירי-הנוגנים-בנבל"
P26 = "26-פפירוס-צסטר-ביטי-4"
P27 = "27-הימנוני-האטון"
# the Late Egyptian tales, Wenamun, Kadesh, the letter of Hori (Round 13 run 5, 2026-12-23)
P28 = "28-מריבת-חורוס-וסת"
P29 = "29-סיפורי-הממלכה-החדשה"
P30 = "30-מסע-ון-אמון"
P31 = "31-קרב-קדש"
P32 = "32-מכתבו-של-חורי"
# Round 14 run 1: papyrus Ebers (renderings §19); its base table and composed entries: ebers_tables.py
P33 = ebers_tables.P33
PROJECTS = (P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P31, P32, P33)
EBERS = {f"EB{i}" for i in range(1, 13)}   # Round 14 run 1: papyrus Ebers (renderings §19)
INSTR = {"KG", "PH", "AH", "KH", "NH", "AD", "AN", "NF", "KP"}   # Round 9 run 4: the Instructions (renderings §14)
DISC = {"PE", "BA", "IP"}   # Round 10 run 3: the discourses (renderings §15)
LETTERS = {"LR1", "LR2", "LR3"}   # Round 10 run 3: the Late Ramesside Letters (renderings §15)
BREM = {"BR1", "BR2", "BR3", "BR4", "BR5", "BR6", "BR7"}   # Round 11 run 3: pBremner-Rhind (renderings §16)
RUN11 = BREM | {"PI", "HK", "LD"}   # Round 11 run 3: every key of the run
LOVE = {"LO1", "LO2", "LO3"}   # Round 12 run 4: the love songs (renderings §17)
HARP = {"HR1", "HR2"}   # … the harpers' songs
ATEN = {"AT1", "AT2"}   # … the Aten hymns
RUN12 = LOVE | HARP | ATEN | {"CB1", "CB2"}   # Round 12 run 4: every key of the run
LATE_TALES = {"HS1", "HS2", "DP", "TF", "JP"}   # Round 13 run 5: Horus and Seth, the other tales (renderings §18)
KADESH = {"KD1", "KD2", "KB"}   # … the Poem and the Bulletin of Kadesh
HORI = {"HO1", "HO2"}   # … the letter of Hori (pAnastasi I)
RUN13 = LATE_TALES | KADESH | HORI | {"WN1", "WN2"}   # Round 13 run 5: every key of the run
WISE = RUN13 | RUN12 | RUN11 | INSTR | DISC | LETTERS   # the Instructions' gates (Proverbs', Qohelet's, the prophets' words) since Round 10 run 3
UNAS = {f"UN{i}" for i in range(1, 10)}
NU_KEYS = {f"NU{i}" for i in range(1, 11)}
BOOK = NU_KEYS | {"BD", "CH"}   # the Book of the Dead keys (formulas scoped to them: renderings §12)
# the gates scoped to the tales (RESERVED entries with a key set); since Round 6 run 2 also the Book of the Dead and
# Merikare (the Decalogue / Ps 15 / Ps 24 / Deut 26 words concern them as much as BD 125)
TALES = {"TB", "WE", "BD", "SI", "SS"} | RUN13 | RUN12 | RUN11 | BOOK | {"MR"} | UNAS | INSTR | DISC | LETTERS   # DISC, LETTERS since Round 10 run 3; INSTR since Round 9 run 4; the gates scoped to the tales (RESERVED entries with a key set); UNAS since Round 8 run 1

# The Book of the Dead of Nu (pBM EA 10477), whole (Round 6 run 2, 2026-11-06): the papyrus's 136 AED chapter texts in
# the papyrus's order (the Bonn Totenbuch-Projekt's object record TM 134299, "Inhalt"; ../sources/AED-TEI/README.md),
# as (chapter token, AED title, TLA id). The chapter token opens every label: "17.1", "64L.3", "149.S1". Chapter 125
# is the KEY BD (Round 5 run 6), in its place between NU8 and NU9.
NU_ORDER = [
    ("17", "Tb 017", "AWPP4QCZNZF5NDZE5HKLKRNOJQ"),
    ("18", "Tb 018", "LSNPRWLZ6FA3HIRAJQHDZ2XIYU"),
    ("18PS", "Tb 018 PS", "TVKHE2O6IBB2JBAHS4EOLVPM74"),
    ("1", "Tb 001", "DDC4MLXQWVF6FLF7M2ENAZOWR4"),
    ("22", "Tb 022", "OJMES7QCI5CJVCB2I4NVS34PJY"),
    ("23", "Tb 023", "URNTUB6RTFAPNPWQBY3MM3TCFI"),
    ("25", "Tb 025", "3CM4IU3AKZDZJFCB4I5BF7CUWM"),
    ("26", "Tb 026", "2OOJ5QQXXFGHPOHII6H6MKUMII"),
    ("28", "Tb 028", "73ZVNKAMGRB3FPDD4VWU4EK6RY"),
    ("28-2", "Tb 028-2 = CT 389", "SCQ4JJSUZNF5PN5UY3XYCKUXKE"),
    ("27", "Tb 027", "TEKPYHYHOJD6PCYR2ALJ6PV424"),
    ("30A", "Tb 030 A", "TLR7GLYQANF3NHQDPCCEVDNUBI"),
    ("30B", "Tb 030 B", "WBZLKJJAHZAWNJ4N7KEFMAMGLQ"),
    ("43", "Tb 043", "U3K2U3NCGRGXBF2EASR53LYKBA"),
    ("24", "Tb 024", "SSIS7RUORJEFFHTOHW47U6WRV4"),
    ("31", "Tb 031", "ZV2MBVJVWRFAFJG2OVQNBBKMBI"),
    ("33", "Tb 033", "YFEGAIA5UNFUJIQ3ZYQ37EO2DU"),
    ("34", "Tb 034", "2ZTBXFWTWVEXRBSEEYH5DWXQ5U"),
    ("35", "Tb 035", "RRKRR7W46BCJZCPEUD5JGHSFPA"),
    ("74", "Tb 074", "5LZXDD5PTFFOPP5Y2TDEAEHQBM"),
    ("45", "Tb 045", "ZWGRFLAZJFDZNNN35UWWVOEGU4"),
    ("93", "Tb 093", "XPAYFLR4SZEQFPILYUJ2VFODL4"),
    ("91", "Tb 091", "UP3GUM2PMRGL5JEAMTIQCP6RRA"),
    ("41", "Tb 041", "MZPUIGAVHNGHPFNFNO5CRIFEK4"),
    ("42", "Tb 042", "5GPTF4PVHJASXFVEWJJNDIA7SQ"),
    ("14", "Tb 014", "KWS6FZ2OTJFSPAGDTFNBJTZOJY"),
    ("68", "Tb 068", "4QJMZPUUWJGODOC345NPAGF3UY"),
    ("92", "Tb 092", "OV732TT5YFF3LA6OVVDT6UUGK4"),
    ("63A", "Tb 063 A", "OEIEWZPZ2BCWXCGLRZ2GAYG4YY"),
    ("105", "Tb 105", "V75RR7XESVBSLN47PKGL3BEUXU"),
    ("95", "Tb 095", "5IAS63YBXZH7JGRYKP6IN6YTOY"),
    ("72", "Tb 072", "4TKG2ZWABZE7HBIC73DWKMAGSE"),
    ("71", "Tb 071", "TVFBR4K2ZVFKFJT6N3E5QP54GM"),
    ("106", "Tb 106", "23BCOHFITJDVXJD4YDFX7N3GWE"),
    ("40", "Tb 040", "TI4SI4LX2VGVVN7VPE657LWHOA"),
    ("90", "Tb 090", "OLDKJKF3QFAZFJVAZQAWC2EX5Q"),
    ("108", "Tb 108", "T7VEP7GOHNEOXHWF4HBMJ3SWHE"),
    ("47", "Tb 047", "ABJO66DOWJH4NPQIN5XDC7OK5A"),
    ("104", "Tb 104", "QOIFMPVD5NH6RNUNU5LZDXYK5A"),
    ("103", "Tb 103", "L6MXA7BVA5CD5INER4KK72WZWU"),
    ("51", "Tb 051", "IUC7LBO6NJEKJEQTD2KHCTLDA4"),
    ("119", "Tb 119", "R47P6SBCSNDHFI67A4DXSMWAMY"),
    ("36", "Tb 036", "DQJIM5P6UJDYZKHBGC376GD6PQ"),
    ("37", "Tb 037", "ABAJJMIXXZCBPOCHPWSGPZJP7Y"),
    ("79", "Tb 079", "GNUKGWOQ5RARBDTGPZYA77TE3U"),
    ("117", "Tb 117", "3LXGC77HEJCCJLEP3QG4DAHBIE"),
    ("118", "Tb 118", "H7GC6KNNHJEPRJHJ4MSFF4EMOA"),
    ("21", "Tb 021", "QUDZVGFXRBFYJMJL5FDURFWUYM"),
    ("12", "Tb 012", "NW6UJ3FO2RDM3C7QKWGOMGPUVA"),
    ("122-1", "Tb 122-1", "WZYEGCMRCFH4ZCASRHIU74L7XM"),
    ("122-2", "Tb 122-2", "DRZYUZBUNZFPXGFGZRQROZT2XM"),
    ("98", "Tb 098", "S6ETVPT6GBGJZGNHS4HX3G6U4M"),
    ("76", "Tb 076", "P5QMAOANFBCYLK4TPWG2SPJVMU"),
    ("85", "Tb 085", "OW4JOXQCIBE7BEUKXPUPKT2FAQ"),
    ("82", "Tb 082", "RRW4HCFOXRG7JDLNEUFEKCDQTI"),
    ("77", "Tb 077", "UE4L6DQB65BK3O66UP2ARMVYVM"),
    ("86", "Tb 086", "FT43SAQ7YREIFJWSRNCGCKMJE4"),
    ("124", "Tb 124", "MNSSM7LZYRFZTDQXOGA5FICY4Y"),
    ("83", "Tb 083", "GT3FC5L4OBDABE7HTO2BUJAV4A"),
    ("84", "Tb 084", "OSHBAUMEIVBGXHYQ2GZQNS3J74"),
    ("81A", "Tb 081 (A)", "SONIFMW3G5G3HBLTVIZGH364S4"),
    ("87", "Tb 087", "M54YPZO6WZCHZA2SHTQQIA3L3Q"),
    ("88", "Tb 088", "JEPX3TH5IVA2PM5DHYXGXE4V6A"),
    ("132", "Tb 132", "V6P3P44F7NFSVMS737V63OB2VY"),
    ("148", "Tb 148", "DRKTOFUL2JGV3F5HQP6EDQM6UM"),
    ("52", "Tb 052", "7XFXDWDXH5GDNNG7VJCYPMMZGI"),
    ("53", "Tb 053", "BEED7FJS2ZDD7D2O6KZXW3EQ7U"),
    ("61", "Tb 061", "PLFPG64MERH6TPBOQ53AVDTHHI"),
    ("56", "Tb 056", "ZPMVBNZR4VBQBHBMEFCNJYB4SM"),
    ("57", "Tb 057", "MPMFO6QMH5HBTOFUOQHEM7ZWGU"),
    ("54", "Tb 054", "7KO5SB3AYZAENKJRRJHMKT5DC4"),
    ("38B", "Tb 038 B", "YOFPFCHNKRH2FGQD24ANWNKPOY"),
    ("55", "Tb 055", "R27OZ7DSLZEB7MY72V642KKW5A"),
    ("29", "Tb 029", "SIR5SGY4IJC73BTYXKAOFVRTI4"),
    ("46", "Tb 046", "DF3OONREXVH35IZZRX55PYXRN4"),
    ("109", "Tb 109", "J62VBIGVJZGRXHHGOIUWZA3AK4"),
    ("9", "Tb 009", "KH5UON5JPNBFBLDB4JATIYZHSA"),
    ("132-2", "Tb 132-2", "TRQ2FDOOSNAB3E7QZQPYFDCHPA"),
    ("94", "Tb 094", "XBS7TQCJFZHHVKGDKYTBX6COWA"),
    ("63B", "Tb 063 B", "4RORK3YIO5AM7GJXASD66OEDQY"),
    ("8", "Tb 008", "TAAEKFD2UBGSXK7EA46MVUSW5U"),
    ("64L", "Tb 064 Lf", "E4M7JKU4OFED3H6VYMDZ2BYLF4"),
    ("2", "Tb 002", "RBAKILT47BFMDC2NG3GXRW73KQ"),
    ("3", "Tb 003", "56BJTNTNTNGHXI75PM7QOTA76U"),
    ("152", "Tb 152", "SR254KKWCJETPDQFEGHQWFH3M4"),
    ("75", "Tb 075", "HY2JGXM6YJAAVN6AOEH6WBNXBQ"),
    ("78", "Tb 078", "FNLR4FF2C5BILO2RYM2QDHUWYM"),
    ("65", "Tb 065", "2L63DPS52RHJXBHNOPVSPR3JCY"),
    ("67", "Tb 067", "V6W2DXOQLBC6FCU6JXRFOFB5KA"),
    ("179", "Tb 179", "ILT3F4K5XNH3NNE25JS4FNELJA"),
    ("123", "Tb 123", "CARCFGVMAJDDTBGLI3HMIIF5JU"),
    ("141", "Tb 141/2", "VVCNA4HTPVAMVNFMN7ZMW6YIOQ"),
    ("190", "(Tb 190)", "NGTS46MXHRFIDFF2LCWTZGCL6E"),
    ("133", "Tb 133", "BNSVBQ734FAQRNNHEMQNPYILHE"),
    ("136A", "Tb 136 A", "YTSXIARWD5GVLEYJLKVB4T6OSQ"),
    ("134", "Tb 134", "TF5Z3233M5BB5ONVM3TOLFYZUA"),
    ("130", "Tb 130", "QHJY7DEBQ5B3NP75SLSRBJ3N2A"),
    ("131", "Tb 131", "355SDK6JENBCJI5PFRAEXIXL7Q"),
    ("89", "Tb 089", "SHKHBCVWZFEY5OKOWCXEH5N4EE"),
    ("154", "Tb 154", "NKA525SNHJERLDARM7M3HIY4YA"),
    ("115", "Tb 115", "POXPDOUH6NDB7KIV2IONZGUE7M"),
    ("116", "Tb 116", "KITFEAWDU5AKXPGZLCEQIHB6ZU"),
    ("112", "Tb 112", "63CTJOSBLFGS7FKJODQOR7A2DA"),
    ("113", "Tb 113", "HX75DGQCGRDNNAHBEO3O7DQ4FM"),
    ("138", "Tb 138", "6YDRVLFSGVHODF5UBTBBIMHJRU"),
    ("187", "Tb 187", "56UMRAATEJFULKLZ3YLFQQST74"),
    ("189", "Tb 189", "62TYYXJ3XZDJFIOJZJMWNPTBIU"),
    ("44", "Tb 044", "SQRXBMS2VJCQ7FPT4YTU3ZQOJM"),
    ("50", "Tb 050", "MTKWLR7MAZDQJF5T3M2YG45V3M"),
    ("188", "Tb 188", "MCGN43SLPZENNINRWAC6F4NLRI"),
    ("4", "Tb 004", "TRXKYS74DJG4HJYU7CARZZHX54"),
    ("96", "Tb 096/97", "LJIQSTCU7RF5BBLZL5ZJIARKRI"),
    ("153A", "Tb 153 A", "FVPTCO7KDJFNFDV2NWLQ5WHNSY"),
    ("153B", "Tb 153 B", "HQIAM6PDI5AGXJ63DSXVQH3HRU"),
    ("64K", "Tb 064 Kf", "VITT2PFH5BDIFK7B2ACD4IL36Q"),
    ("11", "Tb 011", "L7AH4MGX6VHQPIVPHHSAY3M6NA"),
    ("6", "Tb 006", "2QKUJZQYDJDA7OAU6RDWNMBWQY"),
    ("5", "Tb 005", "W2XP3LBO25FERELBNCM7P6WCZM"),
    ("99B", "Tb 099 B", "5FK4PWIID5BXLCPHBJGFFCKRLE"),
    ("7", "Tb 007", "QE3O7RNQBNEHVEZHDV727MMYQA"),
    ("176", "Tb 176", "C7RSKT76WNCQJKBHNFJIFHGKUQ"),
    ("125", "Tb 125", "FGGZPRDYGBHV3AFOH5EXBPKDQY"),
    ("126", "Tb 126", "22KFZT5KHNAAPNYPHCFYK2DZXU"),
    ("145", "Tb 145", "3G54CQSW6RB6FNWBPTOHAUKHTE"),
    ("144", "Tb 144", "UHIG6K4CANGTLKUB32BFPPLHKA"),
    ("137A", "Tb 137 A", "A53RUQ76BRCDXHH6VCRW4UQYWI"),
    ("151", "Tb 151", "O5ZWL4BU6VAJXLNKTOH3XSVDLA"),
    ("101", "Tb 101", "OLCI3ICQTFDETAQ26FLLD6JQFU"),
    ("156", "Tb 156", "2IQLG7L5S5ADBJ3UTWYBDGPMQY"),
    ("155", "Tb 155", "N3M2DQQGC5AWFBGYDOIL6M6G4A"),
    ("100", "Tb 100", "6IU6S6WE2VDJXAN5GH76EWOIEA"),
    ("102", "Tb 102", "BMH7LRITC5CN7B2MKZ75AYCTEA"),
    ("136A2", "Tb 136 A2", "HFGIR2U5EJBFROAETW4AQ3PNIE"),
    ("136B", "Tb 136 B", "YZ437D6NRBC77AQJKMJA4ABNOM"),
    ("149", "Tb 149", "HD2WQFQ6VNBYTJPMJIBVXJHRZM"),
    ("150", "Tb 150", "HYWHYT7WVZC3FIQ2OSVW7YGIWA"),
]
NU_DIR = "BD--pNu-BM-EA-10477"
# the parts (KEYs) of the papyrus: (first chapter token, last chapter token), contiguous, in order
NU_PARTS = {"NU1": ("17", "18PS"), "NU2": ("1", "42"), "NU3": ("14", "37"), "NU4": ("79", "124"), "NU5": ("83", "64L"),
            "NU6": ("2", "190"), "NU7": ("133", "189"), "NU8": ("44", "176"), "NU9": ("126", "102"), "NU10": ("136A2", "150")}


def nu_chapters(key):
    toks = [c[0] for c in NU_ORDER]
    a, b = NU_PARTS[key]
    return NU_ORDER[toks.index(a):toks.index(b) + 1]


def _nu_title(key):
    ch = nu_chapters(key)
    return f"ספר המתים של נוּ, פרקים {ch[0][0]}–{ch[-1][0]}"

# The Pyramid Texts of Unas (Round 8 run 1): the composite of P10 (make_composite.py): one row per line of Allen 2013
# (A New Concordance of the Pyramid Texts I) of each Unas wall occurrence, in wall order, cut from an AED record –
# Unas's own (W) or, where AED lacks it, a later copy (T Teti, P Pepi I, M Merenre, N Pepi II); A = not in AED: the
# line is read from Allen 2013's transcription (©; consulted locally: `allen`). Labels <spell>[#<occurrence>].<line>.
UN_TSV = os.path.join(HERE, P10, "composite-UN.tsv")
UN_PARTS = {"UN1": "חדר הקבורה, הקיר הצפוני (א): טקס הקרבנות", "UN2": "חדר הקבורה, הקיר הצפוני (ב): טקס הקרבנות",
            "UN3": "חדר הקבורה: גמלון המזרח והקיר הדרומי", "UN4": "חדר הקבורה: הליטניה (219) והקיר המזרחי",
            "UN5": "חדר הקבורה, גמלון המערב (לחשי הנחשים); המעבר", "UN6": "הפרוזדור: גמלון המערב והקיר המערבי",
            "UN7": "הפרוזדור: הקיר הדרומי וגמלון המזרח", "UN8": "הפרוזדור: הקיר המזרחי",
            "UN9": "הפרוזדור: הקיר הצפוני; המסדרון"}
# the Hebrew tag that opens a line taken from another witness than Unas's own wall (guidelines §6.8: `{<siglum>}`)
UN_SIG_HEB = {"T": "{טטי}", "P": "{פפי א}", "M": "{מרנרא}", "N": "{פפי ב}", "Nt": "{נית}", "Jp": "{איפות}",
              "Wd": "{ודג׳בתן}", "An": "{ענחספפי}", "A": "{אלן}"}
ALLEN_DIR = os.path.join(ROOT, "sources", "Allen-2013--New-Concordance-of-the-Pyramid-Texts")


def _aed_flat(path):
    """AED words in document order (gaps included), each with its <lb> and its sentence id."""
    t = open(path, encoding="utf-8").read()
    body = t[t.index("<body>"):]
    gl = aed2md._glosses(path)
    out, lb, cur = [], "?", None
    for m in aed2md.TOK.finditer(body):
        l, sid, wid, lem, inner = m.groups()
        if l is not None:
            lb = l.strip("[]").split("=")[0].strip()
            continue
        if sid:
            cur = sid
            continue
        if wid is None:
            out.append({"id": "", "surf": "[…]", "lemma": "", "feats": "gap", "gloss": "", "lb": lb, "sent": cur})
            continue
        surf, feats = aed2md._surface(inner)
        out.append({"id": wid, "surf": surf, "lemma": lem.replace("tla:", ""), "feats": feats, "gloss": gl.get(wid, ""),
                    "lb": lb, "sent": cur})
    return out


_ALLEN = None


def allen_lines():
    """{(spell, n): [variant lines]} from Allen 2013 vol. I (git-ignored; made by `allen-convert`), or {}."""
    global _ALLEN
    if _ALLEN is None:
        import json
        p = os.path.join(ALLEN_DIR, "allen-transcription.json")
        _ALLEN = {}
        if os.path.exists(p):
            for k, v in json.load(open(p, encoding="utf-8"))["spells"].items():
                seen = {}
                for n, pyr, vs in v["lines"]:
                    lab = str(n)
                    while (k, lab) in _ALLEN:
                        lab += "b"
                    _ALLEN[(k, lab)] = (pyr, vs)
    return _ALLEN

# KEY: (project, Hebrew title, kind, file, selection)
UNITS = {
    "AM": (P1, "מוּסַר אֲמֶנֶמוֹפֶּה", "aed", "Amenemope--pBM-EA-10474/5JO44VJZERAB3HQUHMFSMNXH6I.xml", None),
    "MK": (P2, "מֶרִיכָּרֶע: האל ובני האדם (E 130–138)", "aed-E", "Merikare--pPetersburg-1116A/YZSISQLOINELTMJDPXQ45O5IUU.xml", (130, 138)),
    "PT571": (P2, "טקסט הפירמידות 571 (פֶּפִּי הראשון)", "aed", "PT-571--West-wall/RKYIL56JTJFP3JAJI2FTEWARKA.xml", None),
    "PT486": (P2, "טקסט הפירמידות 486 (פֶּפִּי הראשון)", "aed", "PT-486--West-wall/ZAV2GQBVWBDSBOQIX4JNXP3DYI.xml", None),
    "PT527": (P2, "טקסט הפירמידות 527 (מֶרֶנְרַא)", "aed", "PT-527--West-wall/UY2LJNHE4JEFLMATP2CN3YLXH4.xml", None),
    "PT600": (P2, "טקסט הפירמידות 600 (פֶּפִּי השני)", "aed", "PT-600--East-wall/NHY7Q7ERPNEWTK5BWG7KELURNU.xml", None),
    "MT": (P2, "התאולוגיה של מֹף (אבן שַׁבַּכָּה)", "tsv", None, None),
    "HC": (P3, "ספר הפרה השמימית (קבר סֵתִי הראשון)", "aed", "Heavenly-Cow--KV17-Seti-I/WHEOIX5P5ZAVVFU4BGO6OWASV4.xml", None),
    "TB": (P4, "מעשה בשני האחים (פפירוס ד׳אורביני)", "aed", "Two-Brothers--pDOrbiney-BM-EA-10183/C6HNRC4K7FAYBHNDS3LV24EANI.xml", None),
    "WE": (P5, "סיפורי פפירוס וֶסְטְקָר", "aed", "Westcar--pBerlin-P-3033/J4EXGHLCL5DR7JHSPDWTVEKMDY.xml", None),
    "SI": (P7, "סיפור סִינוּהֶה", "aed-SI", ("Sinuhe--pBerlin-P-10499-R/QZCOZWR7YVAGNLPTMZIMHL6TYQ.xml",
                                           "Sinuhe--pBerlin-P-3022-B/JIPPXMXOTNCQDIKJIQVYWMKOWU.xml"), (1, 23)),
    "SS": (P8, "סיפור המלח הנטרף (פפירוס פטרבורג 1115)", "aed", "Shipwrecked-Sailor--pPetersburg-1115/QUFWZTEPLRE4NHKCPAJXGSAOSQ.xml", None),
    "NU1": (P6, _nu_title("NU1"), "aed-NU", None, None),
    "NU2": (P6, _nu_title("NU2"), "aed-NU", None, None),
    "NU3": (P6, _nu_title("NU3"), "aed-NU", None, None),
    "NU4": (P6, _nu_title("NU4"), "aed-NU", None, None),
    "NU5": (P6, _nu_title("NU5"), "aed-NU", None, None),
    "NU6": (P6, _nu_title("NU6"), "aed-NU", None, None),
    "NU7": (P6, _nu_title("NU7"), "aed-NU", None, None),
    "NU8": (P6, _nu_title("NU8"), "aed-NU", None, None),
    "BD": (P6, "ספר המתים, פרק 125 (פפירוס נוּ)", "aed", "BD-125--pNu-BM-EA-10477/FGGZPRDYGBHV3AFOH5EXBPKDQY.xml", None),
    "NU9": (P6, _nu_title("NU9"), "aed-NU", None, None),
    "NU10": (P6, _nu_title("NU10"), "aed-NU", None, None),
    "CH": (P6, "ספר המתים, פרק 175 (פפירוס חַע, טורינו 8438): נספח", "aed", "BD-175--pCha-Turin-8438/PHHTCP56KNFFXCKMBRE6SCOCGU.xml", None),
    "MR": (P9, "המוסר למֶרִיכָּרֶע (פפירוס פטרבורג 1116A)", "aed-E", "Merikare--pPetersburg-1116A/YZSISQLOINELTMJDPXQ45O5IUU.xml", (1, 149)),
}
UNITS.update({
    "KG": (P11, "סוף המוסר לקָגֶמְנִי (פפירוס פְּרִיס, טורים 1–2)", "aed", "Kagemni--pPrisse/KI7QRD7K55C6PJRUN5AFW6OFLI.xml", None),
    "PH": (P11, "מוסר פְּתָח־חֹתֶפּ (פפירוס פריס, טורים 4–19)", "aed", "Ptahhotep--pPrisse/DKAFDVSXYFADJDS3Z3AOISAP4U.xml", None),
    "AH": (P12, "מוסר אֲמֶנֶמְחַת (פפירוס סָאלִייֶה 2, טורים 1–3)", "aed", "Amenemhat--pSallier-II/2SOSQYN3XZGMJPPSFL2PE53ONY.xml", None),
    "KH": (P12, "מוסר חֶתִי: סאטירת המקצועות (פפירוס סאלייה 2, טורים 3–11)", "aed", "Khety--pSallier-II/L4M2NZM2YZAZRBIKQQBAVX743U.xml", None),
    "NH": (P12, "ההמנון לחַעְפִּי, הנילוס (פפירוס סאלייה 2, טורים 11–14)", "aed", "Nile-Hymn--pSallier-II/PMARXRST45A6PL4SDWQ7URKABI.xml", None),
    "AD": (P13, "מוסר אָנִי: הפתיחה (פפירוס דיר אל־מדינה 1)", "aed-AD", "Any--pDeM-1/B6NZVDDMZBGXHISVKURTB7QNK4.xml", ("x+1.1", "x+7.6")),
    "AN": (P13, "מוסר אָנִי (פפירוס בּוּלָאק 4)", "aed", "Any--pBoulaq-4/PPIUFRFOXZBOXHEUKTWUNM4UYA.xml", None),
    "NF": (P14, "נבואת נֶפֶרְתִּי (פפירוס פטרבורג 1116B)", "aed", "Neferti--pPetersburg-1116B/SSUM6V6CCVGJLB2DIIB5DQ4I6U.xml", None),
    "KP": (P15, "תלונות חַע־חֶפֶּר־רַע־סֶנֶבּ (לוח הכתיבה BM EA 5645)", "aed", "Khakheperreseneb--tBM-EA-5645/ES5N6FKJQFCO5GTR4DVDAAUS6U.xml", None),
})
for _k, _t in UN_PARTS.items():
    UNITS[_k] = (P10, _t, "aed-UN", None, None)
# Round 10 run 3: the discourses and the letters (renderings §15.1)
PE_FILES = {"R": "Eloquent-Peasant--pRamesseum-A-R/2NTZNJ65V5FZBCZ3BM55HZEQDQ.xml",
            "B1": "Eloquent-Peasant--pBerlin-P-3023-B1/PVLMEE7Y45FPXBSMF47T6PNPEE.xml",
            "B2": "Eloquent-Peasant--pBerlin-P-3025-B2/TTH5MM5DPRBI5MM2U5M5YT3RME.xml"}
LR_DIR = "LRL--Late-Ramesside-Letters"
# the letters in Černý's order (LRL page; Wente 1967 page), then the letters published later (the Bankes papyri:
# Demarée 2006; pBM 10411, 10419, 10440, 10190; pLouvre 3169; pTurin 1896): (no., TLA id, papyrus, Černý page, Wente page)
LR_ORDER = [
    (1, "XQIBKZICNBHLNKFCY3OQOZ7IXY", "pLeiden I 369", "1", "19"),
    (2, "BO3UM7W6A5EF5NLC2GVPSZSODY", "pBN 199.5-9+196.V+198.IV", "5", "21"),
    (3, "VR47O7E6QBFKXHIGUDTB24XO7A", "pTurin 1972", "7", "24"),
    (4, "KLYLW4LBA5GANHF4YGZN23ZEW4", "pLeiden I 370", "9", "27"),
    (5, "HT5NT5XWFRC75P3Z2IJZREZ6PQ", "pGriffith (pAshmolean 1945.93)", "12", "32"),
    (6, "L4H7G4Z5TFA6TIULI5REUZC36A", "pBN 197.IV", "13", "32"),
    (7, "H257VVDYLFCS5JG5L62R3YOKM4", "pGeneva D 407", "13", "33"),
    (8, "CTLKU4K3SBGMRPEE5ZSDGNUM5Y", "pGeneva D 407 (receipt)", "13", "33"),
    (9, "2T4IOR3NSJF77JOUK37I4EZC6E", "pBM 10326", "17", "37"),
    (10, "ZPYHBZYCQJBTBJDPAR7LKICGV4", "pBN 196.II", "21", "42"),
    (11, "SKUAN2UWBNAPFPNOQJZNJFBOIM", "pBN 197.II", "22", "43"),
    (12, "2GLER46REVGX3AMOGOT64MDKHQ", "pBerlin 10494", "23", "44"),
    (13, "BLMW24HE3ZER5FWQVE3ZQOSAKQ", "pTurin s.n./1", "24", "45"),
    (14, "TA2CTRHBXBHB3MX3OTRD576J3Y", "pBM 10417", "27", "46"),
    (15, "PELPOARYUVBJRJ43M5W6LMRPEA", "pPhillipps", "28", "46"),
    (16, "6JVF4X6D6NBYJHLVXKYA2GLH7M", "pTurin 1971", "31", "49"),
    (17, "3VB5M3QJMNDAPKUUM3M236Z53I", "pGeneva D 192", "33", "51"),
    (18, "6VZND2OIUZAIPE7TKXSU62EW44", "pBN 197.III", "34", "52"),
    (19, "IKFFT3UH7BHPBLA4M4ZDN5SJ4I", "pBN 197.V", "35", "52"),
    (20, "4TZGLHDHDBF35AQG4V7B3B2JX4", "pBN 196.I", "35", "52"),
    (21, "P66LILDF5VH47KXWC4C3DYJ3CY", "pBerlin 10487", "36", "53"),
    (22, "6RHSW5QAONHUJCVLC7WGNVU4DQ", "pTurin 1975", "37", "54"),
    (23, "ZLGJNRVFVBCVDJKUELMMIIE7NM", "pBM 10300", "37", "55"),
    (24, "XA7LQXV4RNCHHIUMNYJTVHBTGI", "pTurin 1974+1945", "39", "56"),
    (25, "U2YBJVTO2JHPVL22ITWCTKYCTA", "pBN 196.IV", "40", "56"),
    (26, "7JLG7KMGTFD6PJACQLU5J23HLE", "pGeneva D 187", "41", "57"),
    (27, "GVI4GIKRDBD5FHUTRPSBSKK7NU", "pTurin 1979", "42", "58"),
    (28, "QCTCDOMISVH2VDMDGMVENMCPA4", "pBM 10433", "43", "59"),
    (29, "QBCSH4W6YBCIVGNRZOGAZHDPQU", "pBM 10375", "44", "59"),
    (30, "IKSWRDYLOBEDPFXIZUNNAGTIPE", "pBM 10284", "48", "65"),
    (31, "IGJLORBF4RDTZKMHGZXWZYNC2Y", "pBM 10100", "50", "65"),
    (32, "TDEQNJW245DFLENYG43WTTZY44", "pBN 196.III", "51", "67"),
    (33, "COLXNF4NWVHUHFQ6FLRLDQ5WAI", "pBN 199.I", "53", "68"),
    (34, "JQD5XCLYJNGZLIW6BPXF7CKQCI", "pBerlin 10488", "53", "69"),
    (35, "KXC2KXQ2NZC5TEPWU6Q6QODUYQ", "pBerlin 10489", "54", "69"),
    (36, "B6ZCNVVD5ZCDPOVS4AHHDJWAYU", "pBM 10412", "55", "70"),
    (37, "3FSGXM3IOZENPCOPVZFDB7ORZM", "pGeneva D 191", "57", "71"),
    (38, "QYVVNBW7IZDXJPXHASETYBAQFY", "pTurin s.n./2", "60", "74"),
    (39, "FSACTRURMVDH7KM25MTTSDLHGM", "pTurin 2021 vs.", "61", "75"),
    (40, "XG7OFUBDV5H5NIMHLNCOFX3WSM", "pTurin 2069", "61", "75"),
    (41, "7E2MEWCE2VDIBGOWP5T7RTWWPU", "pCairo 58061", "62", "75"),
    (42, "EPLWMEFTJJAPXMQPDDHES667OI", "pBN 197.VI", "64", "76"),
    (43, "S6HCT6AVMRE5ZDXYA7QAC2HCCU", "pBournemouth 17/1931 vs.", "65", "77"),
    (44, "GSZWU6DPNJEVLGHYP2VSJWVGVE", "pBournemouth 17/1931", "65", "77"),
    (45, "V4M2I6L475EDBF4HINRWTGFGWE", "pBN 198.I", "65", "78"),
    (46, "6O6VXXIJQFH7VMEZR7Y4ABGVJY", "pBN 198.II", "67", "81"),
    (47, "ESP34Y3VTNBLROIJ56JQDI7EEU", "pBN 198.III", "68", "79"),
    (48, "VFRZRO7Z6JFDXPQ5MIXZY2EECA", "pBN 199.III", "70", "82"),
    (49, "Z2ELMX2YEJCUBMNYPKERZCNZCM", "pBN 199.IV", "71", "83"),
    (50, "7RJDO7MA6ZBI5MPBT2CTXL4BSQ", "pTurin 2026", "71", "83"),
    (51, "5YRQVAKUCVCBJDC3UK43DHNZBI", "pBM EA 75017 (Bankes II)", "", ""),
    (52, "AF6KNMHK4RF5HBT6VFKBLDXVOU", "pBM EA 75025 (Bankes)", "", ""),
    (53, "3BK3LBCT2JBQHLR7VX2D4TXHVA", "pBM EA 75020 (Bankes)", "", ""),
    (54, "A6SC75XYXNDTNA4RFMYDLJN5KA", "pBM EA 75021 (Bankes)", "", ""),
    (55, "FIX5SHZLFZFBLPTDM5PLPBQWJM", "pBM EA 75019+10302 (Bankes)", "", ""),
    (56, "T2FLXFJCLNGPNE66MEVDBJERGE", "pBM 10411", "", ""),
    (57, "R2HMDJLSUFHQJFTOBYSXP3UZPA", "pBM 10419", "", ""),
    (58, "ICIOXTCPNNCHZESUQWULNN2VQU", "pBM 10440", "", ""),
    (59, "JI4AG5GZIFCJHO5WEBOUIA7QAI", "pBM 10190", "", ""),
    (60, "2UL2JJDAKRFXPHWPO2MLLXZUKM", "pLouvre 3169", "", ""),
    (61, "67NHTAMXEJFOVNVQPPO2FLRJ3Q", "pTurin 1896", "", ""),
]
LR_PARTS = {"LR1": (1, 15), "LR2": (16, 37), "LR3": (38, 61)}
UNITS.update({
    "PE": (P16, "הכפרי צח־הלשון (פפירוס רמסאום A; פפירוסי ברלין 3023, 3025)", "aed-PE", None, None),
    "BA": (P17, "שיחת האיש עם הבָּא שלו (פפירוס ברלין 3024)", "aed-BA", "Man-and-his-Ba--pBerlin-P-3024/XZIG534KFVGODK6N7G5RP7SSDE.xml", None),
    "IP": (P18, "דברי אִיפּוּאֶר (פפירוס ליידן I 344, צד קדמי)", "aed-IP", "Ipuwer--pLeiden-I-344-recto/GJA5VMSJDFAOPG6TP6ZYY3KCRI.xml", None),
    "LR1": (P19, "מכתבי סוף ימי רעמסס, 1–15", "aed-LR", None, LR_PARTS["LR1"]),
    "LR2": (P19, "מכתבי סוף ימי רעמסס, 16–37", "aed-LR", None, LR_PARTS["LR2"]),
    "LR3": (P19, "מכתבי סוף ימי רעמסס, 38–61", "aed-LR", None, LR_PARTS["LR3"]),
})
# Round 11 run 3 (renderings §16.1): pBremner-Rhind's five AED texts; the long Book of Overthrowing Apophis is cut at the
# lines where its component books begin (BR4: the ritual 22,1–26,20; BR5: the two tellings of the creation 26,21–29,15;
# BR6: the secret book, the curses 29,16–32,12)
BR_APOPHIS = "Bremner-Rhind--4-Overthrowing-Apophis/A2PTGDCYB5E4XK6OORW6V4QHOE.xml"
# the TLA's slips in the labels of the papyrus's columns
BR_FIX = {"42,20": "24,20", "26.11": "26,11", "32.40": "32,40", "19,32\u232a": "19,32a", "\u232919,32": "19,32b", "23,25": "32,25",
          "23,26": "32,26", "23,27": "32,27", "23,28": "32,28", "23,29": "32,29", "23,30": "32,30"}
PI_DIR = "Piye--Victory-Stela-Cairo-JE-48862"
# the stela's picture field (the lunette): the captions, then the 159 lines of the text; (label prefix, TLA id)
PI_ORDER = [("A1", "OW7BEI2AIZHGXL4AH73GWGG7AA"), ("A2", "MXQLWXGM2NGCVMIKO2WFLYCW2E"), ("A3", "UTCJN3XUENDODFJI2OQSYMVDCY"),
            ("A4", "PLQL2H4NPFDU5C672J2RNMAS3A"), ("A5", "BFEMS722EBGIHHEGJJCHHZK7QM"), ("A6", "VWZYMLNQWBEIVP6FMPH4ROHJDM"),
            ("A7", "RQYA43F33VFKRKNGW2VEGTABQE"), ("A8", "JLAA4SIMWRAJBOZMBJQPYE27XM"), ("A9", "L2FN4QY42BEEHGTZXK2WK23JMM"),
            ("A10", "XXFG4OIKHZDO5JRIGKCG6IDFIU"), ("A11", "6UWN42R6QZFVZNHYSHG7RMP6IU"), ("A12", "62FYIOGAKFCKRIICBY2ED2RMQQ"),
            ("A13", "XKVR5PXBTFDXLEW3NZI4ORR4CY"), ("", "66ATQAWY55BNBFZYHSRGQK5RG4")]
# the letters: (number, folder, TLA id, papyrus)
HK_ORDER = [(1, "Heqanakht--letters", "7TJ2A6REXFGQRCQ4BIGHZS7SBQ", "pMMA Hekanakhte I"),
            (2, "Heqanakht--letters", "BXBN32WCKVGFVNI4AHW335JG3Y", "pMMA Hekanakhte II"),
            (3, "Heqanakht--letters", "RD55QJYC25AQNJXGO2R57C64VA", "pMMA Hekanakhte III"),
            (4, "Heqanakht--letters", "3FDL33YHQRFGBFDPHX4PWAUE2M", "pMMA Hekanakhte IV"),
            (5, "Heqanakht--letters", "NUO3VZSWOJC47JNC4ASNNGR3FY", "pCairo CG 58045 (31061)")]
LD_ORDER = [(1, "Letters-to-the-Dead", "35YX25CHO5FOFH5WUOQEG6DCHA", "pLeiden I 371"),
            (2, "Letters-to-the-Dead", "BCENVWDQJRGYTGLDTYHTUA6R4I", "oLouvre 698")]
UNITS.update({
    "BR1": (P20, "שירי איסיס ונפתיס (עמודים 1–17)", "aed-BR", "Bremner-Rhind--1-Songs-of-Isis-and-Nephthys/45APBFH7ENHZVHELL64L5XSRBY.xml", None),
    "BR2": (P20, "הקולופון של הכוהן נסמין", "aed-BR", "Bremner-Rhind--2-Colophon/N37VGOQ35ZENJBCOH5XXVLY5TQ.xml", None),
    "BR3": (P20, "טקס הוצאת סוכר (עמודים 18–21)", "aed-BR", "Bremner-Rhind--3-Bringing-out-Sokar/5IIW4OYCGJHHLBVVN4RV436BDM.xml", None),
    "BR4": (P20, "ספר הכרעת אפופיס: הטקס (22,1–26,20)", "aed-BR", BR_APOPHIS, ("22,1", "26,20")),
    "BR5": (P20, "ספר ידיעת הוויות רא: שני סיפורי הבריאה (26,21–29,15)", "aed-BR", BR_APOPHIS, ("26,21", "29,15")),
    "BR6": (P20, "ספר הכרעת אפופיס: הספר הנסתר (29,16–32,12)", "aed-BR", BR_APOPHIS, ("29,16", "32,12")),
    "BR7": (P20, "שמות אפופיס (32,13–33,18)", "aed-BR", "Bremner-Rhind--5-Names-of-Apophis/2Z3OHH5EKZEUTAFMAIWR2PXTGE.xml", None),
    "PI": (P21, "אסטלת הניצחון של פִּיֵי", "aed-PI", None, None),
    "HK": (P22, "מכתבי חֶקָא־נַחְט", "aed-HK", HK_ORDER, None),
    "LD": (P23, "מכתבים אל המתים", "aed-HK", LD_ORDER, None),
})
# Round 12 run 4 (renderings §17.1): several AED records in one KEY: (label prefix, folder, TLA id, source, regex of the TLA labels
# taken or None). The rule of the selection: >= 30 readable words (Amarna walls: 100), <= 17 % lost, <= 10 gaps in 100 words.
MX = {
    "LO1": [
            ("", "Love-Songs", "LKHDBPGV3BF2TKDYQKKCLGRB2Y", "pHarris 500 1–4", None),
            ("", "Love-Songs", "BPDD4GCB5FFWBFALLSNU34H5EA", "pHarris 500 4–6", None),
            ("", "Love-Songs", "6XPQVMR7ONHF5LQ7FU5QARPW2U", "pHarris 500 7–8", None)],
    "LO2": [
            ("K", "Love-Songs", "EQIBN475XNAFHFIAIKSY7UOX7E", "oCairo CG 25218 + oDeM 1266, group A", None),
            ("K", "Love-Songs", "EKIFOLBAJBBRDHLFXULHWTRLLI", "oCairo CG 25218 + oDeM 1266, group B", None),
            ("T", "Love-Songs", "3ED4YHZWSNELZNSXUIT5TYOJKM", "pTurin Cat. 1966", r"^[12],")],
    "LO3": [
            ("C", "Love-Songs", "R47DMKUHQRCMBK7Q7UHBQCANTM", "pChester Beatty I vso C", None),
            ("G", "Love-Songs", "QJODJSHPVVDW5PS6NQLLJOT7YI", "pChester Beatty I vso G", None),
            ("N", "Love-Songs", "WLCXZZBZKJHJ3HHONGRCH6R2DA", "pChester Beatty I rto 16–17", None),
            ("OB", "Love-Songs", "7SHAMTWA7RHSTHNZFXN2TKMCUA", "oBorchardt 1", None),
            ("OG", "Love-Songs", "MKEMAJAAVFBCHLAAYB5SDOE6YU", "oGardiner 304", None),
            ("OL", "Love-Songs", "5TLPIRZA6FDKZHEPAL66ECQI4U", "oLeipzig 6", None),
            ("ON", "Love-Songs", "YUGM4PLIDJDM7LET3XUJE3CRVQ", "oNash 12", None)],
    "HR1": [
            ("A", "Harpers-Songs", "CRNQNNDNPNBYNNLJCWIBBH3PNY", "pHarris 500 6–7 (text A)", None),
            ("B", "Harpers-Songs", "765C6N5PVNEORN5DEHL6WG3CVA", "TT 50, song 1 (text B)", None),
            ("G", "Harpers-Songs", "522DM4N7M5ACNJP7XNYS67A5DY", "TT 50, song 2 (text G)", None),
            ("J", "Harpers-Songs", "REZHGPEWMBBZJOYJCMFGVEPFDY", "TT 50, song 3 (text J)", None),
            ("C", "Harpers-Songs", "H6Z5TORPQFFZXOU6CJODODZHYQ", "TT 106 (text C)", None),
            ("D", "Harpers-Songs", "LI2DSUZ53RDGFCSXTR75S3ZVLE", "TT 359 (text D)", None)],
    "HR2": [
            ("S", "Harpers-Songs", "RIIJ4RYBENDH3BP7UBAETPJMSI", "Zawyet el-Maiyitin (Nefersekheru)", None),
            ("F", "Harpers-Songs", "F44BBAWVMRCDFAGTKR5XS2HJ5E", "TT 194 (text F)", None),
            ("H", "Harpers-Songs", "MI4X56V63ZF3BNYR5J4OJIJ4DY", "TT 158, song 2 (text H)", None),
            ("I", "Harpers-Songs", "W6NIQJOSU5AK3EXHOERNIZFWPQ", "TT 331 (text I)", None),
            ("K", "Harpers-Songs", "YAZ4UC2BZ5HCPHLLA4BQ6GXAJY", "TT 263 (text K)", None),
            ("L", "Harpers-Songs", "SWR3J3XHONEOTBLEBKUG2LRVJM", "TT 163 (text L)", None)],
    "CB1": [
            ("", "pChester-Beatty-IV", "AOIMS4GPWNHIJAQBXCQ6YENXFY", "pBM EA 10684 rto", r"^([6-9]|1[01]),")],
    "CB2": [
            ("v", "pChester-Beatty-IV", "7FDMTLPMUNBJBISDY7GBZUD6QM", "pBM EA 10684 vso", None),
            ("v", "pChester-Beatty-IV", "X2NOT5BNYZGHRAPYUO42HD2MRA", "pBM EA 10684 vso", None),
            ("v", "pChester-Beatty-IV", "IBK6BDNXVNGERGJ3UJ7UN6GQ2E", "pBM EA 10684 vso", None),
            ("v", "pChester-Beatty-IV", "V2A66SL4K5DZRBEUWCTP5YXK2I", "pBM EA 10684 vso", None),
            ("v", "pChester-Beatty-IV", "LGLONUYVPNAIHMLI7DEXF5QLW4", "pBM EA 10684 vso", None),
            ("v", "pChester-Beatty-IV", "ZFOM3ZD53ZEP3NB6P7WRRJLRQE", "pBM EA 10684 vso", None),
            ("v", "pChester-Beatty-IV", "LXIJGM24PNAW3L2ATHH2LZ2QLA", "pBM EA 10684 vso", None)],
    "AT1": [
            ("G", "Amarna-hymns", "OMHRPP2KC5B5NNXEUP34OYYX44", "tomb of Ay (TA 25), west wall", None),
            ("S", "Amarna-hymns", "VZCANMEK45DWXK53GMFZI5J4GE", "tomb of Apy (TA 10)", None)],
    "AT2": [
            ("H", "Amarna-hymns", "JC2QAKPNPNDHRHWSTI4SCOSISY", "tomb of Ahmes (TA 3)", None),
            ("P", "Amarna-hymns", "AHWOVKY54FDQ3IG3XIPVIBY7DM", "tomb of Parennefer (TA 7)", None),
            ("M", "Amarna-hymns", "TJKS7OPJ3ZDURNA44Q4E54UUTI", "tomb of Meryra (TA 4), west wall", None),
            ("N", "Amarna-hymns", "OB7SN7EVI5GUHN5J6ISMATD74M", "tomb of Meryra (TA 4), south wall east", None),
            ("O", "Amarna-hymns", "XC6QAUTJCVHPLDGRSYE6AQR4AM", "tomb of Meryra (TA 4), south wall west", None),
            ("A", "Amarna-hymns", "IZS6YZFIIFH3NPD2VGZU4CQBYE", "tomb of Ay (TA 25), east wall, hymn 1", None),
            ("A", "Amarna-hymns", "4LXXQOTAV5DWPJZ5XPS6EV7RH4", "tomb of Ay (TA 25), east wall, hymn 2", None),
            ("A", "Amarna-hymns", "CHXQZFEZPFFRTGT7QALPHXTLFU", "tomb of Ay (TA 25), east wall, prayer", None),
            ("D", "Amarna-hymns", "Q4RZXCLSGNDP3PTKDQSSZBGP4E", "tomb of Ay (TA 25), doorjamb", None),
            ("E", "Amarna-hymns", "N7N6MDXUFBFIHMB4IVREFEFJZE", "tomb of Ay (TA 25), ceiling", None),
            ("R", "Amarna-hymns", "Q53LNJAIPRHGXHUI2S4BPN3WZU", "tomb of Ramose (TA 11)", None),
            ("Y", "Amarna-hymns", "HAIRUHGX4VH6LKWWAVSANWV2A4", "tomb of Apy (TA 10), doorjamb", None)],
}
UNITS.update({
    "LO1": (P24, "שירי האהבה: פפירוס האריס 500", "aed-MX", None, None),
    "LO2": (P24, "שירי האהבה: כד קהיר; פפירוס טורינו 1966", "aed-MX", None, None),
    "LO3": (P24, "שירי האהבה: פפירוס צ׳סטר ביטי 1; ארבעה אוסטרקונים", "aed-MX", None, None),
    "HR1": (P25, "שירי הנוגנים בנבל: שיר אנתף, קברי נפרחתפ, פסר ואנחרחעוי", "aed-MX", None, None),
    "HR2": (P25, "שירי הנוגנים בנבל: שירי הקברים האחרים", "aed-MX", None, None),
    "CB1": (P26, "פפירוס צ׳סטר ביטי 4, צד קדמי: ההמנונים לאָמוֹן־רַא", "aed-MX", None, None),
    "CB2": (P26, "פפירוס צ׳סטר ביטי 4, צד אחורי: שבח הסופרים ומוסר הסופר", "aed-MX", None, None),
    "AT1": (P27, "ההמנון הגדול לאָטוֹן; ההמנון הקצר", "aed-MX", None, None),
    "AT2": (P27, "הימנוני קברי אל־עמארנה ותפילותיהם", "aed-MX", None, None),
})
MX.update({   # Round 13 run 5 (renderings §18.1)
    "HS1": [("", "Horus-and-Seth--pChester-Beatty-I", "W25WDE27ZVAFXBDULVGJH7CHUQ", "pChester Beatty I rto", r"^([1-7],|8,1$)")],
    "HS2": [("", "Horus-and-Seth--pChester-Beatty-I", "W25WDE27ZVAFXBDULVGJH7CHUQ", "pChester Beatty I rto", r"^(8,([2-9]|1\d)$|9,|1\d,)")],
    "DP": [("", "Doomed-Prince--pHarris-500", "MTBRL3MIIJDKXAOF2336WRLMZA", "pHarris 500 vso 4–8", None)],
    "TF": [("", "Truth-and-Falsehood--pChester-Beatty-II", "5UEPUHOXE5CCRF5VQGC4V7SQWQ", "pChester Beatty II", r"^(1,[89]|[2-9],|10,|11,[1-4])")],
    "JP": [("", "Taking-of-Joppa--pHarris-500", "SSS2W6HDXFA23OBG2ER6DYGGCY", "pHarris 500 vso 1–3", None)],
    "WN1": [("", "Wenamun--pMoskau-120", "HSPTIJABEREHFI6HCEUABYSFGE", "pMoskau 120", r"^1,")],
    "WN2": [("", "Wenamun--pMoskau-120", "HSPTIJABEREHFI6HCEUABYSFGE", "pMoskau 120", r"^2,")],
    "KD1": [("O", "Kadesh", "ZGA6QTAVA5FJTPJEJFFDNROTFY", "Luxor L2", r"^([1-9]|10)$"),
            ("", "Kadesh", "KAMEJLADXBCYBBJS7452FPF4BM", "pRaifé – pSallier III", r"^(Rf|S [1-5],)")],
    "KD2": [("", "Kadesh", "KAMEJLADXBCYBBJS7452FPF4BM", "pRaifé – pSallier III", r"^S ([6-9]|1\d),"),
            ("", "Kadesh", "6TVRZUM4J5DGXF22RUHAXEJFYA", "pSallier III, colophon", r"^S")],
    "KB": [("", "Kadesh", "M6LKX7RT3NHBLNMKBKRJOOTZTI", "Abu Simbel (I)", None)],
    "HO1": [("", "Hori--pAnastasi-I", "YSMXWV2H3NBALAHHT6CK3FNKGE", "pAnastasi I", r"^([1-9]|1[0-6])\.")],
    "HO2": [("", "Hori--pAnastasi-I", "YSMXWV2H3NBALAHHT6CK3FNKGE", "pAnastasi I", r"^(1[7-9]|2\d)\.")],
})
UNITS.update({
    "HS1": (P28, "מריבת חוֹרוּס וסֵת, חלק א", "aed-MX", None, None),
    "HS2": (P28, "מריבת חוֹרוּס וסֵת, חלק ב", "aed-MX", None, None),
    "DP": (P29, "הנסיך וגורלותיו", "aed-MX", None, None),
    "TF": (P29, "אמת וכזב", "aed-MX", None, None),
    "JP": (P29, "כיבוש יפו", "aed-MX", None, None),
    "WN1": (P30, "מסע ון־אָמוֹן, חלק א", "aed-MX", None, None),
    "WN2": (P30, "מסע ון־אָמוֹן, חלק ב", "aed-MX", None, None),
    "KD1": (P31, "שירת קרב קָדֵשׁ, חלק א", "aed-MX", None, None),
    "KD2": (P31, "שירת קרב קָדֵשׁ, חלק ב", "aed-MX", None, None),
    "KB": (P31, "הדיווח על קרב קָדֵשׁ", "aed-MX", None, None),
    "HO1": (P32, "מכתבו של חורי, חלק א", "aed-MX", None, None),
    "HO2": (P32, "מכתבו של חורי, חלק ב", "aed-MX", None, None),
})
for _k, _t in {
        "EB1": "מתכונים 1–103: לחשי הפתיחה, הבטן", "EB2": "מתכונים 104–187: משחות, האחוריים, הבטן והחזה",
        "EB3": "מתכונים 188–241: פי־הלב, הלבב והעָאַע", "EB4": "מתכונים 242–335: תרופות האלים, הראש, השתן, הלב, השיעול",
        "EB5": "מתכונים 336–436: העיניים, הנשיכות", "EB6": "מתכונים 437–555: השיער, הכבד, הכוויות, הפצעים",
        "EB7": "מתכונים 556–626: הנפיחויות, הברך, הרגל והאצבעות", "EB8": "מתכונים 627–704: הגידים, הלשון",
        "EB9": "מתכונים 705–782: העור, השיניים, האוזן והאף", "EB10": "מתכונים 783–853: הנשים, הבית",
        "EB11": "מתכונים 854–856: סוד הרופא: הלבב והגידים", "EB12": "מתכונים 857–877: הגידולים; לוח השנה"}.items():
    UNITS[_k] = (P33, _t, "aed-EB", None, None)
PROJECT_TITLES = {P1: "מוסר אמנמופה", P2: "בריאת העולם במצרים: מריכרע, התאולוגיה של מֹף, טקסטי הפירמידות",
                  P3: "ספר הפרה השמימית", P4: "מעשה בשני האחים", P5: "סיפורי פפירוס וסטקר",
                  P6: "ספר המתים של נוּ", P9: "המוסר למריכרע", P7: "סיפור סינוהה", P8: "סיפור המלח הנטרף",
                  P10: "טקסטי הפירמידה של אוּנָאס", P11: "פפירוס פריס: סוף המוסר לקגמני, מוסר פתח־חתפ",
                  P12: "פפירוס סאלייה 2: מוסר אמנמחת, מוסר חתי, ההמנון לנילוס", P13: "מוסר אני",
                  P14: "נבואת נפרתי", P15: "תלונות חע־חפר־רע־סנב",
                  P16: "הכפרי צח־הלשון", P17: "שיחת האיש עם הבא שלו", P18: "דברי איפואר",
                  P19: "מכתבי סוף ימי רעמסס", P20: "פפירוס ברמנר־רינד", P21: "אסטלת הניצחון של פיי",
                  P22: "מכתבי חקא־נחט", P23: "מכתבים אל המתים",
                  P24: "שירי האהבה של מצרים", P25: "שירי הנוגנים בנבל", P26: "פפירוס צ׳סטר ביטי 4",
                  P27: "הימנוני האטון",
                  P28: "מריבת חורוס וסת", P29: "סיפורים מן הממלכה החדשה", P30: "מסע ון־אמון",
                  P31: "קרב קדש", P32: "מכתבו של חורי", P33: "פפירוס אֶבֶּרְס"}
# the variant witnesses a translator consults (printed by `data KEY --wit`)
WITNESSES = {
    "AM": ["Amenemope--tLouvre-E-17173/J54RCGRIM5CYLB5T27RUS5G7D4.xml", "Amenemope--oKairo-SR-1840/WWBWAINUHFAXBCPM4JT7CR4EZA.xml",
           "Amenemope--tMoskau-I.1.d.324/IC4YJ45UHFF53NCIOCBKQZ4UXE.xml", "Amenemope--pStockholm-MM-18416/HRK4O53VK5GX7AKGVDXUWXIQEU.xml",
           "Amenemope--tTurin-CGT-58005/BG2HK57AOVAXPLDFLPF2LEN3ZE.xml"],
    "MK": ["Merikare--pMoskau-4658/Z3IP3NIFJVGTNIV47MWEMXKQJQ.xml", "Merikare--pCarlsberg-VI/FTVMO4SFGBHHBA4RTMZITSRNAM.xml"],
    "HC": ["Heavenly-Cow--Tutankhamun-shrine/62AD3D3IY5EMTHDDJZ5UV42RWM.xml", "Heavenly-Cow--KV9-Ramses-VI/ENW4HOGRDVHFFB4UNYYQZQ4ZKY.xml"],
    "PT571": ["PT-571--West-wall-south/PFW6EIFCGRBQ5KWI44CEVLMVAI.xml"],
    "PT486": ["PT-486--East-wall/43NPRIN3UJGCJN7UOHQKGNYJLA.xml"],
    "BD": ["BD-125--pJuja-CG-51189/ZJ45MN6I2BEBXIOF4E2OH4PK64.xml", "BD-125--pMaiherperi-CG-24095/S4KP2OGKXFCPPK7Q5MHFEE6R7A.xml"],
    "MR": ["Merikare--pMoskau-4658/Z3IP3NIFJVGTNIV47MWEMXKQJQ.xml", "Merikare--pCarlsberg-VI/FTVMO4SFGBHHBA4RTMZITSRNAM.xml"],
    "SI": ["Sinuhe--oAshmolean-1945.40-AOS/RP2F6BGNDBAARDBNDHGFSFPIEM.xml"],
    # Round 9 run 4: the Instructions
    "PH": ["Ptahhotep--pBM-EA-10371-L1/3W45TQYQ3RCX5DXZ7DIZ43JWNQ.xml", "Ptahhotep--pBM-EA-10509-L2/KETLFI2GYFFA5BT77EZJJRIEGQ.xml",
           "Ptahhotep--tCarnarvon-1/VPAOENGVZFEZ5G5MZFIAJUBKTQ.xml"],
    "AH": ["Amenemhat--pMillingen/SBXNEXLFQZFVZDN7QNQEUOYMDY.xml"],
    "NH": ["Nile-Hymn--pChester-Beatty-V/LZJHQUCT6VBN7JV4GD4ZNUJ6ZM.xml", "Nile-Hymn--pAnastasi-VII/GIBRRJQX7JG7REZJDTBQFXGAUQ.xml"],
    "AD": ["Any--tBerlin-8934/WOAIM6KKGJDJ5OUDFHRFJ542NM.xml", "Any--pGuimet-16959/XVPVMGXHBVEA3B7FGSAEEYWU44.xml"],
    "AN": ["Any--pDeM-1/B6NZVDDMZBGXHISVKURTB7QNK4.xml", "Any--pGuimet-16959/XVPVMGXHBVEA3B7FGSAEEYWU44.xml",
           "Any--pSaqqara-EES-75-S-45/XGPOLN6GCNCKXHZ3KCUHOSHMKE.xml", "Any--pChester-Beatty-V/BKWV6KZXZRFRXOYEBEM3UMHMHI.xml",
           "Any--oDeM-1259/26K3H7MFJ5EZVFOLKGYCM46NPA.xml", "Any--oDeM-1659/E7Z4XR3RGRASHHBTF3AN3H7ZYA.xml",
           "Any--oDeM-1063/AREJSMC3K5F3BLED4DZP63CGFI.xml", "Any--oDeM-1658/USV4EUUIMNEAZAFJQZLJ6NPQNE.xml",
           "Any--oDeM-1639/32A74UPOABEMBLADK2SQG2C6FE.xml", "Any--oGardiner-357/HUZOX73ZHRB43AUMGWQCO4RXEI.xml"],
    # Round 12 run 4: the other copies of the Antef song (Saqqara), of the harpers' texts F (TT 364, TT 23) and H (TT 373, 178, 159), of the Short Hymn
    "HR1": ["Harpers-Songs/OZGXYRCUPBBHHB2EBELUU5FTEM.xml"],
    "HR2": ["Harpers-Songs/ISUS5NE27VBDVMPHTRD4MWXB6E.xml", "Harpers-Songs/DK2E3OFE7RB3ZCBBNYTFSP3VQE.xml", "Harpers-Songs/SGAKROLJYZEERAM7HO3ZZWRF3E.xml", "Harpers-Songs/6VQGJW7VPBEZDCRR2ZTRDJ6M5E.xml", "Harpers-Songs/ZBJJXNTU5FAGNCE3PGFJTB2VDE.xml"],
    "AT1": ["Amarna-hymns/SVWMJDCVWRCZDN2GDN6BDE6GWU.xml", "Amarna-hymns/NISRGA5VJFDDJFPIFX7F2OA4TY.xml", "Amarna-hymns/JDBPXAA6FJCLPISS6IBYWXRM2Q.xml", "Amarna-hymns/C6P4LHWKSNF6LBCPZHBPCPOYGQ.xml", "Amarna-hymns/Q7QGPPO4YVFU3DLASSVCGONIS4.xml"],
    # Round 13 run 5: the other copies of the Poem (Luxor L1, L2, Karnak K1, pChester Beatty III), of the Bulletin (Luxor L2, L1, the Ramesseum), the ostraca of Hori's letter
    "KD1": ["Kadesh/YY7S4XAC3RH2RHCKRU4NI5HYB4.xml", "Kadesh/ZGA6QTAVA5FJTPJEJFFDNROTFY.xml", "Kadesh/YHSQGU4ZORF5LP2FZ7YEGJ57QY.xml"],
    "KD2": ["Kadesh/YY7S4XAC3RH2RHCKRU4NI5HYB4.xml", "Kadesh/ZGA6QTAVA5FJTPJEJFFDNROTFY.xml", "Kadesh/YHSQGU4ZORF5LP2FZ7YEGJ57QY.xml", "Kadesh/KHSOIEZJJFFWJMTR26DED232WI.xml"],
    "KB": ["Kadesh/WNMD5N6ZUZFNXM5DE3U4GKCQTI.xml", "Kadesh/DXUUI4UYHNH6RP3IVNCORXQDX4.xml", "Kadesh/5VUXT4ZXMVBEVFOCPY5QZJNTUE.xml"],
    "HO1": ["Hori--ostraca/CLCWURAJERAY3P3Z3PQUNGAWXM.xml", "Hori--ostraca/HBTRJQ2HVJBTVAVL5AOGJ24TN4.xml", "Hori--ostraca/653UP5DDTJGVJMCR2QASKZSAKU.xml", "Hori--ostraca/6YF7FKHWQVAWDM2MK4CFQ6RRZY.xml", "Hori--ostraca/3YIIVF42EBBVFGCM5HTEHV6VEM.xml", "Hori--ostraca/RRJEEGQHYFGFNP2BDLV427K7QE.xml", "Hori--ostraca/D5IMHKBHF5GNLPCODNJHVMXTSA.xml", "Hori--ostraca/QTVLCAGP5BFILMLEUYGTAJ65BM.xml", "Hori--ostraca/LJMBTXYVQRHZVATCVMX5RQFJ6U.xml", "Hori--ostraca/RWVF5G4NN5D7JGO24BNB42SMS4.xml", "Hori--ostraca/UZU4RLZY2ZAZ5JYTXRA3T2A26Y.xml", "Hori--ostraca/7Y7MQ6L7MBDHPAFNR35KL6AY2U.xml", "Hori--ostraca/FM5WV6DQ7VB3TFLNSSTQQW773U.xml", "Hori--ostraca/ARMZIR33SFGMPOVVVU6N7NFJVM.xml", "Hori--ostraca/IFKREV7DRBGLBKBS6JSY2BMQZQ.xml", "Hori--ostraca/Y2J6M44YXRALJCHQWIR3Z4DWYA.xml", "Hori--ostraca/6JGEHWKCWJCTLDI4NO3RBZP2YM.xml", "Hori--ostraca/SWTYQ2QX7ZGOBEPIESW33ZCSD4.xml", "Hori--ostraca/3RJM6OZKWFCTJL2WELLM4FS54U.xml", "Hori--ostraca/44KZ6RX3AVEFPM3DQX3ZLQMSUY.xml"],
    "HO2": ["Hori--ostraca/RYNSFK3HNJGPJI4CCLMFFSFTZI.xml", "Hori--ostraca/YTY4CCVXTVAEVMBORYHOCGEW3Q.xml", "Hori--ostraca/B4BFWNCRLNE6RHH5AS6UPSONUM.xml", "Hori--ostraca/EA72KWZJJJGI5J6JNZAXGHS7PQ.xml"],
    "KP": ["Khakheperreseneb--oKairo-JE-50249/UIJINU5ZIRFNRFODPVMJDQZUYM.xml"],
}
# pWestcar 2,21–4,7: the fifth-day dossier's excerpt (WC). Its `>` lines are the dossier's, kept identical by verify
# (the dossier is not edited from here: a revision is recorded in WE's entry as `[סטייה מן התיק: <reason>]`, for the lead).
DOSSIER_WC = os.path.join(ROOT, "מיתוסים-אוגריתיים", "3-תיק-היום-החמישי", "annotated-WC.rtl.md")
NIQ = "֑-ֽֿ-ׇ"


# ---------------------------------------------------------------- base texts
def _pt_label(lab):
    return re.sub(r"\s*=.*$", "", lab).strip().replace(" ", ".")


def _alt_gaps(words):
    """Amenemope: AED's <gap/> between two analyses of one written stretch (no text is lost there) -> ' / '.

    The TLA gives two analyses of a written word or of several words, and AED separates them with a <gap/>.
    Every single gap inside a line (a word before it and a word after it, neither a gap) is such a separator
    (checked against the TLA's German, which marks no loss at any of them; review pass (a), 2026-10-23); until
    then only a gap between two similar single words was caught, and 8 multi-word ones were printed as `[…]`.
    Gaps at a line end or in a run of gaps (27.17, 27.18, 28.1) stay `[…]`."""
    out = []
    for i, w in enumerate(words):
        if (w["feats"] == "gap" and out and out[-1]["feats"] not in ("gap", "alt")
                and i + 1 < len(words) and words[i + 1]["feats"] != "gap"):
            out.append({"id": "", "surf": "/", "lemma": "", "feats": "alt", "gloss": ""})
            continue
        out.append(w)
    return out


_DATA = {}


def rows(key):
    """[row], row = {label, text, words: [{surf, lemma, feats, gloss}], sents, orig}."""
    if key in _DATA:
        return _DATA[key]
    proj, title, kind, f, sel = UNITS[key]
    out = []
    if kind == "aed-EB":
        out = ebers_tables.eb_rows(key, functools.cache(lambda f: _aed_flat(os.path.join(AED, f))))
    elif kind == "tsv":
        if not os.path.exists(MT_TSV):
            sys.exit(f"missing {MT_TSV}")
        for l in open(MT_TSV, encoding="utf-8"):
            if l.startswith("#") or not l.strip():
                continue
            c = l.rstrip("\n").split("\t")
            out.append({"label": c[0].strip(), "text": c[1].strip(), "words": [], "sents": [], "orig": c[0].strip()})
    elif kind == "aed-NU":
        for tk, title, tid in nu_chapters(key):
            seen = set()
            for ln in aed2md.parse(os.path.join(AED, NU_DIR, tid + ".xml")):
                lab = ln["label"].strip()
                m = re.match(r"^(\d+)\. (Stätte|Darstellung)$", lab)
                if m:
                    lab = ("S" if m.group(2) == "Stätte" else "D") + m.group(1)
                lab = {"?": "x"}.get(lab, lab).replace(" ", "")
                while lab in seen:   # a label the TLA repeats inside a chapter (Tb 7, Tb 149): b, c …
                    lab += "b"
                seen.add(lab)
                out.append({"label": f"{tk}.{lab}", "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                            "sents": ln["sents"], "orig": f"{title} {ln['label']}", "chapter": tk, "tid": tid})
    elif kind == "aed-UN":
        flat = {}
        for l in open(UN_TSV, encoding="utf-8"):
            if l.startswith("#") or l.startswith("key\t") or not l.strip():
                continue
            c = l.rstrip("\n").split("\t")
            if c[0] != key:
                continue
            k_, lab, spell, n, pyr, wall, sig, aed, i, j, lb = c
            if sig == "A":
                out.append({"label": lab, "text": f"[Allen 2013 I, PT {spell} {n}, Pyr. {pyr or '–'}]", "words": [],
                            "sents": [], "orig": f"PT {spell}, Unas {wall} {lb} (not in AED: Allen)", "spell": spell,
                            "n": n, "sig": sig, "pyr": pyr, "wall": wall, "tid": ""})
                continue
            if aed not in flat:
                flat[aed] = _aed_flat(os.path.join(AED, aed))
            ws = flat[aed][int(i):int(j)]
            sents = []
            for w in ws:
                if w["sent"] and w["sent"] not in sents:
                    sents.append(w["sent"])
            out.append({"label": lab, "text": " ".join(w["surf"] for w in ws), "words": ws, "sents": sents,
                        "orig": f"PT {spell}, {sig} {lb}" + ("" if sig == "W" else f" (Unas: {wall})"), "spell": spell,
                        "n": n, "sig": sig, "pyr": pyr, "wall": wall, "tid": aed})
    elif kind == "aed-SI":
        # Sinuhe: R 1–23 (pBerlin 10499; the beginning, lost in B), then B 1–311 (pBerlin 3022). B's Amherst
        # fragments (labels Am., An., …: the lost start of B, parallel to R) and its '?' line are left to the apparatus.
        for pref, path in (("R", f[0]), ("B", f[1])):
            for ln in aed2md.parse(os.path.join(AED, path)):
                lab = ln["label"].strip()
                if not re.match(r"^\d+$", lab) or (pref == "R" and not (sel[0] <= int(lab) <= sel[1])):
                    continue
                out.append({"label": pref + lab, "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                            "sents": ln["sents"], "orig": ln["label"]})
    elif kind == "aed-PE":
        # the Eloquent Peasant (Round 10 run 3; renderings §15.1): R 1,1–8,3 (the opening, until B1 1 begins), then B1
        # 1–326 (Parkinson's numbering: the TLA's "alt" numbers; its Amherst I rows 1–31 parallel R and are left to
        # the apparatus), then B2 91–142 (B2 1–90 parallel B1 ≈ 236–326: witnesses)
        for ln in aed2md.parse(os.path.join(AED, PE_FILES["R"])):
            lab = ln["label"].strip().lstrip("{").split("/")[0]
            out.append({"label": "R" + lab.replace(",", "."), "text": " ".join(w["surf"] for w in ln["words"]),
                        "words": ln["words"], "sents": ln["sents"], "orig": "R " + ln["label"]})
            if lab == "8,3":
                break
        for ln in aed2md.parse(os.path.join(AED, PE_FILES["B1"])):
            m = re.search(r"/alt (?:B1, )?(\d+)$", ln["label"].strip())
            if not m:
                continue
            out.append({"label": "B1." + m.group(1), "text": " ".join(w["surf"] for w in ln["words"]),
                        "words": ln["words"], "sents": ln["sents"], "orig": "B1 " + ln["label"]})
        for ln in aed2md.parse(os.path.join(AED, PE_FILES["B2"])):
            lab = ln["label"].strip()
            if re.match(r"^\d+$", lab) and int(lab) >= 91:
                out.append({"label": "B2." + lab, "text": " ".join(w["surf"] for w in ln["words"]),
                            "words": ln["words"], "sents": ln["sents"], "orig": "B2 " + ln["label"]})
    elif kind in ("aed-BA", "aed-IP"):
        seen = set()
        for ln in aed2md.parse(os.path.join(AED, f)):
            lab = ln["label"].strip()
            if lab == "?" and not re.sub(r"[\[\]…_ ]", "", " ".join(w["surf"] for w in ln["words"])):
                continue
            lab = (lab.replace("pAmherst 3, Fragm. I", "AmF").replace("pAmherst 3, ", "Am")
                   .replace("pBerlin P 3024, (x+)", "x+").replace(" ", "").replace("L.", "L"))
            while lab in seen:   # a label the TLA repeats (an alternative analysis of a line): b, c …
                lab += "b"
            seen.add(lab)
            out.append({"label": lab, "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                        "sents": ln["sents"], "orig": ln["label"]})
    elif kind == "aed-LR":
        for no, tid, pap, cp, wp in LR_ORDER:
            if not (sel[0] <= no <= sel[1]):
                continue
            seen = set()
            for ln in aed2md.parse(os.path.join(AED, LR_DIR, tid + ".xml")):
                lab = ln["label"].strip()
                if lab == "?" and not re.sub(r"[\[\]…_ ]", "", " ".join(w["surf"] for w in ln["words"])):
                    continue
                lab = lab.replace("rto.", "").replace("vs.address", "vA").replace("vs.", "v").replace("?", "x").replace(" ", "")
                while lab in seen:
                    lab += "b"
                seen.add(lab)
                out.append({"label": f"{no}.{lab}", "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                            "sents": ln["sents"], "orig": f"LRL {no} ({pap}) {ln['label']}", "letter": no, "tid": tid})
    elif kind == "aed-BR":
        on = sel is None
        for ln in aed2md.parse(os.path.join(AED, f)):
            lab = ln["label"].strip()
            lab = BR_FIX.get(lab, lab).replace(" ", "")
            if sel and lab == sel[0]:
                on = True
            if on:
                out.append({"label": lab, "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                            "sents": ln["sents"], "orig": ln["label"]})
            if sel and lab == sel[1]:
                break
    elif kind == "aed-PI":
        for pre, tid in PI_ORDER:
            for ln in aed2md.parse(os.path.join(AED, PI_DIR, tid + ".xml")):
                m = re.search(r"(\d+)$", ln["label"].strip())
                lab = f"{pre}.{m.group(1)}" if pre else m.group(1)
                if out and out[-1]["label"] == lab:   # the queens' caption and their speech (Grimal C.5, C.15), both line 1
                    lab += "b"
                out.append({"label": lab, "text": " ".join(w["surf"] for w in ln["words"]),
                            "words": ln["words"], "sents": ln["sents"], "orig": ln["label"], "tid": tid})
    elif kind == "aed-HK":
        for no, d, tid, pap in f:
            for ln in aed2md.parse(os.path.join(AED, d, tid + ".xml")):
                lab = ln["label"].strip().replace("rto", "").replace("vso", "v").replace("vs.", "v").replace(" ", "")
                out.append({"label": f"{no}.{lab}", "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                            "sents": ln["sents"], "orig": f"{pap} {ln['label']}", "letter": no, "tid": f"{d}/{tid}"})
    elif kind == "aed-MX":   # Round 12 run 4: several records; a label the TLA repeats gets b, c …
        seen = set()
        for pre, d, tid, src, rx in MX[key]:
            for ln in aed2md.parse(os.path.join(AED, d, tid + ".xml")):
                lab = ln["label"].strip()
                if lab.lstrip("[").startswith("Beischrift"):   # Ay's prayer: the caption of his wife's picture is no part of it
                    break
                if not ln["words"] or (rx and not re.search(rx, lab)):
                    continue
                if lab == "?":   # the words before the record's first <lb>: the end of the line the record before stops in
                    lab = {"LKHDB": "1,1", "BPDD4": "4,1"}.get(tid[:5], "x")
                lab = re.sub(r"^(Rto\. |Vso |Vso\. (?=\d))", lambda m: "v" if m.group(1) == "Vso. " else "", lab)
                lab = lab.replace("VI 6", "6,6").replace("C 17", "17").replace("&quot;1&quot;", "0")   # "0": the caption beside song 2
                if tid.startswith("VZCANM") and lab == "11":   # the TLA's slip for the Short Hymn's line 2
                    lab = "2"
                if pre in ("C", "G") and re.match(pre + r" \d", lab):
                    lab = lab[2:]
                if key in RUN13:   # "1,23 = 3,1" (Wenamun) -> 1,23; "Rf. 1", "S 1,1" (Kadesh) -> R1, S1,1
                    lab = re.sub(r"^Rf\. ", "R", lab.split(" = ")[0])
                lab = {"Westkolumne": "W", "Mittelkolumne": "M", "Ostkolumne": "O"}.get(lab, lab)
                lab = (pre + lab).replace(" ", "")
                while lab in seen:
                    lab += "b"
                seen.add(lab)
                out.append({"label": lab, "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                            "sents": ln["sents"], "orig": f"{src} {ln['label']}", "tid": f"{d}/{tid}"})
    elif kind == "aed-AD":
        # Any's lost opening (Round 9 run 4): pDeM 1 (Quack's D) from its first line to the line before pBoulaq 4's
        # first preserved words (D x+7.7 = B 13,x+3: renderings §14.1)
        on = False
        for ln in aed2md.parse(os.path.join(AED, f)):
            lab = ln["label"].strip().replace(" ", "")
            if lab == sel[0]:
                on = True
            if on:
                out.append({"label": "D" + lab, "text": " ".join(w["surf"] for w in ln["words"]), "words": ln["words"],
                            "sents": ln["sents"], "orig": ln["label"]})
            if lab == sel[1]:
                break
    else:
        lines = aed2md.parse(os.path.join(AED, f))
        for i, ln in enumerate(lines):
            lab = ln["label"]
            if kind == "aed-E":
                if not (sel[0] <= i + 1 <= sel[1]):
                    continue
                lab = f"E{i + 1}"
            elif key.startswith("PT"):
                lab = _pt_label(lab)
            elif key in INSTR:
                # Round 9 run 4: the TLA's '?' row before a lost beginning holds only gap marks: not an entry
                if lab.strip() == "?" and not re.sub(r"[\[\]…_ ]", "", " ".join(w["surf"] for w in ln["words"])):
                    continue
                lab = lab.strip().replace(" ", "").replace("Rto", "R").replace("Vso", "V").lstrip("{")
                if key == "PH" and lab == "19.9":   # the TLA writes the last line of pPrisse 19 with a dot
                    lab = "19,9"
                if key == "AN" and lab == "19,9":   # … and one line of pBoulaq 4 with a comma
                    lab = "19.9"
            elif key in TALES:
                lab = re.sub(r"^rto\s+", "", lab.strip()).replace(" ", "")
            words = _alt_gaps(ln["words"]) if key == "AM" else ln["words"]
            out.append({"label": lab, "text": " ".join(w["surf"] for w in words), "words": words,
                        "sents": ln["sents"], "orig": ln["label"]})
    _DATA[key] = out
    return out


def order(key):
    return [r["label"] for r in rows(key)]


def row(key, lab):
    for r in rows(key):
        if r["label"] == lab:
            return r
    return None


def plain_src(t):
    """A base line without bracket marks: for comparisons and licences."""
    t = re.sub(r"\{[^}]*\}|‹[^›]*›", "", t or "")   # ‹n,m›: the papyrus line that begins here (Ebers)
    t = re.sub(r"[\[\]⸢⸣⟨⟩()?]", "", t)
    t = t.replace("…", " ").replace(" / ", " ").replace(" | ", " ")
    return re.sub(r"\s+", " ", t).strip()


def license_text(key, lab, edges=True):
    r = row(key, lab)
    if not r:
        return ""
    lems = " ".join(sorted({"tla" + w["lemma"].replace("tla", "") for w in r["words"] if w.get("lemma")}))
    t = plain_src(r["text"])
    if key in UNAS and r.get("sig") == "A":   # a line read from Allen 2013: his transliteration licenses it (local)
        al = allen_lines().get((r["spell"], lab.split(".", 1)[1]))
        if al:
            t += " " + " ".join(al[1]).translate(str.maketrans({"Ʒ": "ꜣ", "Ƹ": "ꜥ", "ḩ": "ẖ"})).replace(".", "=")
    # a word split across two lines: also join the edge tokens with the neighbours
    rs = rows(key)
    i = rs.index(r)
    extra = ""
    if i > 0 and plain_src(rs[i - 1]["text"]).split() and t.split():
        extra += " " + plain_src(rs[i - 1]["text"]).split()[-1] + t.split()[0]
    if i + 1 < len(rs) and plain_src(rs[i + 1]["text"]).split() and t.split():
        extra += " " + t.split()[-1] + plain_src(rs[i + 1]["text"]).split()[0]
    return (t + (extra if edges else "") + " | " + lems).lower()


# ---------------------------------------------------------------- annotated files
def annotated_path(key):
    return os.path.join(HERE, UNITS[key][0], f"annotated-{key}.rtl.md")


def translation_path(key):
    return os.path.join(HERE, UNITS[key][0], f"translation-{key}.rtl.md")


def read_annotated(key):
    """({label: hebrew}, label sequence, {label: source line}, {label: entry text}, problems) or None."""
    p = annotated_path(key)
    if not os.path.exists(p):
        return None
    heb, seq, src, body, probs = {}, [], {}, {}, []
    cur = None
    for l in open(p, encoding="utf-8"):
        l = l.rstrip("\n")
        m = re.match(r"^### (\S+)\s*$", l)
        if m:
            cur = m.group(1)
            if cur in heb:
                probs.append(f"duplicate entry {cur}")
            heb[cur], body[cur] = [], []
            seq.append(cur)
            continue
        if l.startswith("## ") or l.startswith("# "):
            cur = None
            continue
        if cur is None:
            continue
        body[cur].append(l)
        if l.startswith("> "):
            heb[cur].append(l[2:].strip())
        elif l.startswith("`") and cur not in src and not heb[cur]:
            src[cur] = l.strip()
    for k, v in heb.items():
        if len(v) != 1:
            probs.append(f"entry {k}: {len(v)} '>' lines")
    return ({k: (v[0] if v else "") for k, v in heb.items()}, seq, src,
            {k: "\n".join(v) for k, v in body.items()}, probs)


def present_keys():
    return [k for k in UNITS if os.path.exists(annotated_path(k))]


def all_hebrew():
    out = {}
    for k in present_keys():
        a = read_annotated(k)
        out[k] = a[0] if a else {}
    return out


def strip_marks(s):
    """Hebrew without brackets, editorial marks, footnote refs, quotation marks and niqqud (keeps the maqaf)."""
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    s = re.sub(r"[\[\]⟨⟩*?\"'“”״{}]", "", s)
    s = re.sub(r"[֑-ֽֿ-ׇ]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def nopunct(h):
    return re.sub(r"\s+", " ", re.sub(r"[.,;:!–—]", " ", h)).strip()


# ---------------------------------------------------------------- gates (renderings.md §5–§6)
W = r"(?<![א-ת])[ובלמהכש]{0,3}"     # optional prefixes at a word start
WN = r"(?<![א-ת])[ובלהכש]{0,3}"     # the same without מ
E = r"(?![א-ת])"


def alt(*forms):
    return "(?:" + "|".join(forms) + ")"


# (regex on the bracket-free unvocalized line, licensing regex on the licence text or None = never, why)
RESERVED = [
    # --- Gen 1–2 and the dossier's words: never in an Egyptian line (no Egyptian cognate) ---
    (W + alt("אלוהים", "אלהים", "אלוהי", "אלהי", "אלוהיו", "אלוהינו", "אלוהיך") + E, None, "nṯr = אֵל / nṯr.w = אֵלִים; אֱלֹהִים never (§5.1)"),
    (W + alt("ברא", "בורא", "בראו", "בראה", "בראתי", "נברא", "נבראו", "בריאה", "בריאת", "ויברא", "יברא", "בראם", "בוראו", "בוראם") + E, None,
     "the root ברא never: jri̯ = עָשָׂה, qmꜣ = יָצַר?, ms = יָלַד, ḫpr = נִהְיָה (§5.1); Gen 1's `בָּרָא` only in the apparatus"),
    (W + alt("תנין", "תנינים", "התנין", "התנינים") + E, None, "msḥ (crocodile) = תִּמְסָח; `תַּנִּין` never in a line (the dossier rule; Ex 7:9 in the apparatus)"),
    (W + alt("לויתן", "לוויתן") + E, None, "לִוְיָתָן never"),
    (W + alt("תהום", "תהומות", "התהום", "תהומה") + E, None, "Nun = נוּן; `תְּהוֹם` never (Gen 1:2 in the apparatus)"),
    (W + alt("תהו", "ותהו", "בהו", "ובהו") + E, None, "תֹּהוּ / בֹּהוּ never"),
    (W + alt("רקיע", "הרקיע", "רקיעים") + E, None, "p.t = שָׁמַיִם; רָקִיעַ never"),
    (W + alt("שאול", "שאולה") + E, None, "dwꜣ.t = הַדּוּאַת (transliterated); שְׁאוֹל never"),
    (W + alt("מבול", "המבול") + E, None, "no flood in these texts: מַבּוּל never"),
    (W + alt("שבת", "השבת", "שבתו", "שביתה", "וישבות", "שבתה", "שבות") + E, r"\bšb,t|\bšbb,t|wꜣ?~?šb,t", "the root שבת never (Gen 2:2–3): ḥtp = נָח (Ex 20:11 `וַיָּנַח`)"),
    (W + alt("נשמה", "נשמת", "נשמתו", "נשמות") + E, r"nšm,t|nšm\.t", "ṯꜣw = רוּחַ (the dossier's E130); נְשָׁמָה never (Gen 2:7 in the apparatus)"),
    (W + alt("נחם", "ניחם", "נחמתי", "וינחם", "נחמה", "התנחם", "נחמו") + E, None, "the root נחם never (Gen 6:6–7): no Egyptian word for 'regret' in the Cow"),
    (W + alt("התעצב", "ויתעצב", "עצב", "עצבון", "עיצבון", "תתעצב", "יתעצב", "מתעצב", "נעצב", "עצוב") + E, None, "עצב never (Gen 6:6, 3:16–17)"),
    (W + alt("מחה", "אמחה", "ימחה", "נמחה", "מחו", "מחית") + E, r"\bMḥy,t|tla852587", "the root מחה never (Gen 6:7, 7:4, 23): render the Egyptian verb by its own sense"),
    (W + alt("שחת", "השחית", "השחיתו", "נשחת", "נשחתה", "משחית", "המשחית", "להשחית", "אשחית", "ישחית", "שחתה", "שחיתות", "השחתה", "שחתו") + E + r"(?<!משחת)", None, "the root שחת never (Gen 6:11–13, 17, 9:11, 15): render the Cow's verbs of killing by their own sense (smꜣ = הָרַג …)"),
    (W + alt("יצר", "יצרו", "יצרה", "יצרי", "וייצר", "יוצר", "יוצרו", "יוצרם", "ייצר", "יצרתי") + E, r"qmꜣ", "the root יצר only for qmꜣ 'create' [equivalent Gen 2:7] (the noun יֵצֶר of Gen 6:5 never; qd 'build' = בָּנָה)"),
    (W + alt("אדמה", "האדמה", "אדמתו") + E, None, "אֲדָמָה never (no Egyptian cognate; tꜣ = אֶרֶץ, ꜣḥ.t = שָׂדֶה)"),
    (W + alt("רוח", "רוחות", "הרוח", "רוחו", "רוחי", "רוחה", "רוחם") + E, r"ṯꜣw|ṯꜣ,w|\bnfw|šw\b|šw,t|ṯꜣ\.wj|tla73860", "רוּחַ only for ṯꜣw 'breath, wind, air' (the dossier's E130) [equivalent Gen 1:2, 2:7]"),
    (W + alt("צלם", "צלמו", "צלמיו", "צלמים", "בצלמו", "צלמי") + E, r"snn|ẖnty|tjt|twt|ẖnt", "צֶלֶם only for snn (the dossier's E131) and the image words (twt, tjt): Gen 1:26–27"),
    (W + alt("דמות", "דמותו", "בדמות", "כדמות", "דמותם") + E, r"twt|tjt|tj\.t|qj|qd\b", "דְּמוּת only for twt / tjt / qj 'form' (Gen 1:26)"),
    (W + alt("טוב", "טובה", "טובים", "טובות", "היטיב", "ייטב", "טובו", "טובי", "טובתו", "טובתי", "מיטב", "הטוב", "הטובה") + E, r"nfr",
     "טוֹב only for nfr [equivalent Gen 1] (ꜣḫ 'useful, better' = מוֹעִיל / the 'better than' saying מוּטָב … מִ־)"),
    (W + alt("תורה", "תורת", "תורתי", "תורתו", "התורה", "תורות") + E, None, "תּוֹרָה never: sbꜣ.yt = מוּסָר (Prov 1:8, 23:12) [equivalent]"),
    # --- Amenemope and the Torah / Proverbs (renderings §4.3) ---
    (W + alt("גבול", "גבולות", "גבולי", "גבולו", "הגבול", "הגבולות", "גבולה", "גבולם") + E, r"tšj|tꜣš|ṯꜣš|tš,jw|tšjw|tšj|tšꜣ|tla169650", "גְּבוּל only for tꜣš / tšj 'boundary' [equivalent Deut 19:14, Prov 22:28]"),
    (W + alt("הסיג", "תסיג", "מסיג", "תסג", "יסיג", "הסגת", "נסוג", "נסג", "נסוגים", "נסוגה", "נסוגות", "נסוגו", "יסוג", "ייסוג", "תיסוג", "תסוג") + E, None, "the root סוג / נסג never (Deut 19:14, 27:17, Prov 22:28): rmni̯ = הֵזִיז / נָשָׂא, hꜣd = פָּלַשׁ"),
    (W + alt("השיג", "תשיג", "ישיג", "אשיג", "השיגו", "משיג") + E, r"pḥ", "השיג (נשג 'reach') only for pḥ 'reach' (MK E138, HC 29); it shares the letters of the reserved הִסִּיג"),
    (W + alt("אלמנה", "אלמנות", "אלמנת", "האלמנה", "אלמנתו") + E, r"ḫꜣr|ḫꜣrj|ḫꜣ\(rj\)|ḫꜣrt", "אַלְמָנָה only for ḫꜣr.t [equivalent Prov 23:10 (the emendation `גבול אלמנה`), Deut 24:19–21]"),
    (W + alt("יתום", "יתומים", "היתום", "יתומה", "יתומי") + E, r"\btfn|tfn,t|tfn\.t", "יָתוֹם only for the PT word tfn 'orphan' (Round 8 run 1; Ps 82:3); else never: nmḥ = דַּל (Late Egyptian 'poor man'; Prov 23:10 `יְתוֹמִים` in the apparatus)"),
    (W + alt("איפה", "האיפה", "איפות", "איפת", "ואיפה") + E, r"jp,t|jp\.t|\bjpt|jp\b|jpy-s,t|jpj-s,t|\b1/(?:4|8|16|32|64)\b", "אֵיפָה only for jp.t (the oipe) [cognate: an Egyptian loanword, Deut 25:14–15, Lev 19:36, Prov 20:10]"),
    (W + alt("פלס", "הפלס", "פלסים") + E, r"jws|jwsw|jws,w|jwsꜣ|ꜣwsw", "פֶּלֶס only for jws(w) 'the hand-balance' [equivalent Prov 16:11, Isa 40:12]"),
    (W + alt("מאזנים", "מאזני", "המאזנים", "מאזניו", "מאזניים") + E, r"mḫꜣ|mḫꜣy|mḫꜣ,t|mḫꜣ\(y\)|mꜥḫꜣ|tla74300", "מֹאזְנַיִם only for mḫꜣ.t 'the balance' [equivalent Lev 19:36, Prov 16:11, 11:1]"),
    (W + alt("שחד", "השחד", "שוחד") + E, None, "שֹׁחַד never: fqꜣ 'reward' = שָׂכָר (Ex 23:8, Deut 16:19 in the apparatus)"),
    (W + alt("עור", "עיוור", "עוור", "העור", "העיוור", "העוור", "עורים", "עיוורים", "עוורים") + E, r"kꜣmn|kꜣmꜣn|špw|šp\.w|\bšp\b|tla153620|bꜣk|jnm|dḥr|msq|ḏḥꜥ|mskꜣ|tla123140|ḫꜥr|tla600161", "עִוֵּר (and `עוֹר` 'skin': jnm, dḥr) only for kꜣmn 'blind' [equivalent Lev 19:14, Deut 27:18]"),
    (W + alt("פסח", "הפסח", "פסחים", "פיסח") + E, r"qbqb", "פִּסֵּחַ only for qbqb 'lame' [equivalent Lev 21:18]"),
    (W + alt("גר", "הגר", "גרים", "לגר", "גרך") + E, None, "גֵּר never (Amenemope's stranger ḏrjḏrj = נָכְרִי; Deut 24:19 in the apparatus)"),
    (W + alt("גואל", "גאל", "גואלו", "גואלם", "הגואל", "גואלי", "גאלם") + E, None, "גֹּאֵל never (the wisdom corpus's reservation; Prov 23:11 in the apparatus)"),
    (W + alt("מוסר", "המוסר", "מוסרי", "מוסרו") + E, r"sbꜣ|sbꜣ,yt|sbꜣyt|sbꜣ,y\(t\)|sbꜣ\.yt|sbꜣ,tj|tla854525", "מוּסָר only for sbꜣ.yt [equivalent Prov 1:8, 23:12]"),
    (W + alt("שלושים", "שלשים", "שלישים", "השלושים", "השלשים") + E, r"\b\d?3\d\b|mꜥbꜣ|mꜥbꜣ,yt|rʾ,wj", "שְׁלֹשִׁים only for the number 30 / the Thirty (Prov 22:20)"),
    (W + r"(?<!ל)" + alt("חם", "החם", "חמים", "החמים", "חמם") + E,  # (?<!ל): `לחם` "bread" (+ prefixes) is not the hot man (AM 5.5)
     r"šmm|šmw|\bšm\b|šmmt|srf|\bḥmm|tla854574|šmꜣ~m|tla154890|(?<![\w,.-])ḫm(?![\w,-])|-ḫm\b", "the hot man (and the place name Ḫm, Letopolis `חֶם`: BD): pꜣ šmm = הַחַם (always vocalized: Ham, Gen 9:18)"),
    (W + alt("כסיל", "הכסיל", "כסילים", "אויל", "האויל", "אוילים", "נבל", "הנבל") + E, r"wḫꜣ|\bḫm\b|ḫm,w|\bbn,t\b|\bbn\(,t\)|bn,\(t\)|tla54650", "the fool words of Proverbs only for the Egyptian fool words: wḫꜣ = כְּסִיל, ḫm 'the ignorant' = הַבּוּר? (renderings §4.3)"),
    # --- Egyptian loanwords in Hebrew (renderings §4.2): only for their Egyptian source ---
    (W + alt("תבה", "תיבה", "התבה", "התיבה", "תבת", "תיבת", "תבתו", "תיבתו", "תבתך", "תיבתך") + E, r"ḏbꜣ|ḏb\(ꜣ\)|ḏbꜣ,t|ṯbt|db\.t|\btbhꜣ?\b|tla170740", "תֵּבָה only for ḏbꜣ.t 'chest, coffin' [cognate: Egyptian loanword, Gen 6:14, Ex 2:3]"),
    (W + alt("יאור", "היאור", "יאורים", "היאורים", "יאורי", "יאוריהם", "יאר") + E, r"jtrw|jtr\b|jwtr|jtwr|jwtwr|jtr,w|jꜣtr|\bjtrw|tla33370", "יְאֹר only for jtrw 'river' [cognate: Egyptian loanword, Gen 41:1, Ex 2:3]"),
    (W + alt("סוף", "הסוף", "בסוף", "כסוף") + E, r"ṯwf|ṯwfj|twfj", "סוּף only for ṯwfj 'papyrus thicket' [cognate: loanword, Ex 2:3]; 'end' = קֵץ / אַחֲרִית"),
    (W + alt("אחו", "האחו", "באחו") + E, r"ꜣḫ\b|ꜣḫ,w|ꜣḫ-w|ꜣḫw|bꜣẖ|bꜣḫ", "אָחוּ only (the place Bꜣẖ.w `בָּאחוּ` licensed: BD 108, 125) for ꜣḫ(w) 'reed meadow' [cognate: loanword, Gen 41:2]"),
    (W + alt("פרעה", "פרעו", "לפרעה", "הפרעה") + E, r"pr-ꜥꜣ|pr-ꜥꜣ", "פַּרְעֹה only for pr-ꜥꜣ 'the Great House' [cognate]; nsw = מֶלֶךְ, ḥm=f = הוֹד מַלְכוּתוֹ"),
    (W + alt("חרטם", "חרטמים", "החרטם", "החרטמים", "חרטמי") + E, r"ḥr,j-tp|ḥry-tp|ḥr\(,j\)-tp|ḥrj-tp", "חַרְטֹם only for ḥry-tp [cognate: loanword, Gen 41:8, Ex 7:11]"),
    (W + alt("שש", "השש", "בשש") + E, r"\bšš\b|gmgm|šs\b|šs,w|\bšsr|\bsšr|šsꜣ|(?<![\w,.])1?6(?![\w,.])|\bsjs\b|sjsw", "שֵׁשׁ 'linen' only for šs [cognate] (always vocalized: 'six'); the number six licensed by `6` / sjs (Round 10 run 3)"),
    (W + alt("קסת", "הקסת") + E, r"gstj|gst", "קֶסֶת only for gstj 'the scribe's palette' [cognate: loanword, Ezek 9:2]"),
    (W + alt("טבעת", "הטבעת", "טבעות", "טבעתו") + E, r"ḏbꜥ,t|ḏbꜥ\.t|ḏbꜥt|ḫtm|pḥ,wyt|pḥ,yt|pḥ,tj|tla61520", "טַבַּעַת only for ḏbꜥ.t 'seal' [cognate: loanword, Gen 41:42]; ḏbꜥ 'finger' = אֶצְבַּע"),
    (W + alt("חותם", "החותם", "חתם", "חתום", "חתומה", "נחתם", "חותמו") + E, r"ḫtm|ḫtm,w|ḫtm\.t|tla121690|\bḥtm", "the root חתם only for ḫtm 'seal' [cognate: loanword, Gen 38:18]"),
    (W + alt("שיטה", "שיטים", "עצי שיטים") + E, r"šnḏ|šnḏ,t|šnd,t|tla156510\b", "שִׁטָּה only for šnḏ.t 'acacia' [cognate: loanword, Ex 25:5]"),
    (W + alt("קוף", "קופים", "הקוף", "הקופים") + E, r"\bgf\b|gjf|gfj|gfn|gwf|gꜣf|gfw|ꜥnꜥn", "קוֹף only for gf [cognate: loanword, 1 Kgs 10:22]; the baboon jꜥnꜥ = בַּבּוּן"),
    (W + alt("כתם", "הכתם", "כתמים") + E, r"ktm|kꜣ~tj~mt", "כֶּתֶם 'fine gold' only for ktm.t [cognate: loanword, Job 28:16, Lam 4:1] (AM 18.12)"),
    (W + alt("שושן", "השושן", "שושנים", "שושנה", "השושנה", "שושנת", "שושני") + E, r"zšn|sšn|zššn|sššn|s~jrʾ~pw|tla139370\b", "שׁוֹשָׁן / שׁוֹשַׁנָּה only for zšn 'lotus' [cognate: loanword, Song 2:1–2, 1 Kgs 7:19] (NU5)"),
    (W + alt("הין", "ההין", "הינים") + E, r"hnw|hn,w|hjn|hꜣn|hj~nw|\bhn\b|tla98500", "הִין only for hnw 'the hin measure' [cognate: Egyptian loanword, Ex 29:40] (Round 10 run 3)"),
    (W + alt("זרת", "הזרת", "בזרת") + E, None, "זֶרֶת never: ḏr.t 'hand' = יָד"),
    # --- other corpora's reservations, carried over for safety ---
    (W + alt("צדק", "צדיק", "צדקה", "הצדיק", "הצדק", "צדקתו", "צדיקים") + E, None, "צֶדֶק / צַדִּיק never: mꜣꜥ.t = אֱמֶת, mꜣꜥ-ḫrw = אֲמִתִּי־קוֹל (renderings §4.1)"),
    (W + alt("משפט", "המשפט", "משפטו", "משפטי", "משפטים", "משפטך") + E, None, "מִשְׁפָּט never: qnb.t = בֵּית־דִּין, wpi̯ = שָׁפַט? (renderings §4.1)"),
    (W + alt("ברית", "הברית", "בריתי", "בריתו") + E, None, "בְּרִית never"),
    (W + alt("עולם", "עולמים", "לעולם", "העולם") + E, None, "עוֹלָם never: nḥḥ = נֶצַח, ḏ.t = עַד (the cross-corpus rule; Prov 22:28 `גְּבוּל עוֹלָם` in the apparatus)"),
    # --- the tales and BD 125 (renderings §11; Round 5 run 6): scoped to TALES (the 4th element) ---
    # Gen 39 (the Two Brothers): the words of Joseph and Potiphar's wife only for their Egyptian counterparts
    (W + alt("שכב", "שכבה", "שכבי", "שכבו", "ישכב", "תשכב", "נשכב", "אשכב", "לשכב", "שוכב", "שוכבת", "שכבנו", "שכבתי", "משכב", "משכבה", "משכבו") + E,
     r"sḏr|tla150740\b|tla84220\b|nmꜥ|nk\b|nk\.|nk=|nkk|nkj|nki̯|ẖdr|ḫdr|wnm-ẖdr|sḏr\.t", "the root שכב only for sḏr 'lie, sleep' / nk 'copulate' [equivalent Gen 39:7, 12, 14 `שִׁכְבָה עִמִּי`]", TALES),
    (W + alt("בגד", "בגדו", "בגדים", "בגדיו", "הבגד", "הבגדים", "בגדי", "בגדה", "בגדיה") + E,
     r"\bsdb\b|\bmss|wnḫ|jd~?gꜣ|j~dgꜣ|bhꜣ|bh\[ꜣ\]n|ḥbs|dꜣj|mnḫ|šs\b|šsr|ḥꜣ,tj|sḏꜣ|dꜣjw|jfd|sšd|ḥbs\.w", "בֶּגֶד only for a garment word (ḥbs, dꜣjw, mnḫ.t …) [Gen 39:12–18: the garment left in her hand]", TALES),
    (W + alt("צחק", "לצחק", "צחוק", "מצחק", "צחקה", "צחקו", "ויצחק", "יצחק", "ותצחק") + E, r"sbṯ|zbṯ|sbt|tla132270\b|sbjꜣ", "the root צחק only for sbṯ 'laugh' (Gen 39:14, 17 `לְצַחֶק בָּנוּ`; Gen 18:12–15)", TALES),
    (W + r"(?:[אתינ]?" + alt("מאן", "מאנו", "סרב", "סרבו", "סרבי") + "|" + alt("מיאן", "מאנה", "מסרב", "מסרבת", "מסרבים", "סירב", "סירבה", "סירבו", "סירבתי", "מיאנה", "מיאנו") + ")" + E, r"mꜣnw|Mꜣnw|tla67160", "the refusal verbs never (Gen 39:8 `וַיְמָאֵן`): render the Egyptian by its own sense", TALES),
    (W + alt("חרה", "ויחר", "יחר", "חרון", "חרי", "חרונו", "חרתה") + E, r"ḥry-p", "the root חרה never (Gen 39:19 `וַיִּחַר אַפּוֹ`): the Egyptian anger words by their own sense (the leopard simile literal)", TALES),
    (W + alt("סהר", "הסהר", "בסהר") + E, None, "`בֵּית הַסֹּהַר` never (Gen 39:20)", TALES),
    (W + alt("עברי", "העברי", "עבריה", "עברים", "העברים", "עבריות") + E, None, "עִבְרִי never", TALES),
    # Ex 14 (Westcar's parted lake)
    (W + alt("בקע", "ויבקע", "נבקע", "נבקעו", "ויבקעו", "בוקע", "בקעה", "בקעו", "מבוקע") + E, None, "the root בקע never (Ex 14:16, 21): Westcar's verb by its own sense", TALES),
    (W + alt("חומה", "חומות", "החומה", "כחומה") + E, r"jnb|sbt[y]?|sbtj|jnb\.w", "חוֹמָה only for jnb / sbtj 'wall' (Ex 14:22, 29 `וְהַמַּיִם לָהֶם חֹמָה`)", TALES),
    (W + alt("נד", "כנד", "כמו נד") + E, None, "נֵד never (Ex 15:8, Ps 78:13)", TALES),
    (W + alt("יבשה", "היבשה", "ביבשה", "חרבה", "החרבה", "בחרבה", "יבשת") + E, r"šwi̯|šwj|šw\.w|šw\.yt|šwy|wšr|ḥḏi̯|ḥḏ\.w|ḥḏ\b", "יַבָּשָׁה / חָרָבָה only for šwi̯ 'dry' / wšr 'dry up' (Ex 14:21–22 `לֶחָרָבָה`, `בַּיַּבָּשָׁה`)", TALES),
    (W + alt("גזר", "גזרים", "לגזרים") + E, None, "the root גזר never in a tale (Ps 136:13 `לְגֹזֵר יַם סוּף לִגְזָרִים`)", TALES),
    # Deut 26:13–14, the Decalogue, Ps 15, Ps 24 (BD 125)
    (W + alt("רצח", "רצחתי", "תרצח", "ירצח", "רוצח", "רצחו") + E, None, "the root רצח never (Ex 20:13): smꜣ = הָרַג", TALES),
    (W + alt("נאף", "ניאף", "ניאפתי", "תנאף", "נואף", "נואפת", "נאפה", "ניאפה") + E, None, "the root נאף never (Ex 20:14): nk ḥm.t z = שָׁכַב עִם אֵשֶׁת אִישׁ (by sense)", TALES),
    (W + alt("חמד", "חמדתי", "תחמד", "חומד", "חמדה", "יחמד") + E, None, "the root חמד never (Ex 20:17)", TALES),
    (W + alt("נקי", "נקיה", "נקיים", "נקיתי", "ונקי", "נקיון", "ניקיון") + E, None, "נָקִי never (Ps 24:4 `נְקִי כַפַּיִם`; the wisdom corpus's reservation): wꜥb = טָהוֹר", TALES),
    (W + alt("בר", "ובר") + r"\s+" + alt("לבב", "לב") + E, None, "`בַּר לֵבָב` never (Ps 24:4)", TALES),
    (W + alt("נשך", "בנשך", "הנשך", "תרבית") + E, r"tla62220|pzḥ|p\{n\}⟨z⟩ḥ|psḥ", "נֶשֶׁךְ / תַּרְבִּית never (Ps 15:5; Lev 25:36–37); the verb `נָשַׁךְ` 'bite' licensed by pzḥ (Round 8 run 1)", TALES),
    (W + alt("אוני", "באוני") + E, None, "`בְאֹנִי` never (Deut 26:14)", TALES),
    (W + alt("בער", "ביער", "בערתי", "ביערתי", "תבער", "יבער", "בוער", "בוערת", "בערה", "הבערה") + E, None, "the root בער never (Deut 26:13–14 `בִּעַרְתִּי`): the fire / removal verbs by their own sense", TALES),
    # Deut 8:8 (Sinuhe's land of Yaa): the seven species only for their Egyptian words
    (W + alt("תאנה", "תאנים", "התאנים", "תאנתו", "תאני") + E, r"dꜣb|dꜣb\.w|nḥ,t|nh,t|tla177710", "תְּאֵנָה only for dꜣb 'fig' [equivalent Deut 8:8]", TALES),
    (W + alt("גפן", "הגפן", "גפנים", "ענבים", "הענבים", "ענב", "ענבי") + E, r"jꜣrr|jꜣrr,t|jrp|jꜣ~jr|ꜥn~bw", "גֶּפֶן / עֲנָבִים only for jꜣrr.t 'grapes, vine' [equivalent Deut 8:8]", TALES),
    (W + alt("דבש", "הדבש", "דבשה", "דבשו") + E, r"bj,t|bj\.t|bj\b|bjt|by,t|tla54210", "דְּבַשׁ only for bj.t 'honey' [equivalent Deut 8:8; Ex 3:8]", TALES),
    (W + alt("זית", "זיתים", "הזית", "הזיתים", "זיתי") + E, r"ḏd,t|ḏd\.t|ḏdt|bꜣq|bꜣq,t|\bbq\b|bq,t", "זַיִת only for ḏd.t / bꜣq 'olive' [equivalent Deut 8:8]", TALES),
    (r"(?<![א-ת])ו?" + alt("זבת", "זבה") + E, None, "`זָבַת חָלָב וּדְבָשׁ` never (Ex 3:8)", TALES),
    # the serpent (the dossier rule: `נָחָשׁ` the comparison word for every culture's serpent)
    # the Pyramid Texts of Unas (renderings §13.5; Round 8 run 1): the ladder of Gen 28:12 only for mꜣq.t; the
    # seraphim / the bronze serpent never; the angels never (the netherworld corpus's reservation)
    (W + alt("נתר", "הנתר", "בנתר") + E, r"\bntr\b|nṯr,j|nṯr\(,j\)|nṯrj|tla90510", "נֶתֶר only for nṯr.j 'natron' [cognate: loanword, Jer 2:22]; the whole corpus since the 2026-11-15 harmonization (bd = בֹּרִית, ḥzmn = נתרון)"),
    (W + alt("סולם", "הסולם", "סולמות", "בסולם", "סולמו") + E, r"mꜣq,t|mꜣq\.t|mꜣqt|tla67390", "סֻלָּם only for mꜣq.t 'ladder' [equivalent Gen 28:12]", UNAS),
    # --- the Instructions (renderings §14; Round 9 run 4): Proverbs', Qohelet's and the prophets' own words ---
    (W + alt("זר", "זרה", "זרים", "זרות", "הזר", "הזרה", "הזרים", "מזרה") + E, r"mꜣḥ|ḫpp", "זָר / זָרָה never (Prov 2:16, 5:3, 7:5 `אִשָּׁה זָרָה`): ḏrḏr = `נָכְרִי` (corpus), rwtj = `חוּץ` (§14.3)", WISE),
    (W + alt("אויל", "האויל", "אוילים", "אוולת", "סכל", "הסכל", "סכלות") + E, None, "Proverbs' and Qohelet's other fools never: ḫm = `בּוּר`; wḫꜣ = `כְּסִיל` (the corpus's §5.2 licence, AM) (§14.3)", WISE),
    (W + alt("חכם", "החכם", "חכמים", "החכמים", "חכמה", "החכמה", "חכמתו", "חכמתך", "חכמי", "חוכמה", "החוכמה", "חוכמתו", "חוכמתך", "התחכם") + E, r"sꜣꜣ|sjꜣ|\bsꜣ\b|tla126220|tla126160|tla126230|šsꜣ", "חָכָם / חָכְמָה only for sꜣꜣ / šsꜣ 'wise, skilled' [equivalent Prov passim] (rḫ = `יָדַע`, rḫ-ḫ.t = `יוֹדֵעַ־דָּבָר`) (§14.3)", WISE),
    (W + alt("הבל", "ההבל", "הבלים", "הבלי", "הבלו") + E, None, "הֶבֶל never (Qoh 1:2) (§14.3)", WISE),
    (W + alt("חדש", "חדשה", "חדשים", "חדשות", "החדש", "החדשה", "החדשים", "החדשות", "מחודש", "מחודשים", "התחדש", "חידש") + E, r"mꜣw|mꜣ,w|mꜣ\.w|tla550136|tla66150|tla66940|tla66830|tla66820|tla95000|\bꜣbd", "חָדָשׁ only for mꜣw 'new' (Qoh 1:9–10 `אֵין כָּל חָדָשׁ`: Khakheperreseneb's 'new words') (§14.3)", WISE),
    (W + alt("נבא", "ניבא", "נביא", "הנביא", "נביאים", "נבואה", "הנבואה", "נבואת", "התנבא", "יתנבא", "מתנבא", "נבואתו", "ניבאו", "נבאו", "ניבאתי", "התנבאו", "מתנבאים", "הנביאים", "נבואות") + E, r"jni̯ =n\b", "the root נבא never (no Egyptian prophet: sr 'foretell' = `הִגִּיד מֵרֹאשׁ`, ẖry-ḥb = `הַכֹּהֵן־הַקּוֹרֵא`) (§14.3)", WISE),
    (W + alt("משיח", "המשיח", "משיחו", "ישועה", "הישועה", "מושיע", "המושיע", "הושיע", "יושיע", "ישע", "תשועה") + E, None, "משיח and the root ישע never (Neferti's saviour king: nḥm = `הִצִּיל`, ḏꜣ = `חִלֵּץ`) (§14.3)", WISE),
    (W + alt("חזון", "החזון", "חזיון", "חזה", "חוזה", "החוזה", "חזו") + E, r"mꜣꜣ|mꜣ\.w|tla66270|ptr|gmḥ|dgi̯|nwꜣ|tla159290", "the root חזה only for a seeing verb (mꜣꜣ, ptr, gmḥ, dgi̯) (§14.3)", WISE),
    # --- the discourses and the letters (renderings §15.5; Round 10 run 3): Lamentations', Qohelet's and Exodus's own words ---
    (W + alt("איכה", "ואיכה") + E, None, "אֵיכָה never (Lam 1:1; the laments' reservation): the Egyptian lament words by their own sense (§15.5)", DISC | LETTERS),
    (r"(?<![א-ת])" + alt("תחת השמש", "תחת השמים") + E, None, "`תַּחַת הַשֶּׁמֶשׁ` never (Qoh 1:3): the Egyptian phrase by its own words (§15.5)", DISC | LETTERS),
    (W + alt("מכות", "המכות", "מכותיו", "נגף", "הנגף") + E, None, "מַכָּה / נֶגֶף never (the plagues of Ex 7–12, Ipuwer's famous false parallel: §15.5); the Egyptian disaster words by their own sense", DISC | LETTERS),
    (W + alt("צפרדע", "צפרדעים", "ערוב", "הערוב", "שחין", "השחין") + E, None, "the plague names never in a discourse line (Ex 8–10): §15.5", DISC),
    # --- pBremner-Rhind, Piye, the letters (renderings §16.6; Round 11 run 3) ---
    (W + alt("ארור", "ארורה", "ארורים", "גחון", "גחונך", "גחונו", "בריח", "עקלתון", "רהב") + E, None, "Gen 3:14's curse and the sea-dragon's epithets (Isa 27:1, 51:9) never (§16.6)", BREM),
    (W + alt("קינה", "קינות", "הקינה", "דודי", "דודך", "דודה", "דוד", "רעיה", "רעייתי", "רעייתך") + E, None, "Lamentations' and the Song of Songs' own words never: ḥw.t (a stanza) = `בַּיִת`, sn = `אָח` (§16.6)", RUN11),
    (W + alt("ערל", "ערלים", "הערלים", "ערלה") + E, r"ꜥmꜥ", "עָרֵל only for ꜥmꜥ (Piye 150: §16.6)", RUN11),
    # --- the love songs, the harpers, Chester Beatty IV, the Aten (renderings §17.5; Round 12 run 4) ---
    (W + alt("דוד", "דודי", "דודך", "דודה", "דודו", "דודים", "דודיך", "דודיי", "רעיה", "רעייה", "רעייתי", "רעיתי", "רעייתך", "רעייתו", "כרם", "כרמי", "כרמים", "סמדר", "נרד", "קינמון", "קנמון", "כרכום", "נופת", "השבעתי", "קינה", "קינות") + E, None, "the Song of Songs' own words never: sn / sn.t = `אָח` / `אָחוֹת`, mry.t = `אֲהוּבָה` (§17.5)", RUN12),
    (r"(?<![א-ת])(?:אחותי כלה|חולת אהבה|קול התור|מלכת השמים|מלכת השמיים|גן נעול|נעים זמירות)" + E, None, "a phrase of the Song of Songs / Jeremiah never (§17.5)", RUN12),
    (W + alt("דודאים", "הדודאים", "דודאי", "דודאיה", "דודא") + E, r"rrm,t|rrm\.t|rmr,t|tla95400", "דּוּדָאִים only for rrm.t 'mandrake' [equivalent Song 7:14, Gen 30:14]", RUN12),
    (W + alt("צבי", "הצבי", "צביה", "צבייה", "צבאים", "הצבאים") + E, r"gꜣḥs|gḥs|gsꜣ", "צְבִי only for gꜣḥs 'gazelle' [equivalent Song 2:9, 17]", LOVE),
    (W + alt("מור", "המור") + E, r"ꜥnt,jw|ꜥntjw|ꜥnt\(,\)jw|ꜥntj|tla39010|zꜣw", "מוֹר only for ꜥntjw 'myrrh' [equivalent Song 1:13, 5:5]", RUN12),
    (W + alt("גן", "הגן", "גני", "גנו", "גנים", "גינה", "גנן", "גננים", "גנניי", "הגנן") + E, r"kꜣm|kꜣn|ḥsp|ꜥ,t-n,t-ḫt|ꜥ,t-\S*ḫt|ḫnt\S*-š|ḫwi̯|mki̯|tla115110|tla77020|tla181280|tla34660", "גַּן only for a garden word (kꜣm …) [Song 4:12–5:1]; `הֵגֵן` 'protected' licensed by ḫwi̯ / mki̯", LOVE),
    (W + alt("יונה", "היונה", "יונתי", "יונים", "תור", "התור", "תורים") + E, r"mnw,t|mnj,t|tla70670", "יוֹנָה only for mnw.t, `תּוֹר` never (Song 2:12, 14): mn.t = `סנונית`", LOVE),
    (W + alt("תפוח", "תפוחים", "התפוח", "לבנון", "הלבנון") + E, r"dpḥ|ḏpḥ|rmnn", "תַּפּוּחַ only for dpḥ, לְבָנוֹן only for rmnn (Song 2:3, 4:8)", RUN12),
    (W + alt("שיר", "שירים", "השיר", "השירים", "שירי", "שיריו", "שירייך", "שירה", "השירה", "שירת", "שירך", "שיריך") + E, r"\bḥs|šmꜥ|ḥsi̯|ḥsj|tla109[34]\d0|\bṯs", "שִׁיר only for ḥs 'sing, song' / šmꜥ (the everyday voices' reservation; Song 1:1)", RUN12),
    (r"(?<![א-ת])(?:מה רבו|אין עוד|ואין עוד|ברכי נפשי|עוטה אור)" + E, None, "Ps 104's and Deut 4:35's own phrases never (§17.5): `כמה רבים`, `אין אחר חוץ ממנו`", RUN12),
    (W + alt("מעשיך", "מעשייך", "כפיר", "כפירים", "הכפירים", "הללויה", "אמן", "מלבדך", "מלבדו", "מבלעדיך", "מבלעדי", "בלעדיך", "בלעדיו", "זולתך", "זולתו", "זולתי", "בלתך") + E, None, "Ps 104's and Isa 45:5's own words never (§17.5): jri̯.y=k `אשר אתה עושה`, mꜣj `אריה`, tjw `הֵן`, ḥr-ḫw=f `חוץ ממנו`", ATEN | {"CB1"}),
    (W + alt("קדוש", "הקדוש", "קדושה", "הקדושה", "קדושים", "הקדושים") + E, r"ḏsr|\bnṯr,j|\bntr,j|\bntrj|nṯrj", "קָדוֹשׁ only for ḏsr 'holy' (and nṯr.j 'divine' where the translator chose it) (§17.5)", RUN12),
    (W + alt("עמל", "עמלו", "עמלי", "עמלם", "יתרון") + E, None, "Qohelet's עָמָל / יִתְרוֹן never (Qoh 1:3) (§17.5)", HARP | {"CB2"}),
    (W + alt("איכה", "ואיכה") + E + r"|(?<![א-ת])(?:תחת השמש|תחת השמים|רעות רוח)" + E, None, "אֵיכָה, `תַּחַת הַשֶּׁמֶשׁ`, `רְעוּת רוּחַ` never (§17.5)", RUN12),
    # --- the Late Egyptian tales, Wenamun, Kadesh, Hori (renderings §18.4; Round 13 run 5) ---
    (W + alt("מרכבה", "המרכבה", "מרכבות", "המרכבות", "מרכבת", "מרכבתך", "מרכבתו", "מרכבתי", "מרכבותיו", "מרכבותיהם") + E, r"mꜥ~jrʾ~kꜣ|m~r~k~b|wr~?\]?~?jrʾ~y,t", "מֶרְכָּבָה only for mrkbt (and wrry.t) 'chariot' [cognate: a Semitic loanword in Egyptian]; ḥtr = `צֶמֶד`, the chariotry = `חֵיל־הָרֶכֶב`", RUN13),
    (W + alt("שריון", "השריון", "שריונו", "שריוני", "שריונים", "שריונות", "שריונך") + E, r"ṯ~r~y|ṯꜣ~r~y|ṯ~\[?r", "שִׁרְיוֹן only for ṯryn 'coat of mail' [cognate: loanword, 1 Sam 17:5]", RUN13),
    (W + alt("מועד", "המועד", "מועדו", "מועדים") + E, r"mw~ꜥdw", "מוֹעֵד only for mwꜥdw 'assembly' (2,71) [cognate: loanword, Num 16:2]", {"WN1", "WN2"}),
    (r"(?<![א-ת])ו?(?:כשה|שה|שב|של|מה|[בלכה])?" + alt("ים", "הים") + E, r"y~mꜥ|yw~mꜥ|\bym\b", "יָם only for y~mꜥ [cognate: loanword]; wꜣḏ-wr = `הַיָּרֹק־הַגָּדוֹל`", RUN13),
    (W + alt("מהיר", "המהיר", "מהירים", "המהירים", "מהירי") + E, r"mꜥ~hꜣ~j", "מָהִיר only for mꜥhꜣjr 'the Maher' [cognate?]; quick (ꜣs, ḥnw) = `מְמַהֵר`, `זָרִיז`", RUN13),
    (W + alt("קמח", "הקמח") + E, r"kꜣ~mꜥ~ḥ|tla850683\b|nḏ,tj", "קֶמַח only for kꜣmꜥḥw [cognate: loanword]", RUN13),
    (r"(?<![א-ת])(?:איש מלחמה|סוס ורוכבו|סוסו ורוכבו|רמה בים|אלי אלי|למה עזבתני|סוסי פרעה|מרכבות פרעה|מרכבת פרעה)" + E, None, "Exod 14–15's and Ps 22's own phrases never (§18.4)", RUN13),
    (W + alt("מלאך", "מלאכים", "המלאך", "המלאכים", "מלאכי", "מלאכיו") + E, None, "מַלְאָךְ never: jpw.tj = `שָׁלִיחַ` (§18.4)", RUN13),
    (W + alt("שרף", "שרפים", "השרף", "השרפים", "שרפי") + E, None, "שָׂרָף never (Num 21:6–8, Isa 6:2, 14:29, 30:6): the serpent words by their own sense", UNAS),
    (W + alt("מלאך", "מלאכים", "המלאך", "המלאכים", "מלאכי", "מלאכיו") + E, None, "מַלְאָךְ never (Gen 28:12; the netherworld corpus's reservation): wpw.tj = שָׁלִיחַ", UNAS),
    (W + alt("נחש", "נחשים", "הנחש", "הנחשים", "נחשי", "נחשה") + E, r"ḥfꜣ|ḥfꜣw|ḥfꜣ,w|ḥfy|ḥfj|ꜥꜣpp|ḏdf|nḥꜣ|nꜣw|ꜥpp|sꜣ-tꜣ|zꜣ-tꜣ|ḏd\b|ḏd,t|ꜥrꜥr|tla104390", "נָחָשׁ only for a serpent word (ḥfꜣw …) [equivalent Gen 3:1, Ex 7:9–12]", TALES),
    # --- papyrus Ebers (Round 14 run 1, §19.5): Leviticus 13–15's and the Torah's own words for sickness, and every modern
    # diagnosis: never; an Egyptian illness is translated where its name is transparent, transcribed where it is not ---
    (W + alt("צרעת", "מצורע", "מצורעת", "נגע", "הנגע", "נגעים", "שאת", "ספחת", "מספחת", "בהרת", "שחין", "מכוה", "מכווה", "נתק", "בוהק", "זוב", "זב", "זבה", "נידה",
              "נדה", "קרחת", "גבחת", "צרבת", "ילפת", "גרב", "יבלת", "מרוח אשך") + E, None, "Leviticus 13–15, 21's words of impurity never (§19.5): the note compares", EBERS),
    (W + alt("טמא", "טמאה", "טומאה", "טמאים", "טהרה") + E, r"ꜥmꜥm|ꜥb\b|ꜥb,w", "טמא only for ꜥmꜥm (Piye's word) and ꜥb.w (§16.6, §19.5)", EBERS),
    (W + alt("שחפת", "קדחת", "דלקת", "חרחור", "שדפון", "שידפון", "ירקון", "עפולים", "טחורים", "אבעבועות", "דבר כבד", "מגפה", "מכה", "מכות") + E, None,
     "the sicknesses of Deut 28 and the plagues never (§19.5)", EBERS),
    (W + alt("סרטן", "סוכרת", "סכרת", "אסתמה", "זיהום", "חיידק", "חיידקים", "גלאוקומה", "ברקית", "קטרקט", "ירוד", "כיב", "אקזמה", "שיגרון", "דיזנטריה", "בילהרציה", "גרענת",
              "טרכומה", "התקף לב", "שבץ", "אבחנה", "אבחון", "תסמין", "תסמינים", "סימפטום", "גנגרנה", "נמק", "דיכאון", "וירוס", "אנטיביוטיקה") + E, None,
     "no modern diagnosis or medical term in a line (§19.5)", EBERS),
    (W + alt("ארור", "ארורה", "מארה", "קללה", "כפר", "כיפר", "כפרה") + E, None, "the Torah's curse and atonement never (§19.5)", EBERS),
]

V = NIQ
RW = rf"(?<![{V}א-ת])[ובלמהכש]?"
RE_ = rf"(?![{V}א-ת])"
# (regex on the RAW line; condition regex on the licence text: if it matches, the unvocalized string is an error;
# None = always), why. Renderings §5.3 "Always vocalized".
TRAPS = [
    (RW + r"(?:בטל|טל)" + RE_, r"jꜣd,t", "the dew must be vocalized בַּטַּל / טַל ('null': §19.5)", EBERS),
    (RW + r"(?:חלב)" + RE_, r"^(?!.*(?:jrt,t|smj)).*\bꜥ[dḏ]\b", "fat ꜥd must be vocalized חֵלֶב ('milk': §19.5)", EBERS),
    (RW + r"(?:שכר|השכר)" + RE_, r"ḥnq,t", "beer must be vocalized שֵׁכָר ('wages': §19.5)", EBERS),
    (RW + r"(?:שיבה|השיבה)" + RE_, r"skm", "greying must be vocalized שֵׂיבָה ('return': §19.5)", EBERS),
    (RW + r"(?:לכחול|כחול)" + RE_, r"sdm", "painting the eyes: לִכְחֹל ('to the blue': §19.5)", EBERS),
    # what the reviewers and the last readers of Ebers heard wrongly (§19.6 items 4–10), each in the bare form
    (RW + r"(?:בריאות)" + RE_, r"zmꜣ", "the lungs must be vocalized רֵיאוֹת (ברֵיאוֹת: 'health')", EBERS),
    (rf"(?<![{V}א-ת])[בכ]?מי (?!ש)", r"\bmw\b", "water before a noun must be vocalized מֵי ('who')", EBERS),
    (rf"(?<![{V}א-ת])(?:בדוק|מימי|הותר|הותרת)" + RE_, r"šs-mꜣꜥ|nḏꜣḏꜣ|wḥꜥ", "vocalize בָּדוּק, מֵימִי, הוּתַּר ('check!', 'since', 'was permitted')", EBERS),
    (RW + r"(?:השד|שד)" + RE_, r"mnḏ|mnd", "the breast must be vocalized שַׁד ('demon')", EBERS),
    (RW + r"(?:עובר)" + RE_, r"wn,?\.?w", "the foetus must be vocalized עוּבָּר ('passer-by')", EBERS),
    (rf"(?<![{V}א-ת])(?:על פי־|לפי־הלב|חולי ה)", None, "heard as 'according to' / 'the patients of': מעל פי־, חֳלִי", EBERS),
    (RW + r"(?:מידי|אוכל־הדם|האוכל|ביצה|הביצה|אנסת|שוק|השוק|דוד|הגדה|כעור|הלשד|עוקץ)" + RE_, None,
     "always vocalized in Ebers: מִידֵי, אוֹכֵל־הדם, הָאוֹכֵל, בִּיצָּה, אִנְסֶת, שׁוֹק, דּוּד, הַגָּדָה, כְּעוֹר, הַלְּשַׁד, עוֹקֵץ", EBERS),
    (RW + r"(?:התקשר|התקשרה|לברך|לבלילה|חמימות|הונעם|יונעם|שיונעם|החוזים|עישון|העוקצן|חקור|המהווה|להוות|נהדרת|החיאת|נוהל|הנוהל|מדרבנים)" + RE_, None,
     "heard as something else in Ebers ('phoned', 'to bless', 'for the night' …): §19.6", EBERS),
    (rf"(?<![{V}א-ת])(?:[ובלמהכש][{V}]*)?(?:דֶּגֶם|מוּת|חֶרוּת|חֶנוּת|כָּאכָּא|עָרֶק|עץ־אִימָא)(?![{V}א-ת־])", None, "a transcription heard as a Hebrew word: §19.6 item 5", EBERS),
    (RW + r"(?:נבל)" + RE_, r"\bbn,t\b|bn,\(t\)|tla54650", "the harp bn.t must be vocalized נֵבֶל ('scoundrel', 'withered': §17.7)"),
    (RW + r"(?:שר)" + RE_, r"\bḥs\b|\bḥsi̯|\bḥsj|tla109390|tla109430", "'sings' (ḥs) / 'official' (sr): vocalize שָׁר / שַׂר (§17.3)", RUN12),
    (RW + r"(?:חתי)" + RE_, r"ḫt\b|ḫt\]|ḫtꜣ", "Hatti must be vocalized חַתִּי (§18.2)", RUN13),
    (RW + r"(?:מהיר|קדש|גבל|חורי|צר)" + RE_, r"mꜥ~hꜣ~j|qdš|kpw~nꜣ|kꜣ\)?pw~|ḥr,j-ḏi|\bḫr\b|ḫr,w|ḫr\.pl", "always vocalized in this run: מָהִיר, קָדֵשׁ, גְּבַל, חוֹרִי, צַר (§18.2–§18.3)", RUN13),
    (RW + r"(?:אתון)" + RE_, r"jtn", "the Aten is אָטוֹן: `אתון` reads 'she-ass' (§3.1, §17.2)"),
    (RW + r"(?:כלה|הכלה)" + RE_, None, "in a love song `כלה` must be vocalized ('bride' / 'ended': §17.5)", LOVE),
    (RW + r"(?:היו)" + RE_, r"tla97860|\bhjw\b", "the serpent Hiu must be vocalized הִיוּ ('were')"),
    (RW + r"(?:אונס)" + RE_, r"wnjs", "Unas is אונאס (plene, with א): `אונס` reads 'rape' (renderings §13.2)"),
    (RW + r"(?:אני)" + RE_, r"J~ni|Jnj\b|Jnjj|J~nj", "the scribe Any must be vocalized אָנִי ('I'); in a line that names him, vocalize the pronoun אֲנִי (§14.2)", INSTR),
    (RW + r"(?:רע|הרע|רעי|רעך|רעו|רעהו|רעים|רעיו|לרע)" + RE_, r"ḫnms|ḫnmš|ḫnms,w|ḫnms\.w|tla118260|tla41190|tla853897", "the friend ḫnms must be vocalized רֵעַ / רֵעִים ('evil', Re) (§14.3)", WISE),
    (RW + r"(?:רע|הרע)" + RE_, r"\brꜥ\b|rꜥw|\bRꜥ", "Re is רַא (renderings §3): an unvocalized רע where the source has Rꜥ is a trap ('evil')"),
    (RW + r"(?:פתח)" + RE_, r"ptḥ|pth", "Ptah must be vocalized פְּתָח ('open')"),
    (RW + r"(?:גב)" + RE_, r"gb\b|gbb", "Geb must be vocalized גֶּבּ ('back')"),
    (RW + r"(?:מין)" + RE_, r"mnw\b|mnw\{tj\}|mnw", "Min must be vocalized מִין ('kind', Gen 1:21 `לְמִינֵהוּ`)"),
    (RW + r"(?:חם|החם)" + RE_, r"šmm", "the hot man must be vocalized הַחַם (Ham, Gen 9:18; Ps 105:23 `בְּאֶרֶץ חָם`)"),
    (RW + r"(?:אלים|אלי|אלה|אלת|אלתו|אלתי)" + RE_, r"(?<![-\w])nṯr", "'gods' / 'god of' / 'goddess' must be vocalized אֵלִים / אֵלֵי / אֵלָה / אֵלַת"),
    (RW + r"(?:און)" + RE_, r"jwnw|jwn,w|ꜣwnw", "Heliopolis must be vocalized אוֹן ('strength', 'iniquity')"),
    (RW + r"(?:מף|נף)" + RE_, r"mn-nfr|ḥw,t-kꜣ-ptḥ|jnb-ḥḏ|jnb.w-ḥḏ", "Memphis must be vocalized מֹף"),
    (RW + r"(?:בא)" + RE_, r"\bbꜣ\b(?!,|-nb)|bꜣ=|bꜣ\.", "the ba must be vocalized בָּא ('came')"),
    (RW + r"(?:כא)" + RE_, r"\bkꜣ\b|kꜣ=|kꜣ\.", "the ka must be vocalized כָּא"),
    (RW + r"(?:נון)" + RE_, r"nwn|nw,w|nnw", "Nun must be vocalized נוּן (the primeval water; Joshua's father)"),
    (RW + r"(?:נות)" + RE_, r"nw,t|nwt", "Nut must be vocalized נוּת"),
    (RW + r"(?:שו)" + RE_, r"šw\b|šw\.|šw=", "Shu must be vocalized שׁוּ"),
    (RW + r"(?:סת)" + RE_, r"stš|sth|swtḫ", "Seth must be vocalized סֵת (never שֵׁת)"),
    (RW + r"(?:שי|שאי)" + RE_, r"šꜣy", "Shai (Fate) must be vocalized שַׁאי ('gift')"),
    (RW + r"(?:מאת)" + RE_, r"mꜣꜥ,t|mꜣꜥt", "the goddess Maat must be vocalized מַאַת ('from', 'by')"),
    (RW + r"(?:שש)" + RE_, r"šs\b", "linen must be vocalized שֵׁשׁ ('six')"),
]

# (regex on the bracket-free source line, regex the bracket-free unvocalized Hebrew must match, what)
FORMULAS = [
    (r"^ḥw,t mḥ-1?\d\.t$|^ḥw,t mḥ-2\d\.t$|^ḥw,t mḥ-30\.t$|ḥw,t tp\.t", r"(?:^|\s)הבית ה", "ḥw.t mḥ-N.t = `הַבַּיִת הָ…` (§6.1; the chapter heading, 'house')"),
    (r"(?:^|\s)m-jri̯(?=\s|$)", r"(?:^|\s)[ו]?אל(?: |$)", "m-jri̯ X = `אַל` + future (§6.2)"),
    (r"\bꜣḫ\b(?![,.\-]| n =).*(?<![-\w])r(?![-\w])", r"(?:^|\s)[ו]?מוטב ", "ꜣḫ X r Y (better X than Y) = `מוּטָב X מִ־Y` (§6.3)", set(UNITS) - BOOK - UNAS),
    (r"\bpꜣ šmm\b|\bpꜣyw =k šmm\b", r"(?:^|\s)[ו]?[ל]?(?:ה)?חם(?:\s|$|[,.;:])", "pꜣ šmm = `הַחַם` (§6.4)"),
    (r"\bgr mꜣꜥ\b", r"(?:ה)?שותק (?:ה)?(?:אמיתי|באמת)", "gr mꜣꜥ = `הַשּׁוֹתֵק הָאֲמִתִּי` (§6.4)"),
    (r"(?<![=\w])n ḫpr\.t\b|(?<![=\w])n ḫp\[?r\]?\.t\b", r"(?:^|\s)[ו]?טרם ", "n ḫpr.t X = `טֶרֶם נִהְיָה X` (§6.5)"),
    (r"(?:^|\s)hꜣ (?:Wnjs|Ttj|Ppy|Mrj-n-Rꜥ|N\(j\),t|Nj,t)\b", r"(?:^|\s)[ו]?הוי ", "hꜣ NN = `הוֹי` NN (renderings §13.4)", UNAS),
    (r"(?:^|\s)m n =[kṯ]\b", r"(?:^|\s)[ו]?קח(?:י)? לך", "m n=k X (the offering formula) = `קַח לְךָ` X (renderings §13.4)", UNAS),
    (r"\bḏ\(d\)-mdw\b|\bḏd-mdw\b", r"(?:^|\s)[ו]?(?:דברים לאמר|נאמר)|אמירה", "ḏd-mdw = `דְּבָרִים לֵאמֹר:` (§6.5)"),
    (r"^j \S.* pri̯ m \S+.* n \S", r"^הו .*היוצא", "BD 125: j X pri̯ m Y n sḏm=j Z = `הוֹ X, הַיּוֹצֵא מִ־Y: לֹא …` (§11.5.1)", {"BD"}),
    # --- the Book of the Dead of Nu, BD 175 (renderings §12.4; Round 6 run 2) ---
    (r"ḏd-mdw jn\b", r"דברים לאמר,? בפי", "ḏd-mdw jn X = `דְּבָרִים לֵאמֹר, בְּפִי X:` (§12.4.2)", BOOK),
    (r"(?<![\w-])mꜣꜥ-ḫrw", r"אמית\S*[־ ]?הקול|אמית\S*[־ ]קול", "mꜣꜥ-ḫrw = `אֲמִתִּי־הַקּוֹל` (§4.1, §12.4.3)", BOOK | {"MR"} | UNAS),
    (r"smꜣꜥ-ḫrw", r"(?:אימת|מאמת|יאמת|לאמת|אאמת|תאמת|מאמתים|אימתו|אימתת)\S* .*קול", "smꜣꜥ-ḫrw (X) = `אִמֵּת אֶת קוֹל X` (§12.4.3)", BOOK | UNAS),
    (r"ẖr-nṯr|ẖr,t-nṯr", r"חלקת[־ ]האל", "ẖr(.t)-nṯr = `חֶלְקַת־הָאֵל` (the 2026-10-30 harmonization; §12.4.4)", BOOK | {"MR"} | UNAS),
    (r"šs-mꜣꜥ", r"נכון באמת", "šs-mꜣꜥ (ḥḥ n zp) = `דָּבָר נָכוֹן בֶּאֱמֶת, אַלְפֵי אֲלָפִים פְּעָמִים` (BD 115; §12.4.6)", BOOK),
    (r"^(?:ky )?rʾ n tm\b", r"לחש (?:אחר )?לבלי ", "rʾ n tm X = `לַחַשׁ לִבְלִי` + infinitive (§12.4.1)", BOOK),
    (r"^ky rʾ\b", r"(?:^|\s)לחש אחר", "ky rʾ = `לַחַשׁ אַחֵר` (§12.4.1)", BOOK),
]


def fixed_lines():
    p = os.path.join(HERE, "renderings.md")
    out = {}
    if not os.path.exists(p):
        return out
    insec = False
    for l in open(p, encoding="utf-8"):
        if l.startswith("## "):
            insec = l.startswith("## 7.")
            continue
        if not insec or not l.startswith("|") or l.startswith("|---") or l.startswith("| Lines"):
            continue
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        heb = cells[2].strip("`").strip()
        for lab in re.split(r";\s*", cells[0]):
            m = re.match(r"^([A-Z]+\d*) (\S+)$", lab.strip())
            if m:
                out[(m.group(1), m.group(2))] = (cells[1].strip("`"), heb)
    return out


def lic(rx, key, lab, edges=True):
    return rx is None or re.search(rx, license_text(key, lab, edges), re.I) is not None


def check_line(key, lab, heb, body, fixed, out):
    """Run the gates on one entry; append messages to out; return the number of errors."""
    bad = 0
    plain = strip_marks(heb)
    # whole words that a gate's prefix class misreads (TB 6,3 `לברוח` "to flee", 8,7 `מרוח` "smeared"): not the gated word
    plain = re.sub(r"(?<![א-ת])[ובלכה]?(?:לברוח|מרוח|מרוחה|משקוף|המשקוף|משקופי|שמחה|שמחת|שמחתי|שמחתו|השמחה|משיט|משיטה|משיטים|המשיטים|להשיט|השיט|לוחם|לוחמים|הלוחמים|הלוחם|ללוחמים|מושבות|המושבות|במושבות|למושבות|כתיבה|הכתיבה|בכתיבה|לכתיבה|כתיבת|כתבת|למדוד|לבסוף|ולבסוף|הופרעה|הופרע|נפרעה|נפרע|מעולם|ומעולם|ממגר|ממגרים|המגר|השבת לי|מיגר|מיגרו|במעברים|מעברים)(?![א-ת])", " ", plain)   # + BD 90–91, 111; SI B70 (`שמחה` ≠ ש־מחה)
    if re.search(r"ḥmsi̯|ḥms\b|ḥmsj|ḥms\.|\btjs\b|tla177080", license_text(key, lab)):   # `לשבת` "to sit" (ḥmsj; tjs, BR1 4,11), not the root שבת (WE 3,8)
        plain = re.sub(r"(?<![א-ת])ו?לשבת(?![א-ת])", " ", plain)
    plain = re.sub(r"(?<![א-ת])[ובלמהכש]?רא־סטאו(?![א-ת])", " ", plain)
    # inflected verbs that a gate's prefix class misreads (LR2 25.2, 29.17, 29.v4; Round 10 run 3): שלח, בוא, הלך – not חתם, נבא, כתם
    plain = re.sub(r"(?<![א-ת])ו?(?:שלחתם|שלחתן|שנביא|הלכתם|הלכתן)(?![א-ת])", " ", plain)
    lt = license_text(key, lab)
    if re.search(r"snb", lt):   # `בריאה` "healthy" (snb), not the root ברא (LR1 14.v9; Round 10 run 3)
        plain = re.sub(r"(?<![א-ת])[ובלמהכש]?בריאה(?![א-ת])", " ", plain)
    if re.search(r"jwnw|jwn,w", lt):   # `האוני` "the Heliopolitan" (Jwnw), not Deut 26:14's `בְאֹנִי` (LR1 15.4)
        plain = re.sub(r"(?<![א-ת])[ובלמהכש]?אוני(?![א-ת])", " ", plain)   # Rosetau (Rʾ-sṯꜣ.w), not the root ברא (NU1 18.34)
    src = plain_src((row(key, lab) or {}).get("text", ""))
    for ent in RESERVED:
        rx, allow, why = ent[:3]
        if len(ent) > 3 and key not in ent[3]:
            continue
        if re.search(rx, plain) and not (allow and lic(allow, key, lab)):
            if "[היתר שער:" in body and re.search(r"\[היתר שער: [^\]]*" + re.escape(re.search(rx, plain).group(0).strip()), body):
                continue
            out.append(f"RESERVED {key} {lab}: {why}\n    {heb}\n    src: {src}")
            bad += 1
    hv = heb
    if re.search(r"ḫꜣm|ksi̯|\bks\b", license_text(key, lab)):   # `כרע` 'kneel' (AN 22.10 ḫꜣm), not כ + רע (the Re / friend traps)
        hv = re.sub(r"(?<![א-ת])ו?כרע(?![א-ת])", " ", heb)
    for t in TRAPS:
        rx, cond, why = t[:3]
        if len(t) > 3 and key not in t[3]:   # a trap scoped to a key set (Round 9 run 4)
            continue
        if re.search(rx, hv) and lic(cond, key, lab, edges=False):   # a neighbour line's word sets no trap (BR4 23,16)
            out.append(f"UNVOCALIZED {key} {lab}: {why}\n    {heb}")
            bad += 1
    for ent in FORMULAS:
        srx, hrx, what = ent[:3]
        if len(ent) > 3 and key not in ent[3] or key in EBERS and what.startswith("ꜣḫ X r Y"):   # Ebers: ꜣḫ "effective" + r + infinitive
            continue
        if re.search(srx, src) and not re.search(hrx, nopunct(plain)):
            if "[סטייה מן הנוסחה" in body:
                continue
            out.append(f"FORMULA {key} {lab}: {what}\n    {heb}\n    src: {src}")
            bad += 1
    if key in NU_KEYS | {"CH"} and re.match(r"^\S+\.1$|^1$", lab) and re.match(r"^rʾ n ", src) and not re.match(r"^לחש", nopunct(plain)) \
            and "[סטייה מן הנוסחה" not in body:
        out.append(f"FORMULA {key} {lab}: a chapter title rʾ n X = `לַחַשׁ לְ־X` (§12.4.1)\n    {heb}\n    src: {src}")
        bad += 1
    if key in UNAS:   # the witness tag (renderings §13.1): a line from another pyramid (or from Allen) opens with it
        r = row(key, lab) or {}
        tag = UN_SIG_HEB.get(r.get("sig"))
        if tag and not heb.strip().startswith(tag):
            out.append(f"WITNESS {key} {lab}: the line is {r.get('sig')}'s (not Unas's own wall): it must open with `{tag}`\n    {heb}")
            bad += 1
        if not tag and heb.strip().startswith("{"):
            out.append(f"WITNESS {key} {lab}: Unas's own line must not open with a witness tag\n    {heb}")
            bad += 1
    if (key, lab) in fixed:
        fh = fixed[(key, lab)][1]
        if nopunct(strip_marks(fh)) != nopunct(plain) and "[סטייה מן הקבוע" not in body:
            out.append(f"FIXED {key} {lab}: differs from renderings §7\n    fixed: {fh}\n    here:  {heb}")
            bad += 1
    return bad


def translation_lines(key):
    p = translation_path(key)
    if not os.path.exists(p):
        return None
    out, seq = {}, []
    for l in open(p, encoding="utf-8"):
        m = re.match(r"^\*\*([^*]+)\*\* (.*)$", l.rstrip("\n"))
        if m:
            out[m.group(1)] = re.sub(r"\[\^[^\]]+\]", "", m.group(2)).rstrip()
            seq.append(m.group(1))
    return out, seq


def dossier_wc():
    """{label: hebrew} of the fifth-day dossier's pWestcar excerpt (WC)."""
    out, cur = {}, None
    if not os.path.exists(DOSSIER_WC):
        return out
    for l in open(DOSSIER_WC, encoding="utf-8"):
        l = l.rstrip("\n")
        m = re.match(r"^### (\S+)\s*$", l)
        if m:
            cur = m.group(1)
        elif cur and l.startswith("> "):
            out[cur] = l[2:].strip()
            cur = None
    return out


def check_dossier_wc(heb, body):
    """WE's lines 2,21–4,7 that the dossier has (WC) must equal the dossier's `>` lines exactly; a line marked
    `[סטייה מן התיק: <reason>]` is listed as a pending dossier revision (for the lead), not an error."""
    bad, pend = 0, []
    for lab, dh in dossier_wc().items():
        if lab not in heb:
            continue
        if heb[lab] != dh:
            if "[סטייה מן התיק:" in body.get(lab, ""):
                pend.append(lab)
                continue
            print(f"WE {lab}: differs from the fifth-day dossier (WC)\n    WC: {dh}\n    WE: {heb[lab]}")
            bad += 1
    n = len([l for l in dossier_wc() if l in heb])
    print(f"WE: {n} line(s) shared with the dossier's WC checked" + (f"; pending dossier revisions: {', '.join(pend)}" if pend else ""))
    return bad


DOSSIER_AP = os.path.join(ROOT, "מיתוסים-אוגריתיים", "3-תיק-היום-החמישי", "annotated-AP.rtl.md")
DOSSIER_MK = os.path.join(ROOT, "מיתוסים-אוגריתיים", "3-תיק-היום-החמישי", "annotated-MK.rtl.md")


def gt_lines(path):
    """{label: `>` line} of any annotated file."""
    out, cur = {}, None
    if not os.path.exists(path):
        return out
    for l in open(path, encoding="utf-8"):
        l = l.rstrip("\n")
        m = re.match(r"^### (\S+)\s*$", l)
        if m:
            cur = m.group(1)
        elif cur and l.startswith("> "):
            out[cur] = l[2:].strip()
            cur = None
    return out


def check_excerpt(name, heb, other, other_name, body=None):
    """An excerpt kept identical to the whole (guidelines §1): every label of `other` present in `heb` must be equal,
    byte for byte (a revision goes to both files at once). With `body` (the dossier's MK, which is not edited from
    here), a line marked `[סטייה מן התיק: <reason>]` is listed as a pending dossier revision (for the lead), as WC's."""
    bad, n, pend = 0, 0, []
    for lab, oh in other.items():
        if lab not in heb:
            continue
        n += 1
        if heb[lab] != oh:
            if body is not None and "[סטייה מן התיק:" in body.get(lab, ""):
                pend.append(lab)
                continue
            print(f"{name} {lab}: differs from {other_name}\n    {other_name}: {oh}\n    {name}: {heb[lab]}")
            bad += 1
    print(f"{name}: {n} line(s) shared with {other_name} checked" + (f"; pending dossier revisions: {', '.join(pend)}" if pend else ""))
    return bad


def verify(keys, strict=False):
    keys = keys or present_keys()
    fixed = fixed_lines()
    bad = 0
    for key in keys:
        if key not in UNITS:
            print(f"unknown KEY {key}")
            bad += 1
            continue
        a = read_annotated(key)
        if a is None:
            print(f"{key}: no annotated file yet")
            bad += strict
            continue
        heb, seq, src, body, probs = a
        ordr = order(key)
        txt = open(annotated_path(key), encoding="utf-8").read()
        for p in probs:
            print(f"{key}: {p}")
            bad += 1
        missing = [x for x in ordr if x not in heb]
        extra = [x for x in seq if x not in ordr]
        if missing:
            if "טרם תורגם" in txt and not strict:
                print(f"{key}: note: {len(missing)} line(s) not yet drafted (placeholder): {missing[0]} … {missing[-1]}")
            else:
                print(f"{key}: missing in annotated: {missing}")
                bad += 1
        if extra:
            print(f"{key}: entries not in the base: {extra}")
            bad += 1
        if [x for x in seq if x in ordr] != [x for x in ordr if x in heb]:
            print(f"{key}: entries out of the base's order")
            bad += 1
        msgs, undrafted = [], []
        for k in seq:
            if not heb[k].strip():
                print(f"{key} {k}: empty '>' line")
                bad += 1
            s = src.get(k)
            r = row(key, k)
            if s is None:
                print(f"{key} {k}: no backticked source line")
                bad += 1
            elif s == "`@`":
                print(f"{key} {k}: `@` not filled (run fill)")
                bad += 1
            elif r and s.strip("`") != r["text"]:
                print(f"{key} {k}: source line differs from the base\n    A: {s}\n    B: `{r['text']}`")
                bad += 1
            bad += check_line(key, k, heb[k], body.get(k, ""), fixed, msgs)
            if key in EBERS and heb[k] == "…" and not body.get(k, "").count("- **"):
                undrafted.append(k)
            if key in EBERS and r and ebers_tables.MARK in body.get(k, ""):   # composed: the tables decide the Hebrew
                want = ebers_tables.compose(r)
                if want != heb[k]:
                    print(f"{key} {k}: the tables give another Hebrew (change the table, or add the entry to exceptions.tsv)\n"
                          f"    A: {heb[k]}\n    T: {want}")
                    bad += 1
        for m in msgs:
            print(m)
        if undrafted:   # Ebers: running entries still `> …`
            print(f"{key}: {'' if strict else 'note: '}{len(undrafted)} running entries not yet drafted: {undrafted[0]} … {undrafted[-1]}")
            bad += strict
        if key == "WE":
            bad += check_dossier_wc(heb, body)
        if key == "MK":   # Merikare E 130–136: the fifth-day dossier's excerpt (MK), identical to project 2's
            bad += check_excerpt("MK", heb, gt_lines(DOSSIER_MK), "the dossier's MK", body)
        if key in ("BR4", "BR7"):   # pBremner-Rhind 26,8–26,20 and 32,43–32,45, 32,50: the fifth-day dossier's excerpt (AP)
            bad += check_excerpt(key, heb, gt_lines(DOSSIER_AP), "the dossier's AP", body)
        if key == "MR":   # Merikare whole: E 130–138 = project 2's MK (the hymn), identical
            bad += check_excerpt("MR", heb, gt_lines(annotated_path("MK")), "project 2's MK")
        tr = translation_lines(key)
        if tr is not None:
            tl, tseq = tr
            if tseq != seq:
                print(f"{key}: translation line list differs from annotated ({len(tseq)} vs {len(seq)})")
                bad += 1
            for k in seq:
                if k in tl and tl[k] != heb[k]:
                    print(f"{key} {k}: translation != annotated\n   T: {tl[k]}\n   A: {heb[k]}")
                    bad += 1
        print(f"{key}: {len(seq)} annotated entries (base {len(ordr)})" + ("" if tr is None else f", {len(tr[1])} translation lines"))
    allh = all_hebrew()
    groups = {}
    for k2 in UNITS:
        for r in rows(k2):
            nk = plain_src(r["text"])
            if nk and len(nk.split()) >= 3:
                groups.setdefault(nk, []).append((k2, r["label"]))
    nd = 0
    print("\nRepeated lines (identical bracket-free source) with different Hebrew (justify in the apparatus or fix):")
    for nk, lst in groups.items():
        hs = [(k2, lab, allh.get(k2, {}).get(lab)) for k2, lab in lst]
        hs = [h for h in hs if h[2]]
        if len(hs) < 2 or (keys and not any(h[0] in keys for h in hs)):
            continue
        if len({nopunct(strip_marks(h[2]).replace("…", " ")) for h in hs}) > 1:
            nd += 1
            print(f"- {nk}")
            for k2, lab, h in hs:
                print(f"    {k2} {lab}: {h}")
    print(f"\n{nd} repeated-line difference(s); problems: {bad}")
    return bad == 0


# ---------------------------------------------------------------- data, tr, fill, lex, lemma, grep
def _similar(key, lab, nk, corpus, allh, fixed, thr=0.75):
    out = []
    sm = difflib.SequenceMatcher(None)
    sm.set_seq2(nk)   # seq2 is the cached one: set it once
    for k2, l2, n2 in corpus:
        if (k2, l2) == (key, lab) or not n2:
            continue
        if n2 == nk:
            r = 1.0
        elif len(nk.split()) >= 3 and abs(len(n2) - len(nk)) < 0.5 * len(nk):
            sm.set_seq1(n2)
            if sm.real_quick_ratio() < thr or sm.quick_ratio() < thr:   # upper bounds: the slow ratio() only for real candidates
                continue
            r = sm.ratio()
            if r < thr:
                continue
        else:
            continue
        h = allh.get(k2, {}).get(l2) or (fixed.get((k2, l2)) or (None, None))[1] or "(not yet drafted)"
        out.append((r, k2, l2, n2, h))
    out.sort(key=lambda x: -x[0])
    return out


def _corpus():
    return [(k2, r["label"], plain_src(r["text"])) for k2 in UNITS for r in rows(k2)]


def cmd_allen_convert():
    """Allen 2013 vol. I (the PDF, git-ignored) -> allen-transcription.json beside it (git-ignored): every spell's
    numbered lines (n, Pyr. §, the variants), read by `data UN…` (a check) and for the lines AED lacks (siglum A)."""
    import json
    import subprocess
    pdf = os.path.join(ALLEN_DIR, "PT I (Introduction).pdf")
    if not os.path.exists(pdf):
        sys.exit(f"missing {pdf} (python3 -I tools/sources_sync.py fetch)")
    txt = os.path.join(ALLEN_DIR, "PT I (Introduction).txt")
    subprocess.run(["pdftotext", "-layout", pdf, txt], check=True)
    L = open(txt, encoding="utf-8").read().split("\n")
    start = [i for i, l in enumerate(L) if re.match(r"^\f?PT 1 \(", l) and i > 1500][0]
    sp, cur = {}, None

    def nk(k):
        k = k.replace("-", "–").replace(" ", "")
        m = re.match(r"^(\d+)–(\d+)$", k)
        if m and len(m.group(2)) < len(m.group(1)):
            k = m.group(1) + "–" + m.group(1)[:len(m.group(1)) - len(m.group(2))] + m.group(2)
        return k
    for raw in L[start:]:
        l = raw.replace("\f", "").rstrip()
        if not l.strip():
            continue
        m = re.match(r"^PT (\*?\d+[A-Z]?(?:\s*[–-]\s*\*?\d+[A-Z]?)?)\s*\(([^)]*)\)\s*$", l)
        if m:
            cur = nk(m.group(1))
            sp[cur] = {"sigla": m.group(2), "lines": []}
            continue
        if cur is None:
            continue
        m = re.match(r"^\s*(\d{1,3})\s+(\d+[a-z]*(?:\s*[–-]\s*\d*[a-z]+)?)?\s+(\S.*)$", l)
        if m and not re.match(r"^\s*\d+[a-z]", l):
            sp[cur]["lines"].append([int(m.group(1)), m.group(2) or "", [m.group(3).strip()]])
            continue
        m = re.match(r"^\s*(\d+[a-z]+(?:\s*[–-]\s*\d*[a-z]+)?)\s+(\S.*)$", l)
        if m and not sp[cur]["lines"]:
            sp[cur]["lines"].append([1, m.group(1), [m.group(2).strip()]])
            continue
        if sp[cur]["lines"]:
            sp[cur]["lines"][-1][2].append(l.strip())
        else:
            sp[cur]["lines"].append([1, "", [l.strip()]])
    json.dump({"spells": sp}, open(os.path.join(ALLEN_DIR, "allen-transcription.json"), "w", encoding="utf-8"),
              ensure_ascii=False)
    print(f"allen-transcription.json: {len(sp)} spells")


def cmd_allen(key, a=None, b=None):
    """Allen 2013's lines (all the variants) for a range of an UN key: a check (©, consulted, never copied)."""
    for r in _span(key, a, b):
        al = allen_lines().get((r["spell"], r["label"].split(".", 1)[1]))
        print(f"[{r['label']}] {r['sig']} " + (f"Pyr. {al[0]}: " + " ‖ ".join(al[1]) if al else "(not found)"))


def cmd_units():
    for k, u in UNITS.items():
        print(f"{k}\t{u[0]}\t{len(rows(k))} lines\t{u[1]}\t{'drafted' if os.path.exists(annotated_path(k)) else ''}")


def _span(key, a=None, b=None):
    rs = rows(key)
    labs = [r["label"] for r in rs]
    i = labs.index(a) if a else 0
    j = labs.index(b) if b else (i if a else len(rs) - 1)
    return rs[i:j + 1]


def cmd_data(key, a=None, b=None, wit=False):
    corpus = _corpus()
    allh = all_hebrew()
    fixed = fixed_lines()
    sp = _span(key, a, b)
    print(f"# {key} ({UNITS[key][1]}): line data {sp[0]['label']}–{sp[-1]['label']}\n")
    print("Words: surface – TLA lemma id (morphology) \"the TLA's German gloss in context\" (a dictionary aid, not a "
          "translation: check the form yourself).\n")
    for r in sp:
        print(f"### {r['label']}" + (f"   (AED: [{r['orig']}])" if r["orig"] != r["label"] else ""))
        print(f"`{r['text']}`")
        if key in UNAS:
            al = allen_lines().get((r["spell"], r["label"].split(".", 1)[1]))
            if r["sig"] != "W":
                print(f"- WITNESS: {r['sig']} – the Hebrew line opens with `{UN_SIG_HEB[r['sig']]}` (renderings §13)")
            if al:
                print(f"- ALLEN 2013 (Pyr. {al[0] or '–'}; ©, a check – the first variant is the oldest pyramid's, mostly Unas's; "
                      f"never copy it into the file): " + " ‖ ".join(al[1]))
            elif r["sig"] == "A":
                print("- ALLEN 2013: not on this machine – run `egypt_tools.py allen-convert` (it needs the PDF: ../sources/sources_sync)")
        for w in r["words"]:
            if w["feats"] == "alt":
                print("- `/` – AED gives two analyses of the same written word (no text lost)")
            else:
                print(f"- {aed2md.fmt_word(w)}")
        if (key, r["label"]) in fixed:
            print(f"- FIXED (renderings §7): {fixed[(key, r['label'])][1]}")
        nk = plain_src(r["text"])
        if nk and len(nk.split()) >= 3:
            for rr, k2, l2, n2, h in _similar(key, r["label"], nk, corpus, allh, fixed)[:6]:
                print(f"- {'identical' if rr == 1.0 else f'similar {rr:.2f}'}: {k2} {l2} `{n2}` → {h}")
        print()
    if wit and key in WITNESSES:
        print("\n# The other witnesses (AED; consult for variants: say in the apparatus where they differ)\n")
        for f in WITNESSES[key]:
            p = os.path.join(AED, f)
            print(f"## {aed2md.title(p)} ({f.split('/')[0]})")
            for l in aed2md.parse(p):
                print(f"- [{l['label']}] `{l['text']}`")
            print()


def cmd_tr(key, a=None, b=None):
    if UNITS[key][2] == "tsv":
        de = {}
        if os.path.exists(MT_DE):
            for l in open(MT_DE, encoding="utf-8"):
                if not l.startswith("#") and "\t" in l:
                    c = l.rstrip("\n").split("\t")
                    de[c[0].strip()] = c[1]
        for r in _span(key, a, b):
            print(f"[{r['label']}] {de.get(r['label'], '(none)')}")
        return
    if UNITS[key][2] == "aed-NU":
        fs = tuple(f"{NU_DIR}/{c[2]}.xml" for c in nu_chapters(key))
    elif UNITS[key][2] == "aed-UN":
        fs = tuple(dict.fromkeys(r["tid"] for r in _span(key, a, b) if r["tid"]))
    elif UNITS[key][2] == "aed-PE":   # the Peasant's composite: R, B1, B2 (Round 10 run 3, the translator's minimal fix)
        fs = tuple(PE_FILES.values())
    elif UNITS[key][2] == "aed-LR":   # the letters: one AED record per letter
        fs = tuple(dict.fromkeys(f"{LR_DIR}/{r['tid']}.xml" for r in _span(key, a, b)))
    elif UNITS[key][2] == "aed-PI":
        fs = tuple(dict.fromkeys(f"{PI_DIR}/{r['tid']}.xml" for r in _span(key, a, b)))
    elif UNITS[key][2] == "aed-EB":
        fs = tuple(dict.fromkeys(f"{ebers_tables.EBERS_DIR}/{r['tid']}.xml" for r in _span(key, a, b)))
    elif UNITS[key][2] in ("aed-HK", "aed-MX"):
        fs = tuple(dict.fromkeys(r["tid"] + ".xml" for r in _span(key, a, b)))
    else:
        fs = UNITS[key][3] if isinstance(UNITS[key][3], tuple) else (UNITS[key][3],)
    trs = {}
    for f in fs:   # Sinuhe: R and B (their sentence ids are distinct)
        trs.update(aed2md.translations(os.path.join(AED, f)))
    seen = []
    for r in _span(key, a, b):
        for s in r["sents"]:
            if s not in seen:
                seen.append(s)
                print(f"[{r['label']}] {trs.get(s, '(no translation)')}")


def cmd_fill(path):
    path = os.path.abspath(path)
    m = re.search(r"annotated-([A-Z]+\d*)\.rtl\.md$", path)
    if not m or m.group(1) not in UNITS:
        sys.exit("not an annotated-<KEY>.rtl.md file")
    key = m.group(1)
    text = open(path, encoding="utf-8").read().split("\n")
    cur, n = None, 0
    for i, ln in enumerate(text):
        mm = re.match(r"^### (\S+)\s*$", ln)
        if mm:
            cur = mm.group(1)
            continue
        if ln.strip() == "`@`" and cur:
            r = row(key, cur)
            if r:
                text[i] = "`" + r["text"] + "`"
                n += 1
            else:
                print(f"no base line {cur}")
    open(path, "w", encoding="utf-8").write("\n".join(text))
    print(f"{os.path.basename(path)}: {n} lines filled")


def cmd_lex(pat):
    rx = re.compile(pat, re.I)
    allh = all_hebrew()
    for k in UNITS:
        for r in rows(k):
            if rx.search(r["text"]) or rx.search(license_text(k, r["label"])):
                h = allh.get(k, {}).get(r["label"])
                print(f"{k} {r['label']}: `{r['text']}`\n    {h or '(not yet drafted)'}")


def cmd_lemma(q):
    """A lemma id (tla12345 / 12345) → its forms and glosses; else a regex on the glosses → the lemmas."""
    idq = re.sub(r"^tla", "", q) if re.match(r"^(tla)?\d+$", q) else None
    found = {}
    for f in sorted(glob.glob(os.path.join(AED, "*", "*.xml"))):
        if re.search(r"_(st|wt|hiero)\.xml$", f):
            continue
        for ln in aed2md.parse(f):
            for w in ln["words"]:
                lem = w.get("lemma", "").replace("tla", "")
                if not lem:
                    continue
                if (idq and lem == idq) or (not idq and re.search(q, w.get("gloss", ""), re.I)):
                    e = found.setdefault(lem, {"forms": {}, "gloss": {}, "feats": {}})
                    e["forms"][w["surf"]] = e["forms"].get(w["surf"], 0) + 1
                    e["gloss"][w["gloss"]] = e["gloss"].get(w["gloss"], 0) + 1
                    e["feats"][w["feats"]] = e["feats"].get(w["feats"], 0) + 1
    for lem, e in sorted(found.items(), key=lambda x: -sum(x[1]["forms"].values())):
        print(f"tla{lem}: {sum(e['forms'].values())}×  forms: {', '.join(f'{k} ({v})' for k, v in sorted(e['forms'].items(), key=lambda x: -x[1])[:8])}")
        print(f"    glosses: {'; '.join(f'{k} ({v})' for k, v in sorted(e['gloss'].items(), key=lambda x: -x[1])[:5])}")
        print(f"    morphology: {'; '.join(f'{k} ({v})' for k, v in sorted(e['feats'].items(), key=lambda x: -x[1])[:4])}")

_LEXMAP = None


def lexmap():
    """{lemma id: {hebrew: [KEY label, …]}} from every drafted entry's פירוק bullet (Round 9 run 4): each segment
    `` `surf` – … ("Hebrew") `` is matched to the row's word of that surface form, whose TLA lemma id it takes."""
    global _LEXMAP
    if _LEXMAP is not None:
        return _LEXMAP
    out = {}
    seg = re.compile(r"`([^`]+)`\s*[–-][^`]*?\(\"([^\"]+)\"")
    for key in present_keys():
        ra = read_annotated(key)
        if not ra:
            continue
        heb, seq, src, body, probs = ra
        try:
            rs = {r["label"]: r for r in rows(key)}
        except SystemExit:
            continue
        for lab in seq:
            r = rs.get(lab)
            if not r or not r["words"]:
                continue
            forms = {}
            for w in r["words"]:
                forms.setdefault(plain_src(w["surf"]).replace(" ", ""), w.get("lemma", ""))
            m = re.search(r"^- \*\*פירוק:\*\*(.*)$", body.get(lab, ""), re.M)
            if not m:
                continue
            for sm in seg.finditer(m.group(1)):
                f = plain_src(sm.group(1)).replace(" ", "")
                lem = forms.get(f)
                it = re.search(r"\*([^*]+)\*", sm.group(0))
                if not lem and it:   # `jw=f ⟨ꜥrq⟩` – *ꜥrq* …: the one word of the segment that the italic lemma names
                    key_it = re.sub(r"[.,=]|i̯", "", it.group(1))
                    hits = {forms[t] for t in (plain_src(x) for x in sm.group(1).split())
                            if t in forms and len(key_it) > 1 and re.sub(r"[.,=]|i̯", "", t).startswith(key_it)}
                    lem = hits.pop() if len(hits) == 1 else None
                if not lem or not re.search(r"[א-ת]", sm.group(2)):
                    continue
                h = re.sub(f"[{NIQ}]", "", sm.group(2)).strip()
                out.setdefault(lem.replace("tla", ""), {}).setdefault(h, []).append(f"{key} {lab}")
    _LEXMAP = out
    return out


def cmd_lexmap(q=None):
    """lexmap [<lemma id> | <Hebrew regex>]: the Hebrew each TLA lemma took across the drafted files (splits first)."""
    lm = lexmap()
    items = sorted(lm.items(), key=lambda x: (-len(x[1]), -sum(len(v) for v in x[1].values())))
    for lem, hs in items:
        if q:
            if re.match(r"^(tla)?\d+$", q):
                if lem != re.sub(r"^tla", "", q):
                    continue
            elif not any(re.search(q, h) for h in hs):
                continue
        print(f"tla{lem}: " + "; ".join(f"{h} ({len(v)}: {', '.join(v[:3])}{'…' if len(v) > 3 else ''})"
                                         for h, v in sorted(hs.items(), key=lambda x: -len(x[1]))))


def cmd_freq(keys, top=150):
    """freq KEY… : the commonest lemmas of these keys, with their gloss and the Hebrew the corpus already gave them."""
    lm = lexmap()
    cnt, gl = {}, {}
    for k in keys:
        for r in rows(k):
            for w in r["words"]:
                lem = w.get("lemma", "").replace("tla", "")
                if not lem or "Pron" in w.get("gloss", "") or w.get("feats", "").startswith(("pronoun", "preposition")):
                    continue
                cnt[lem] = cnt.get(lem, 0) + 1
                gl.setdefault(lem, {}).setdefault(w["gloss"], 0)
                gl[lem][w["gloss"]] += 1
    for lem, n in sorted(cnt.items(), key=lambda x: -x[1])[:top]:
        g = max(gl[lem].items(), key=lambda x: x[1])[0]
        hs = lm.get(lem, {})
        hh = "; ".join(f"{h} ×{len(v)}" for h, v in sorted(hs.items(), key=lambda x: -len(x[1]))[:4]) or "—"
        print(f"tla{lem}\t{n}\t{g}\t{hh}")


def cmd_grep(pat, every=False):
    rx = re.compile(pat)
    if not every:
        for k in present_keys():
            heb, seq, src, _, _ = read_annotated(k)
            for lab in seq:
                if rx.search(strip_marks(heb[lab])):
                    print(f"{k} {lab}: {heb[lab]}   ‹{(row(k, lab) or {}).get('text', '')}›")
        return
    for f in sorted(glob.glob(os.path.join(ROOT, "*", "**", "annotated*.rtl.md"), recursive=True)):
        srcl, lab = None, None
        for ln in open(f, encoding="utf-8"):
            if ln.startswith("### "):
                srcl, lab = None, ln[4:].strip()
            elif ln.startswith("`") and srcl is None:
                srcl = ln.strip()
            elif ln.startswith("> ") and rx.search(strip_marks(ln[2:])):
                print(f"{os.path.relpath(f, ROOT)} {lab}: {ln[2:].strip()[:140]}   ‹{(srcl or '')[:100]}›")


def cmd_gates():
    print("RESERVED (Hebrew regex | licensed by | why):")
    for ent in RESERVED:
        rx, allow, why = ent[:3]
        scope = f" [only {', '.join(sorted(ent[3]))}]" if len(ent) > 3 else ""
        print(f"  {rx}\n      ← {allow or 'NEVER'}  ({why}){scope}")
    print("\nTRAPS:")
    for t in TRAPS:
        rx, cond, why = t[:3]
        print(f"  {rx}  [{cond}]  {why}")
    print("\nFORMULAS:")
    for ent in FORMULAS:
        s, h, w = ent[:3]
        scope = f" [only {', '.join(sorted(ent[3]))}]" if len(ent) > 3 else ""
        print(f"  {s}  →  {h}   ({w}){scope}")


def cmd_selftest():
    """Run the gates on the test lines of renderings.md §9: | KEY label | expect (ok/err) | Hebrew |."""
    p = os.path.join(HERE, "renderings.md")
    insec, n, fails = False, 0, 0
    fixed = fixed_lines()
    for l in open(p, encoding="utf-8"):
        if l.startswith("## "):
            insec = l.startswith("## 9.")
            continue
        if not insec or not l.startswith("|") or l.startswith("|---") or l.startswith("| Line"):
            continue
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        m = re.match(r"^([A-Z]+\d*) (\S+)$", cells[0])
        if not m:
            continue
        key, lab = m.groups()
        heb = cells[2].strip("`")
        msgs = []
        b = check_line(key, lab, heb, "", fixed, msgs)
        got = "err" if b else "ok"
        n += 1
        if got != cells[1]:
            fails += 1
            print(f"SELFTEST FAIL {key} {lab}: expected {cells[1]}, got {got}\n    {heb}")
            for x in msgs:
                print("   ", x.replace("\n", "\n    "))
    print(f"selftest: {n} lines, {fails} failure(s)")
    return fails == 0


# ---------------------------------------------------------------- build
def sections(key):
    out, cur = [], None
    for l in open(annotated_path(key), encoding="utf-8"):
        l = l.rstrip("\n")
        if l.startswith("## "):
            out.append(("h", l[3:].strip()))
            cur = None
        elif l.startswith("# "):
            cur = None
        elif re.match(r"^### (\S+)\s*$", l):
            cur = l[4:].strip()
            out.append(["l", cur, "", ""])
        elif cur and l.startswith("> "):
            out[-1][2] = l[2:].strip()
        elif cur and l.startswith("- **הערת שוליים:**"):
            out[-1][3] = l[len("- **הערת שוליים:**"):].strip()
    return out


GENERATED = ("<!--\nGENERATED FILE. Do not edit by hand.\nBuilt by ../egypt_tools.py build from {src}.\n"
             "To change the text, edit those files and run: python3 -I -B ../egypt_tools.py build\n-->\n\n")


def build_one(key):
    pdir = os.path.join(HERE, UNITS[key][0])
    ip = os.path.join(pdir, f"translation--intro-{key}.rtl.md")
    intro = open(ip, encoding="utf-8").read().rstrip("\n") if os.path.exists(ip) else f"# {UNITS[key][1]}"
    out, notes, n, eb = [], [], 0, None
    secs = sections(key)
    for s in secs:
        if s[0] == "h":
            out.append(f"\n## {s[1]}\n")
        else:
            ref = ""
            if s[3]:
                n += 1
                ref = f"[^{n}]"
                notes.append(f"[^{n}]: {s[3]}")
            if key in EBERS and out and s[1].split(".")[0] != eb:   # every recipe a paragraph
                out.append("")
            eb = s[1].split(".")[0]
            out.append(f"**{s[1]}** {s[2]}{ref}  ")
    head = GENERATED.format(src=f"translation--intro-{key}.rtl.md and the `## ` headings, `>` lines and `הערת שוליים` bullets of annotated-{key}.rtl.md")
    text = head + intro + "\n" + "\n".join(out) + "\n" + ("\n---\n\n" + "\n\n".join(notes) + "\n" if notes else "")
    open(translation_path(key), "w", encoding="utf-8").write(text)
    print(f"translation-{key}.rtl.md: {sum(1 for s in secs if s[0] == 'l')} lines, {n} footnotes")


def build_project(proj, keys):
    pdir = os.path.join(HERE, proj)
    hp = os.path.join(pdir, "translation--head.rtl.md")
    head = open(hp, encoding="utf-8").read().rstrip("\n") if os.path.exists(hp) else f"# {PROJECT_TITLES[proj]}"
    parts = [GENERATED.format(src="translation--head.rtl.md and translation-<KEY>.rtl.md") + head]
    for k in keys:
        src = open(translation_path(k), encoding="utf-8").read().split("\n")
        src = [l for l in src if not (l.startswith("<!--") or l.startswith("GENERATED") or l.startswith("Built by")
                                       or l.startswith("To change") or l == "-->")]
        fix = lambda s, k=k: re.sub(r"\[\^([^\]]+)\]", lambda m: f"[^{k}-{m.group(1)}]", s)
        body = []
        for l in src:
            if l.strip() == "---":
                continue
            body.append("#" + fix(l) if (l.startswith("# ") or l.startswith("## ")) else fix(l))
        while body and not body[0].strip():
            body.pop(0)
        parts.append("\n\n" + "\n".join(body).rstrip("\n"))
    open(os.path.join(pdir, "translation.rtl.md"), "w", encoding="utf-8").write("".join(parts) + "\n")
    print(f"{proj}/translation.rtl.md: {', '.join(keys)}")


def build(keys=None):
    pk = [k for k in present_keys() if not keys or k in keys]
    for k in pk:
        build_one(k)
    bad = 0
    for proj in PROJECTS:
        ks = [k for k in present_keys() if UNITS[k][0] == proj]
        if keys and not any(k in keys for k in ks):   # `build KEY`: only that KEY's project (parallel translators)
            continue
        if not ks:
            continue
        if len(ks) == 1 and proj != P2:
            # one text in the project: translation.rtl.md = translation-<KEY>.rtl.md under the project head
            pass
        build_project(proj, ks)
        p = os.path.join(HERE, proj, "translation.rtl.md")
        comb = [l for l in open(p, encoding="utf-8").read().split("\n") if re.match(r"^\*\*[^*]+\*\* ", l)]
        head = os.path.join(HERE, proj, "translation--head.rtl.md")   # its bold paragraphs look like numbered lines
        srcl = [l for l in open(head, encoding="utf-8").read().split("\n") if re.match(r"^\*\*[^*]+\*\* ", l)] if os.path.exists(head) else []
        for k in ks:
            srcl += [re.sub(r"\[\^([^\]]+)\]", lambda m, k=k: f"[^{k}-{m.group(1)}]", l)
                     for l in open(translation_path(k), encoding="utf-8").read().split("\n") if re.match(r"^\*\*[^*]+\*\* ", l)]
        if comb != srcl:
            print(f"{proj}: combined numbered lines differ from the per-file translations")
            bad += 1
        txt = open(p, encoding="utf-8").read()
        refs = re.findall(r"\[\^([^\]]+)\](?!:)", txt)
        defs = re.findall(r"^\[\^([^\]]+)\]:", txt, re.M)
        if sorted(set(refs)) != sorted(defs) or len(refs) != len(set(refs)):
            print(f"{proj}: footnote mismatch ({len(refs)} refs, {len(defs)} defs)")
            bad += 1
    ok = verify(pk if keys else present_keys())
    return ok and bad == 0


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd, rest = a[0], [x for x in a[1:] if not x.startswith("--")]
    if cmd == "units":
        return cmd_units()
    if cmd == "allen-convert":
        return cmd_allen_convert()
    if cmd == "allen" and rest:
        return cmd_allen(*rest[:3])
    if cmd == "data" and rest:
        return cmd_data(*rest[:3], wit="--wit" in a)
    if cmd == "tr" and rest:
        return cmd_tr(*rest[:3])
    if cmd == "fill" and rest:
        for p in rest:
            cmd_fill(p)
        return
    if cmd == "lex" and rest:
        return cmd_lex(rest[0])
    if cmd == "lemma" and rest:
        return cmd_lemma(rest[0])
    if cmd == "verify":
        sys.exit(0 if verify(rest, "--strict" in a) else 1)
    if cmd == "build":
        sys.exit(0 if build(rest) else 1)
    if cmd == "grep" and rest:
        return cmd_grep(rest[0], "--all" in a)
    if cmd == "gates":
        return cmd_gates()
    if cmd == "lexmap":
        return cmd_lexmap(rest[0] if rest else None)
    if cmd == "freq" and rest:
        return cmd_freq(rest)
    if cmd == "selftest":
        sys.exit(0 if cmd_selftest() else 1)
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
