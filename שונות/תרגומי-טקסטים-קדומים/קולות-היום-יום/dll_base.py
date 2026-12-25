"""The Divine Love Lyrics of Babylon: our composite, made by script from SEAL's 46 manuscripts (Round 13 run 2, 2026-12-23).

SEAL's "DLL" project edits every tablet by itself and has no composite. The scribes rule a line between the songs, and a
song has the same lines in the same order on every tablet that has it; but the order OF the songs differs (RT5 and Ass. 13
give three of them in opposite orders). Two songs break the rule on RT5 alone: SIN 8–10 stand there before 4–7, KIN 9 before 7–8. So the composite is made song by song, never as one text. SPEC names, for every
line of a song, the manuscript lines that carry it; the rest is rule:
  1. the lead of a song (its wording, spelling, line division) = the tablet with the most preserved words in that song;
     a line the lead lacks, or has with fewer than 80 % of the best tablet's preserved words, comes from the best one;
  2. a word that the lead has lost and another tablet keeps is taken from that tablet; a word is bracketed only when no
     tablet preserves at least half of it (so a composite `[ ]` is SEAL's restoration with no witness);
  3. a line is readable when at least 60 % of its words, and at least two, stand outside brackets and gaps and are read
     as words (a word with SEAL's `?` counts half); a song is taken when it has at least four readable lines and at least half of its lines are.
The great ritual tablet (RT2, BM 40090+) is given as itself, its gaps filled the same way from its duplicates.

Usage (python3 -I -B, from any directory; needs sources/SEAL/Divine-Love-Lyrics/node-*.html):
  dll_base.py build            base.tsv (label, text, witnesses, English of the lead) and witnesses.txt beside the pages
  dll_base.py songs            per song: lead, preserved words per tablet, readable lines, taken or left out
  dll_base.py labels SIGLUM    the line labels of one tablet as SPEC writes them
  dll_base.py unused           manuscript lines with two or more preserved words that no SPEC line uses
  dll_base.py check            self-check: every SPEC reference exists; every unbracketed word is on a named tablet
"""
import difflib
import html
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', 'sources', 'SEAL', 'Divine-Love-Lyrics'))
NODES = {
    'C1': 31667, 'C2': 31687, 'C3': 31713, 'C4': 31697,
    'RT1': 31727, 'RT2': 31774, 'RT3': 31976, 'RT4': 32157, 'RT5': 32264, 'RT6': 32592, 'RT7': 32711, 'RT8': 34297,
    'A1': 33621, 'A2': 33745, 'A3': 33746, 'A4': 33837, 'A5': 33936, 'A6': 34006, 'A7': 33520, 'A8': 33543, 'A9': 33549,
    'A10': 33562, 'A11': 33570, 'A12': 34065, 'A13': 34082, 'A14': 34139, 'A15': 32774, 'A16': 32813,
    'B1': 32857, 'B2': 32919, 'B3': 32978, 'B4': 33003, 'B5': 33065, 'B6': 33100, 'B7': 33123, 'B8': 33124, 'B9': 33208,
    'B10': 33292, 'B11': 33322, 'B12': 33353, 'B13': 33385, 'B14': 33429, 'B15': 33489, 'B16': 33611, 'B17': 34164,
    'B18': 34229,
}
# Songs. One line per composite line: references separated by `;`, a reference = SIGLUM label[+label] (`+` = the line is
# written on two or more lines there). A reference in parentheses gives only the words that match (the line is quoted there
# inside something else). A line `=text | references` gives the text itself, where two tablets keep the two halves of a line
# (KIN 12, 13; HAR 7) or where the word match went wrong, as the translator and the reviewer found
# against the witnesses (EQU 1, KIN 14, SIN 10, TOW 7, BOA 13, BEA 9, HAR 3, WAL 6, PUR 5, GAR 5, DOV 1); `check` holds it to the same rule.
SPEC = {
    'KIN': ('טקס הקינה', """
B1 1; RT5 i1; A1 i1+i2; (RT5 i2)
B1 2; RT5 i2; A1 i3+i4
B1 3; RT5 i3; A1 i5+i6
B1 4; RT5 i4; A1 i7+i8
B1 5; RT5 i5; A1 i9+i10; A11 i'2'
B1 6; RT5 i6; A1 i11+i12; A11 i'3'
B1 7; RT5 i8; A1 i13+i14; A11 i'4'; A6 i'1'
B1 8; RT5 i9; A1 i15+i16; A11 i'5'; A6 i'2'
B1 9; RT5 i7; A1 i17+i18; A11 i'6'; A6 i'3'
B1 10; RT5 i10; A1 i19+i20; A11 i'7'; A6 i'4'; B17 i1'
B1 11; RT5 i11; A1 i21+i22; A11 i'8'; A6 i'5'; B17 i2'
=ku-um […] ep-ši bītu(é) a-na mu-ti-ki | B17 i3'; RT5 i12; A1 i23+i24; A6 i'6'; B1 12
=a-šib-tu₄ […] sap-pa […] ma-li-ma ku luṭ-ṭú | A6 i'7'; B17 i4'; A1 i25+i26
=e-muq-ti bīta(é?) ep?-ši? […] ú-da-ba-ab ṭe-ma-ni-ti-ia ú-šad-ba-ab-ki | B17 i5'; A6 i'8'; RT5 i14; A1 i27+i28; (B1 le1)
B17 i6'; A6 i'9'; RT5 i15; A1 i29+i30; B1 r1
B17 i7'; A6 i'10'; RT5 i16; A1 i31+i32; B1 r2; A16 i1'"""),
    'ZAB': ('שתי עיניי זאבות', """
B17 i8'; RT5 i17; A1 i33; A6 i'11'; A16 i2'; B1 r3; (RT2 ii36)
B17 i9'; RT5 i18; A1 i34+i35; A6 i'12'; A16 i3'+i4'
B17 i10'; RT5 i19; A1 i36+i37; A6 i'13'; A16 i5'+i6'
B17 i11'; RT5 i20; A1 i38+i39; A6 i'14'; A16 i7'+i8'
B17 i12'; RT5 i21; A6 i'15'; A16 i9'+i10'
B17 i13'; RT5 i22; A1 i40+i41; A6 i'16'; A16 i11'+i12'"""),
    'EQU': ('אל האֶקוּלוּ', """
=a-na e₄-qu-le-e {A} te-ba-a-ku! al-lak itti(ki)-iá al-ka […] | B17 i14'; RT5 i23; A1 i42+i43; A16 i13'
B17 i15'; RT5 i24; A1 i44; A6 i'17'
B17 i16'; RT5 i25; A1 i45+i46
B17 i17'; RT5 i26; A1 i47+i48
B17 i18'; RT5 i27; A1 i49+i50
B17 i19'; RT5 i28; A1 i51
B17 i20'; RT5 i29
B17 i21'; RT5 i30"""),
    'ELL': ('איך נדם', """
B2 ii6'
B2 ii7'
B2 ii8'; B15 i'1'; RT5 ii1
B2 ii9'; B15 i'2'; RT5 ii2
B2 ii10'; B15 i'3'
B2 ii11'; B15 i'4'
B2 ii12'; B15 i'5'
B2 ii13'; B15 i'6'
B2 ii14'; B15 i'7'
B2 ii15'; B15 i'8'"""),
    'DON': ('בדרך כותה', """
B2 ii16'; RT5 ii3; B15 i'9'
B2 ii17'; RT5 ii4; B15 i'10'
B2 ii18'; RT5 ii5; B15 i'11'
B2 ii19'; RT5 ii6; B15 i'12'
B2 ii20'; RT5 ii7; B15 i'13'
B2 ii21'; RT5 ii8; B15 i'14'
B2 ii22'; RT5 ii9; B15 i'15'
B2 ii23'; RT5 ii10
B2 ii24'; RT5 ii11
B2 ii25'; RT5 ii12
B2 ii26'; RT5 ii13
B2 ii27'; RT5 ii14"""),
    'WOL': ('צמר אדום', """
B2 ii28'; RT5 ii15
B2 ii29'; RT5 ii16
B2 ii30'; RT5 ii17"""),
    'SIN': ('ערוות חברתי', """
A13 i'1'; A5 r.ii18'; RT2 r.iii9
A13 i'2'; A5 r.ii20'
A13 i'3'; A5 r.ii21'
A13 i'4'; RT5 ii36; RT2 r.iii10
A13 i'5'; RT5 ii37; A9 1'
A13 i'6'; RT5 ii38
A13 i'7'; RT5 ii39
A13 i'8'; RT5 ii33; A9 2'; (RT2 r.iii8)
A13 i'9'; RT5 ii34; A9 3'
=ki-i la kur-ri šá {lú}aškāpi(ašgab{meš}) ki-i la ri-is-ni šá {lú}ašlāki(azlag!{meš}) | A13 i'10'; RT5 ii35; A9 4'"""),
    'DOG': ('כלב ועורב', """
A13 i'11'; RT5 ii28+ii29; A9 5'; A15 ii1; RT2 r.iii7
A15 ii2; A9 6'; RT5 ii30; (A13 i'12')
A15 ii3; A13 i'13'; A9 7'; (RT5 ii30)
A15 ii4; A13 i'14'; (A9 7'); (RT5 ii30)
A15 ii5; A13 i'15'; (A9 8'); RT5 ii31
A15 ii6; A13 i'16'; A9 8'; RT5 ii32
A15 ii7; A13 i'17'; A9 9'; (RT5 ii32)"""),
    'MOT': ('את האם, אשתר מבבל', """
A15 ii8; A13 i'18'; (B9 i9)
A15 ii9; A13 i'19'; (B9 i9)
A15 ii10; A13 i'20'; (B9 i10)
A15 ii11; A13 i'21'; (B9 i10)
A15 ii12; A13 i'22'; B9 i11"""),
    'GRD': ('כשירדנו אל הגן', """
B9 i18
B9 i19
B9 i20
B9 i21
B9 i22
B9 i23
B9 i24"""),
    'TOW': ('מושכי הסירה', """
A4 i'2'
A4 i'3'
A4 i'4'
A4 i'5'; RT3 i7'
A4 i'6'; (RT3 i7')
A4 i'7'; RT3 i8'
=a-li ke-e-ma ina ka-ri-šú a-gil-li | A4 i'8'; RT3 i9'
A4 i'9'; (RT3 i9')
A4 i'10'; RT3 i10'
A4 i'11'; RT3 i11'; RT8 r.iv2'
A4 i'12'; (RT3 i11'); (RT8 r.iv2')
A4 i'13'; (RT3 i12')
A4 i'14'; RT3 i13'; RT8 r.iv4'
A4 i'15'
A4 i'16'
RT3 i15'; RT8 r.iv7'
RT3 i16'; RT8 r.iv8'
RT3 i17'; RT8 r.iv9'; B4 r1
RT3 i18'; RT8 r.iv10'; B4 r2
RT3 i19'; RT8 r.iv11'; B4 r3"""),
    'BOA': ('סירת התענוגות', """
RT3 i20'; RT8 r.iv12'; B4 r4
RT3 i21'; RT8 r.iv13'; B4 r5; RT5 r.ii1'
RT3 i22'; RT8 r.iv14'; B4 r6; RT5 r.ii2'
RT3 i23'; RT8 r.iv15'; B4 r7; RT5 r.ii3'
RT3 i24'; RT8 r.iv16'; RT5 r.ii4'
RT5 r.ii10'; A1 r.i'2'+r.i'3'; B13 8'; A16 r.i'5'+r.i'6'
RT5 r.ii11'; A1 r.i'4'+r.i'5'; B13 9'; A16 r.i'7'+r.i'8'
RT5 r.ii12'; A1 r.i'6'+r.i'7'; B13 10'; A16 r.i'9'+r.i'10'
RT5 r.ii13'; A1 r.i'8'; B13 le1; A16 r.i'11'
RT5 r.ii14'; A1 r.i'9'+r.i'10'; B13 r1'; A16 r.i'12'+r.i'13'
RT5 r.ii15'; A1 r.i'11'+r.i'12'; B13 r2'; A16 r.i'14'+r.i'15'
RT5 r.ii16'; A1 r.i'13'+r.i'14'; B13 r3'
=bāb(ká) a-ram-mu/i-ia ma-lu u sa-par ṭa-bu-tú illaku(du-ku) šá na-pi-šú | RT5 r.ii17'; A1 r.i'15'+r.i'16'; B13 r4'
RT5 r.ii18'; A1 r.i'17'+r.i'18'; B13 r5'
RT5 r.ii19'; A1 r.i'19'+r.i'20'; B13 r6'
RT5 r.ii20'; A1 r.i'21'; B13 r7'"""),
    'BRE': ('מי שראה אותך', """
RT5 r.i12'; A4 ii'12'+ii'13'+ii'14'
RT5 r.i13'; A4 ii'15'
RT5 r.i14'; A4 ii'16'
RT5 r.i15'; A4 ii'17'
RT5 r.i19'; A4 ii'23'
RT5 r.i20'; A4 ii'24'+ii'25'"""),
    'KNI': ('מי את', """
A4 ii'26'; B6 i1+i2
A4 ii'27'
A4 ii'28'; B6 i3
A4 ii'29'
A4 ii'30'; B6 i4"""),
    'BEA': ('ביער שלה אריה', """
RT6 r.ii10'; RT5 r.i3'; B6 i7; RT8 r.iii3'
RT6 r.ii11'; (RT5 r.i3')
RT6 r.ii12'; B6 i8; RT8 r.iii4'
RT6 r.ii14'; RT5 r.i5'; B6 i9; RT8 r.iii5'
RT6 r.ii16'; RT5 r.i6'; B6 i10; B14 ii'2'; RT8 r.iii6'
RT6 r.ii17'; (RT5 r.i6')
RT6 r.ii18'+r.ii19'; RT5 r.i7'; B6 i11; B14 ii'4'; RT8 r.iii7'
RT6 r.ii20'; B6 i12
=ana [ḫur?-ri?] ḫulmiṭṭu(muš.ḫul?) ubānu(šu.si) 3-šú | RT5 r.i8'
RT8 r.iii10'"""),
    'HAR': ('בימי הקציר', """
B5 i'12'; B4 2'
B5 i'13'; B4 3'; A5 i'3'+i'4'
=ultu(ta!) sa-ár-ri-i te-ba-ku e-ru-ú-a ul-tu maš-ka-ni ṣu-la-ka | B5 i'14'; B4 4'; A5 i'1'+i'2'; B9 r.i'3'
B5 i'15'; B4 5'; B9 r.i'4'
B5 i'16'; B4 6'; A5 i'5'+i'6'; B9 r.i'5'
B5 i'17'; B4 7'; A5 i'7'+i'8'; B9 r.i'6'
=šu-ú ra-ḫi-ṣu šá ki-ba-a-tú ba-tu-la-tu mar-ti muškēnu(maš.en.kak) | B4 8'; B5 i'18'; A5 i'9'+i'10'; B9 r.i7'"""),
    'WAL': ('כמו חומה', """
A5 i'11'+i'12'; B5 i'19'; A14 1'; B9 r.i'8'
B9 r.i'9'; A5 i'13'+i'14'; A14 2'; B5 i'20'
A5 i'15'+i'16'; B9 r.i'10'; A14 3'; B5 i'21'
B9 r.i'11'; A14 4'
B9 r.i'12'; A14 5'
=al-kam-ma {d}bēl(en) ba-na-tu-ú-a ma/ba […] | B9 r.i'13'; A14 6'; A5 i'19'
B9 r.i'14'; A14 7'
B9 r.i'15'; A14 8'; B10 iii'1'
B9 r.i'16'; A14 9'; B10 iii'2'
B9 r.i'17'; A14 10'; B10 iii'3'
B9 r.i'18'; A14 11'; B10 iii'4'"""),
    'SLE': ('אתה ישן', """
B8 r.i8'; A5 ii'10'
B8 r.i9'; A5 ii'12'; B14 i'3'
B8 r.i10'; A5 ii'13'+ii'14'; B14 i'4'
B8 r.i11'; B14 i'5'
B8 r.i12'; A5 ii'15'; B14 i'6'
B8 r.i13'; A5 ii'16'
B8 r.i14'; B14 i'8'
B8 r.i15'; A5 ii'18'; (B14 i'9')
B8 r.i16'; A5 ii'19'; B14 i'10'"""),
    'BIR': ('הציפור על הגג', """
B8 r.i17'; A5 ii'20'; A12 2'+3'; B14 i'11'
B8 r.i18'
B8 r.i19'; A5 ii'21'; A12 4'+5'; B14 i'12'
B8 r.i20'; B14 i'13'
B8 r.i21'; A5 ii'22'; A12 6'; RT6 i2'
B8 r.i22'; A5 ii'23'+ii'24'; A12 7'+8'; RT6 i5'
B8 r.i23'; A5 ii'25'; A12 9'
B8 r.i24'; A12 11'; RT6 i4'"""),
    'CHA': ('בשער השלום', """
B8 ii15'; (RT3 ii3')
B8 ii16'
B8 ii17'
B8 ii18'
B8 ii19'"""),
    'CRA': ('בית הבונה', """
B8 ii8'
B8 ii9'
B8 ii10'
B8 ii11'
B8 ii12'
B8 ii13'
B8 ii14'"""),
    'PUR': ('כוהן־הטיהור', """
RT6 ii2
RT6 ii3; (RT1 r1')
RT6 ii4
RT6 ii5
=ana išippi(išib) iz-zu-zu si-par-ru?-a | RT6 ii6
RT6 ii7; (A5 i'25')"""),
    'SHE': ('רועה להם', """
RT6 ii8; A14 r2'
RT6 ii9
RT6 ii10
RT6 ii11
RT6 ii12; A14 r4'
RT6 ii13; A14 r5'
RT6 ii14
RT6 ii15
RT6 ii16
RT6 ii17
RT6 ii18"""),
    'SHR': ('חתן עכבר', """
RT6 r.i19'; A3 iii'3'
RT6 r.i20'; A3 iii'4'
RT6 r.i21'; (A3 iii'5'+iii'6')
RT6 r.i22'; (A3 iii'6')
A3 iii'7'+iii'8'; RT6 r.i23'
A3 iii'9'; RT6 r.i24'
A3 iii'10'; RT6 r.i25'; (B3 3')
A3 iii'11'; (RT6 r.i25'); RT6 r.i26'
A3 iii'12'; RT6 le27'+le28'"""),
    'GEC': ('במעבר כר־בל־מתאתי', """
A3 iii'13'; RT6 r.i10'; B3 5'
A3 iii'14'; RT6 r.i11'; (B3 5')
A3 iii'15'; RT6 r.i12'; B3 6'
A3 iii'16'; RT6 r.i13'; (B3 6')
A3 iii'17'; RT6 r.i14'; (B3 6')
RT6 r.i15'; B3 7'
RT6 r.i16'
RT6 r.i17'
RT6 r.i18'; (A4 ii'4')"""),
    'GAR': ('הגנן', """
B18 ii'4'; A2 ii'4'; B12 4; RT2 ii26; RT4 r.iii13'+r.iii14'; B10 ii'2'
B10 ii'3'; B18 ii'5'; A2 ii'5'; RT2 ii29; RT3 r.iv1'
B10 ii'4'; B18 ii'6'; A2 ii'7'; A3 ii'2'+ii'3'; RT2 ii30; RT3 r.iv2'
B10 ii'5'; (RT2 ii32); (RT3 r.iv4'); (A7 iii4'); (B12 r1')
=ul-li-il-ki […] | B12 r2'; (RT2 ii32)
B10 ii'7'; (A7 iii6')
B10 ii'8'; (A7 iii7')"""),
    'DOV': ('היכן שיוני הבר', """
=šu-ri-da-a i-da-a šu-rid-[…] šá {d}bēl(en) bābili(ká.dingir.ra{ki}) […] | B18 ii'7'; A3 ii'4'+ii'5'; A2 ii'8'+ii'9'
A3 ii'6'; B18 ii'8'; A2 ii'10'
A3 ii'7'; (B18 ii'8'); (A2 ii'10')
A3 ii'8'; B18 ii'9'; A2 ii'11'
A3 ii'9'; (B18 ii'9'); (A2 ii'11')
A3 ii'10'; B18 ii'10'; A2 ii'12'
A3 ii'11'; (B18 ii'10'); (A2 ii'12')"""),
    'DIV': ('הוי בוחן', """
B11 1; A3 ii'12'+ii'13'; B18 ii'11'; RT5 r.iii10'
A3 ii'14'; B11 2; B18 ii'12'
B11 3; A3 ii'15'
A3 ii'16'; B11 4
A3 ii'17'; B11 5
A3 ii'18'"""),
    'MOO': ('סין, הירח', """
B11 r1'
B11 r2'
B12 1; B11 r3'
B12 2
B12 3"""),
    'LIT': ('הספן של רחמך', """
A6 ii'2'
A6 ii'3'
A6 ii'4'
A6 ii'5'
A6 ii'6'
A6 ii'7'
A6 ii'8'
A6 ii'9'
A6 ii'10'
A6 ii'11'
A6 ii'12'
A6 ii'13'
A6 ii'14'
A6 ii'15'
A6 ii'16'"""),
    'KIS': ('פיך אשר בו נשקת', """
B5 i'6'
B5 i'7'; A4 iii'11'+iii'12'
B5 i'8'; A4 iii'13'+iii'14'
A4 iii'15'+iii'16'
A4 iii'7'
A4 iii'10'"""),
}
# RT2 whole, line by line, with the lines of its duplicates that fill it
RITUAL_FILL = {
    'i1': '(RT5 r.iii2\')', 'ii4': "RT4 ii1'+ii2'; RT5 r.iii8'", 'ii5': "RT4 ii3'+ii4'; RT5 r.iii9'", 'ii6': "RT4 ii6'",
    'ii7': "RT4 ii7'+ii8'+ii9'; RT5 r.iii11'", 'ii8': "RT4 ii10'+ii11'; RT5 r.iii12'", 'ii9': "RT5 r.iii13'",
    'ii12': "RT5 r.iii17'; RT3 r.iii8'; RT4 r.iii8'; RT7 9'", 'ii11': "RT3 r.iii6'; RT4 r.iii7'; RT7 8'",
    'ii19': "RT5 r.iii25'; RT4 r.iii2'", 'ii20': "RT5 r.iii26'; RT4 r.iii3'", 'ii21': "RT5 r.iii27'; RT4 r.iii4'+r.iii5'",
    'ii22': "RT5 r.iii28'; RT4 r.iii6'+r.iii7'; RT3 r.iii6'; RT7 8'", 'ii23': "RT4 r.iii8'; RT3 r.iii8'; RT7 9'",
    'ii24': "RT4 r.iii9'+r.iii10'; RT5 r.iii31'", 'ii25': "RT4 r.iii12'; RT5 r.iii32'", 'ii26': "RT4 r.iii13'+r.iii14'",
    'ii27': "RT4 r.iii15'+r.iii16'; RT5 r.iii34'", 'ii28': "RT4 r.iii17'+r.iii18'; B12 6", 'ii29': "RT3 r.iv1'; B10 ii'3'",
    'ii30': "RT3 r.iv2'; B10 ii'4'", 'ii31': "RT3 r.iv3'", 'ii32': "RT3 r.iv4'+r.iv5'; B10 ii'5'; B12 r1'+r2'",
    'ii33': "RT3 r.iv6'", 'ii34': "RT3 r.iv7'+r.iv8'", 'ii35': "RT3 r.iv9'", 'ii36': "RT3 r.iv10'", 'ii37': "RT3 r.iv11'+r.iv12'",
    'iii1': "RT3 r.iv12'+r.iv13'", 'iii2': "RT3 r.iv14'", 'iii3': "RT3 r.iv15'+r.iv16'", 'iii4': "RT3 r.iv16'+r.iv17'",
    'iii5': "RT3 r.iv18'+r.iv19'", 'iii6': "RT3 r.iv20'+r.iv21'", 'iii7': "RT3 r.iv22'; A13 i'11'", 'iii8': "RT3 r.iv23'",
    'iii9': "RT3 r.iv24'; RT4 r.iv1'+r.iv2'; A5 r.ii18'", 'iii10': "RT4 r.iv3'; A13 i'4'", 'iii11': "RT4 r.iv4'+r.iv5'",
    'iii12': "RT4 r.iv6'+r.iv7'+r.iv8'+r.iv9'", 'iii13': "RT4 r.iv10'+r.iv11'+r.iv12'", 'iii14': "RT4 r.iv13'+r.iv14'",
    'iii15': "RT4 r.iv15'+r.iv16'", 'iii18': "RT3 r.iii8'; RT4 r.iii8'", 'iii24': "RT5 r.iii5'", 'iii25': "RT5 r.iii6'",
}
RITUAL_TEXT = {'r.iv36': '[…] x.àm šumū(mu.šid.bi) qí-na-a-a-tú 2 […] 152?.àm šumū(mu.šid.bi)'}   # set by hand
RITUAL2 = [f"RT3 ii{n}'" for n in range(5, 14)]      # the third day(?) on RT3, not on RT2

# ---------------------------------------------------------------- the pages
SUB = str.maketrans('0123456789x', '₀₁₂₃₄₅₆₇₈₉ₓ')


def inline(f):
    f = re.sub(r'<sub>(.*?)</sub>', lambda m: re.sub(r'<[^>]+>', '', m.group(1)).translate(SUB), f, flags=re.S)
    f = re.sub(r'<sup>(.*?)</sup>', lambda m: '{' + re.sub(r'<[^>]+>', '', m.group(1)) + '}', f, flags=re.S)
    f = re.sub(r'<em>(.*?)</em>', lambda m: '_' + m.group(1) + '_', f, flags=re.S)      # italics = understood Akkadian
    f = re.sub(r'<br\s*/?>', '\n', f)
    f = html.unescape(re.sub(r'<[^>]+>', '', f)).replace('\xa0', ' ')
    f = re.sub('[\xad\u200e\u200f]', '', f).replace('}{', '')
    return unicodedata.normalize('NFC', re.sub(r'[ \t]+', ' ', f)).strip()


def field(page, name):
    m = re.search(r'field--name-field-' + name + r' [^>]*>\s*<div class="field__label">[^<]*</div>\s*<div class="field__item">(.*?)</div>', page, re.S)
    if not m:
        return []
    out = []
    for x in re.split(r'(<hr[^>]*>|</p>|</li>|</tr>|</h\d>)', m.group(1)):
        if x.startswith('<hr'):
            out.append('----')
        else:
            out += [ln.strip() for ln in inline(x).split('\n') if ln.strip()]
    return out


LAB = re.compile(r"^(r\.\s?)?(?:col\.\s?)?((?:iv|i{1,4}|v)'?)?\s?(\d+'*)(?=[\s\[{⌈⸢]|$)\s*(.*)$")
# typing slips of the page, mended here (a bracket turned round, a superscript not raised, an editor's memo)
FIX = {'(gissu(': '(gissu)', '(ud.da(': '(ud.da)', '_gissu(': '_gissu)', 'ud.da(': 'ud.da)', 'ru-_}ÁR}_-tu': 'ru-tu', 'gug( ': 'gug) ', 'gi[s]su}': 'gi[s]su)',
       '[{n}]{a₄}': '{na₄}', '_aš_{(ras.)}_-pú': '_aš-pú',
       'Check _ūmu__ _again': '', 'munusb': '{munus}b', 'lúaš': '{lú}aš', 'tin.tirki.meš': 'tin.tir{ki.meš}', '; Text: x+u₄': '', '<</dir/e?>>': ''}
APOS = str.maketrans({'’': "'", 'ʼ': "'", '′': "'"})
_MS = {}


def ms(sig):
    """{label: text} and {label: English} of one tablet; reverse lines carry `r.` (column) or `r` (no columns)."""
    if sig in _MS:
        return _MS[sig]
    page = open(os.path.join(SRC, f'node-{NODES[sig]}.html'), encoding='utf-8').read()
    res = []
    for name in ('text', 'translation'):
        d, side, edge, col = {}, '', False, ''
        for ln in field(page, name):
            ln = ln.translate(APOS)
            if name == 'translation':
                ln = ln.replace('_', '')
            low = ln.lower()
            if re.match(r'(rev\b|rev\.)', low):
                side, edge, col = 'r', False, ''
                continue
            if re.match(r'(obv|text$)', low):
                side, edge, col = '', False, ''
                continue
            if re.match(r'(lo|le|left|lower|up|upper)\.? ?(ed|edge)', low) and not re.search(r'\d', ln[:14]):
                edge = 'le' if not low.startswith('up') else 'ue'
                continue
            if re.match(r'(r\. ?)?co[l.]', low):
                edge = False
                continue
            if ln == 'Si 741':
                side = 'b'
            m = LAB.match(re.sub(r"^_?((?:r\. )?[ivx]*'? ?\d+'*)_", r'\1 _', ln))
            if not m or ln == '----':
                continue
            rev, c, n, t = m.groups()
            c = ('iii' if c == 'iiii' else (c or '')).rstrip("'")      # col. i' = i: no tablet has both
            if edge:
                lab = edge + n
            elif c:
                lab = ('r.' if rev or side == 'r' and sig not in ('A7',) else '') + c + n
            else:
                lab = ('r' if rev or side == 'r' else 'b' if side == 'b' else '') + n
            if rev and sig == 'RT5' and lab.endswith('0'):
                continue
            d.setdefault(lab, t)
        if name == 'text':
            for k in d:
                for a, b in FIX.items():
                    d[k] = d[k].replace(a, b)
                d[k] = re.sub(r'(\w)_?\)(_?\{na₄\}[^()]*?)_?[()]', r'\1(\2)', d[k])     # `ašnugallu){na₄}…)`
        res.append(d)
    _MS[sig] = res
    return res


# ---------------------------------------------------------------- words
def tokens(text):
    """[(word as printed without brackets, share of its letters outside brackets)]; gaps are ('…', 0). A sign that SEAL
    does not read as a word (printed plain, not in italics, no hyphen, no dot, no determinative) gets a negative share."""
    t = re.sub(r'\[\d+\]|\[MOU\d\]', '', text)
    t = re.sub(r'\{[^{}]*(ras|erasure|vacat|ḫe-|broken|Text|smaller|scribal)[^{}]*\}?\}|\((?:line continues|vacat|scribal|uninscribed|or:|for:|\(= )[^)]*\)', ' ', t)
    t = re.sub(r'\((?:Text|text|KAxŠÈ)[^)]*\)', '', t)
    t = re.sub(r'\{ +\}', ' ', t)
    t = re.sub(r'\{([?! ]+)\}', lambda m: m.group(1).strip(), t)
    t = re.sub(r'\{([^{}]*?)[?!]+\}', r'{\1}', t).replace('{(sic)}', '').replace('{sic}', '').replace('{+}', '').replace('+}', '}')
    t = re.sub('[⌈⌉⸢⸣]', '', t).replace('{ ', '{').replace('{}', '').replace('{l}[{ú}', '[{lú}').replace('{l}{ú}', '{lú}')
    t = re.sub(r'(?<![-(])…(?!-)|\. ?\. ?\.', ' … ', t)
    out, cur, inside, kept, lost, par, it, read = [], '', False, 0, 0, 0, False, False

    def close():
        nonlocal cur, kept, lost, read
        w = cur.strip()
        if w:
            if re.fullmatch(r'[.…x()?/\-o*ₓ!\[\]]+', w):
                out.append(('…', 0))
            else:
                known = read or '-' in w or re.search(r'\w\.\w', w) or re.match(r'\(?\{(?:d|ki|lú|munus|giš)\}', w)
                out.append((w, kept / max(1, kept + lost) * (1 if known else -1)))
        cur, kept, lost, read = '', 0, 0, False
    for ch in t:
        if ch == '_':
            it = not it
        elif ch == '[':
            inside = True
        elif ch == ']':
            inside = False
        elif ch == ' ' and not par:
            close()
        else:
            par += (ch == '(') - (ch == ')' and par > 0)
            cur += ch
            if ch.isalpha():
                kept, lost, read = kept + (not inside), lost + inside, read or it
    close()
    res = []
    for w in out:
        if w[0] == '…' and res and res[-1][0] == '…':
            continue
        res.append(w)
    return res


def fold(w):
    w = re.sub(r'\([^)]*\)?|\{[^}]*\}?', '', w)
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower().replace('ʾ', '').replace('ʿ', '')) if c.isalpha() and not '₀' <= c <= '₉')
    w = w.replace('e', 'i').replace('q', 'k').replace('ṭ', 't').replace('ḫ', 'h')
    return re.sub(r'(.)\1+', r'\1', w)


def alike(a, b):
    a, b = fold(a), fold(b)
    if not a or not b:
        return False
    return a == b or difflib.SequenceMatcher(None, a, b).ratio() >= (0.72 if min(len(a), len(b)) > 3 else 0.8)


def parts(ref):
    """'(A3 iii'5'+iii'6')' -> ('A3', ["iii5'", "iii6'"])"""
    sig, labs = ref.strip('() ').split(' ', 1)
    return sig, [re.sub(r"^(r\.)?((?:iv|i{1,3}|v))'(?=\d)", r'\1\2', x) for x in labs.split('+')]


def ref_tokens(ref):
    sig, labs = parts(ref)
    d = ms(sig)[0]
    out = []
    for lab in labs:
        if lab not in d:
            raise SystemExit(f'no line {sig} {lab}; it has {" ".join(d)}')
        out += tokens(d[lab])
    return out


def ref_english(ref):
    sig, labs = parts(ref)
    return ' / '.join(ms(sig)[1].get(x, '') for x in labs).strip(' /')


def kept_words(toks):
    return sum(1 for w, k in toks if w != '…' and k >= 0.5)


def compose(refs, lead, given=None):
    """(text, the reference it follows, [(word, kept?, siglum)]) of one composite line."""
    if given:
        return given, refs[0], [(w, w != '…' and k >= 0.5, None) for w, k in tokens('_' + given + '_')]
    full = [r for r in refs if not r.startswith('(')]
    best = max(full, key=lambda r: kept_words(ref_tokens(r)))
    mine = [r for r in full if r.split(' ')[0] == lead]
    base = mine[0] if mine and kept_words(ref_tokens(mine[0])) >= 0.8 * kept_words(ref_tokens(best)) else best
    others = [r for r in sorted(refs, key=lambda r: -kept_words(ref_tokens(r))) if r != base]
    out = []
    for w, k in ref_tokens(base):
        if w == '…' or abs(k) >= 0.5:
            out.append((w, w != '…' and (k > 0 or 'sign'), base.split(' ')[0]))
            continue
        for r in others:
            hit = next((v for v, q in ref_tokens(r) if q >= 0.5 and v != '…' and alike(v, w)), None)
            if hit:
                out.append((hit, True, r.strip('(').split(' ')[0]))
                break
        else:
            out.append((w, False, None))
    s, openb = '', False
    for w, ok, _ in out:
        if not ok and not openb:
            s, openb = s + ' [' + w, True
        elif ok and openb:
            s, openb = s + '] ' + w, False
        else:
            s += ' ' + w
    return (s + (']' if openb else '')).strip(), base, out


def readable(words):
    n = sum(1 for w, _, _ in words)
    ok = sum(0.5 if '?' in w else 1 for w, k, _ in words if k is True)
    return ok >= 2 and ok >= 0.6 * n


def song_lines(code):
    return [[r.strip() for r in ln.split(' | ')[-1].split(';')] for ln in SPEC[code][1].strip().splitlines()]


def overrides(code):
    return [ln.split(' | ')[0][1:] if ln.startswith('=') else None for ln in SPEC[code][1].strip().splitlines()]


def lead_of(code):
    c = {}
    for refs in song_lines(code):
        for r in refs:
            if not r.startswith('('):
                c[r.split(' ')[0]] = c.get(r.split(' ')[0], 0) + kept_words(ref_tokens(r))
    return max(c, key=c.get), c


def song(code):
    lead, _ = lead_of(code)
    return [(f'{code}.{i}', *compose(refs, lead, g), refs) for i, (refs, g) in enumerate(zip(song_lines(code), overrides(code)), 1)]


def ritual():
    """RT2 as itself + its duplicates; columns i–iv, without the lines that keep fewer than two words."""
    d = ms('RT2')[0]
    out = []
    for lab in d:
        if re.fullmatch(r"r\.iv([1-9]|[12]\d|3[0-4])", lab):       # col. iv 1–34: 11 of 34 lines keep two words or more
            continue
        refs = [f'RT2 {lab}'] + [r.strip() for r in RITUAL_FILL.get(lab.replace('r.', ''), '').split(';') if r.strip()]
        t, base, words = compose(refs, 'RT2', RITUAL_TEXT.get(lab))
        if sum(k is True for _, k, _ in words) >= 2:
            out.append((f'RIT.{lab.replace("r.", "")}', t, base, words, refs))
    return out + [(f'RIU.{i}', *compose([r], 'RT3'), [r]) for i, r in enumerate(RITUAL2, 1)]


def taken(code):
    ls = song(code)
    ok = sum(readable(x[3]) for x in ls)
    return ok >= 4 and 2 * ok >= len(ls)


def all_lines():
    return [x for c in SPEC if taken(c) for x in song(c)] + ritual()


def cmd_songs():
    n = 0
    for c in SPEC:
        lead, cnt = lead_of(c)
        ls = song(c)
        ok = sum(readable(x[3]) for x in ls)
        n += len(ls) if taken(c) else 0
        print(f'{c} {"taken   " if taken(c) else "LEFT OUT"} lines {len(ls):3} readable {ok:3}  lead {lead:4} '
              + ' '.join(f'{k}:{v}' for k, v in sorted(cnt.items(), key=lambda x: -x[1])))
    r = ritual()
    print(f'RIT/RIU {len(r)} lines, readable {sum(readable(x[3]) for x in r)}; songs {n} lines; together {n + len(r)}')


def cmd_build():
    with open(os.path.join(SRC, 'base.tsv'), 'w', encoding='utf-8') as f, open(os.path.join(SRC, 'witnesses.txt'), 'w', encoding='utf-8') as g:
        rows = all_lines()
        for lab, t, base, _, refs in rows:
            f.write('\t'.join([lab, t, base + ' | ' + '; '.join(refs), ref_english(base)]) + '\n')
            g.write(f'## {lab}\n' + ''.join(f'  {r}: ' + ' / '.join(ms(parts(r)[0])[0][x] for x in parts(r)[1]).replace('_', '') + '\n' for r in refs) + '\n')
    print(f'base.tsv: {len(rows)} lines')


def cmd_unused():
    used = {(parts(r)[0], x) for c in SPEC for refs in song_lines(c) for r in refs for x in parts(r)[1]}
    used |= {('RT2', x) for x in ms('RT2')[0]} | {('RT3', r.split(' ')[1]) for r in RITUAL2}
    used |= {(parts(r)[0], x) for v in RITUAL_FILL.values() for r in map(str.strip, v.split(';')) for x in parts(r)[1]}
    tot = 0
    for s in NODES:
        for lab, t in ms(s)[0].items():
            tot += 1
            if (s, lab) not in used and kept_words(tokens(t)) >= 2:
                print(f'{s} {lab}: {t}')
    print(f'{len(used)} manuscript lines used of {tot}')


def bare(t):
    """A line without the marks of doubt and erasure, its restored stretches cut out."""
    return re.sub('-+', '-', re.sub(r'\(ras\.\)|[?!{}x_⌈⌉⸢⸣ ]', '', re.sub(r'\[[^\]]*\]', '…', t)))


def cmd_check():
    bad = 0
    for lab, t, base, words, refs in all_lines():
        pool = [v for r in refs for v, q in ref_tokens(r) if abs(q) >= 0.5]
        for w, ok, _ in words:
            raw = '…'.join(bare(ms(parts(r)[0])[0][x]) for r in refs for x in parts(r)[1])
            if ok and w not in pool and bare(w) not in raw:
                print(f'{lab}: `{w}` is preserved on no named tablet')
                bad += 1
            if not ok and w != '…' and any(alike(w, v) for v in pool):
                print(f'{lab}: note: `[{w}]` looks like a preserved word')
    assert tokens('_[ab-ba] c[d-e]f_ x x')[0] == ('ab-ba', 0.0) and tokens('_[ab-ba] c[d]ef_ x x')[1][1] > 0.5
    assert bare('[a] si-par-{x{(ras.)}}-⌈ru?⌉-a') == '…si-par-ru-a'
    assert alike('e-muq-ti', 'e-muq-tu₄') and not alike('kalbu', 'bābu')
    print(f'check: {bad} problem(s)')
    return bad


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == 'labels':
        print(' '.join(ms(a[1])[0]))
        print('EN:', ' '.join(ms(a[1])[1]))
    else:
        sys.exit({'build': cmd_build, 'songs': cmd_songs, 'unused': cmd_unused, 'check': cmd_check}[a[0]]())
