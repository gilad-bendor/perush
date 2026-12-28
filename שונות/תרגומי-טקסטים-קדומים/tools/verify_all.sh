#!/bin/bash
# verify_all.sh [REGEX] – every corpus's verifier and selftest, four at a time (about a minute for all).
# REGEX picks checks by name (e.g. 'egypt|dossier'). Prints exit code, name, last line; the full logs go to a new temp
# folder, named at the end. Exit 1 if an unexpected check fails. A name ending in * fails since eBL changed its edition
# (Etana OBM.13, Erra I, Maqlu VII 31 / RT 170'): compare its log, never re-base. VD2 is left out while its CAB base is not on disk.
# A new corpus: add its lines to the list below. Bible quotations: tools/check_bible_quotes.py, separately.
cd "$(dirname "$0")/.." || exit 2
OUT=$(mktemp -d); export OUT
VEDIC=$(python3 -I -B -c "
import importlib.util, os
s = importlib.util.spec_from_file_location('v', 'הוודה-והאווסטה/vedic_tools.py'); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
print(*[k for k in v.UNITS if k != 'VD2' or os.path.exists('sources/CAB/vd_2.tsv')])")
RES=$(grep -E "^[^	]*(${1:-.})[^	]*	" <<'LIST' | sed "s/@VEDIC/$VEDIC/" | xargs -d '\n' -P 4 -I{} bash -c 'n="${1%%	*}"; timeout 280 python3 -I -B ${1#*	} > "$OUT/$n.log" 2>&1; echo "$?	$n	$(grep . "$OUT/$n.log" | tail -1 | cut -c1-110)"' _ {} | sort -k2
gilg	אפוס-גילגמש/verify.py --strict
bilg	אפוס-גילגמש/bilgames_tools.py verify all --strict
wisdom	ספרות-החכמה-והצדיק-הסובל/wisdom_tools.py verify --strict
lam-LU	קינות-על-ערים/lament_tools.py verify LU --strict
lam-CA	קינות-על-ערים/lament_tools.py verify CA --strict
lam-LSU	קינות-על-ערים/lament_tools.py verify LSU --strict
lam-LNI	קינות-על-ערים/lament_tools.py verify LNI --strict
lam-LER	קינות-על-ערים/lament_tools.py verify LER --strict
temple	כתבי-לגש/temple_tools.py verify GU --strict
lagash	כתבי-לגש/lagash_tools.py verify all --strict
lagash-self	כתבי-לגש/lagash_tools.py selftest
neth-IS	העולם-התחתון/netherworld_tools.py verify IS --strict
neth-IN	העולם-התחתון/netherworld_tools.py verify IN --strict
neth-NE	העולם-התחתון/netherworld_tools.py verify NE --strict
neth-GEN	העולם-התחתון/netherworld_tools.py verify GEN --strict
neth-DD	העולם-התחתון/netherworld_tools.py verify DD --strict
neth-DGA	העולם-התחתון/netherworld_tools.py verify DGA --strict
neth-IBL	העולם-התחתון/netherworld_tools.py verify IBL --strict
neth-ER*	העולם-התחתון/netherworld_tools.py verify ER --strict
kings-EA	אגדות-מלכים/kings_tools.py verify EA --strict
kings-SB	אגדות-מלכים/kings_tools.py verify SB --strict
kings-ET*	אגדות-מלכים/kings_tools.py verify ET --strict
kings-CL	אגדות-מלכים/kings_tools.py verify CL --strict
kings-LC	אגדות-מלכים/kings_tools.py verify LC --strict
kings-LZ	אגדות-מלכים/kings_tools.py verify LZ --strict
kings-ES	אגדות-מלכים/kings_tools.py verify ES --strict
kings-AN	אגדות-מלכים/kings_tools.py verify AN --strict
kings-AK	אגדות-מלכים/kings_tools.py verify AK --strict
kings-RE	אגדות-מלכים/kings_tools.py verify RE --strict
kings-ID	אגדות-מלכים/kings_tools.py verify ID --strict
ur3	אגדות-מלכים/ur3_tools.py verify all --strict
akkade	אגדות-מלכים/akkade_tools.py verify all --strict
akkade-self	אגדות-מלכים/akkade_tools.py selftest
kol	קולות-היום-יום/kol_tools.py verify LOVE PROV LET ELE DLL --strict
dll-base	קולות-היום-יום/dll_base.py check
prophecy	נבואה-ומלכות/prophecy_tools.py verify --strict
maqlu*	כשפים-ולחשים/maqlu_tools.py verify --strict
canon	קנון-בית-הטבלה/canon_tools.py verify all
incant	כשפים-ולחשים/incant_tools.py verify all --strict
incant-self	כשפים-ולחשים/incant_tools.py selftest
rites-base	כשפים-ולחשים/rites_base.py check
hymn	הימנונות-ותפילות-אכדיים/hymn_tools.py verify all --strict
hymn-self	הימנונות-ותפילות-אכדיים/hymn_tools.py selftest
myth	מיתוסים-שומריים/myth_tools.py verify all --strict
myth-self	מיתוסים-שומריים/myth_tools.py selftest
inana	הימנוני-אינאנה-ושיריה/inana_tools.py verify all --strict
inana-self	הימנוני-אינאנה-ושיריה/inana_tools.py selftest
zhou	סין-של-תקופת-הברונזה/zhou_tools.py verify all --strict
zhou-self	סין-של-תקופת-הברונזה/zhou_tools.py selftest
pali	הבודהיזם-הקדום/pali_tools.py verify all --strict
pali-self	הבודהיזם-הקדום/pali_tools.py selftest
prakrit	כתבי-הפראקריט/prakrit_tools.py verify all --strict
prakrit-self	כתבי-הפראקריט/prakrit_tools.py selftest
egypt	חכמה-ובריאה-במצרים/egypt_tools.py verify --strict
egypt-self	חכמה-ובריאה-במצרים/egypt_tools.py selftest
ebers-check	חכמה-ובריאה-במצרים/ebers_tables.py check
ebers-self	חכמה-ובריאה-במצרים/ebers_tables.py selftest
chuci	שירי-הדרום-של-סין/chu_tools.py verify all --strict
chuci-self	שירי-הדרום-של-סין/chu_tools.py selftest
masters	חכמי-סין-העתיקה/masters_tools.py verify all --strict
masters-self	חכמי-סין-העתיקה/masters_tools.py selftest
hesiod	הסיודוס/hesiod_tools.py verify --strict
hesiod-self	הסיודוס/hesiod_tools.py selftest
greek-law	חוק-ומוות-ביוון/greek_law_tools.py verify --strict
greek-law-self	חוק-ומוות-ביוון/greek_law_tools.py selftest
luwian	כתבי-כרכמיש-ושכנותיה/luwian_tools.py verify --strict
luwian-self	כתבי-כרכמיש-ושכנותיה/luwian_tools.py selftest
persian	כתבי-המלכים-הפרסיים/persian_tools.py verify --strict
persian-self	כתבי-המלכים-הפרסיים/persian_tools.py selftest
edda	האדה-השירית/edda_tools.py verify --strict
edda-self	האדה-השירית/edda_tools.py selftest
ugarit	מיתוסים-אוגריתיים/ugarit_tools.py verify --strict
dossier	מיתוסים-אוגריתיים/3-תיק-היום-החמישי/dossier_tools.py verify --strict
hittite	tools/hittite_tools.py verify --strict
hittite-self	tools/hittite_tools.py selftest
stone	מילים-באבן/stone_tools.py verify --strict
stone-self	מילים-באבן/stone_tools.py selftest
aramaic	ארמית-מיב/aramaic_tools.py verify --strict
enuma	סיפורי-הבריאה-המסופוטמיים/1-אנומה-אליש/verify.py
creation2	סיפורי-הבריאה-המסופוטמיים/2-טקסטי-בריאה-ועדן/verify.py
est	חוקים-ובריתות/1-אמנת-הירושה-של-אסרחדון/verify.py
hammurabi	חוקים-ובריתות/2-חוקי-חמורבי/verify.py
sum-3	סיפורי-הבריאה-המסופוטמיים/sumerian_tools.py verify 3 --strict
sum-4	סיפורי-הבריאה-המסופוטמיים/sumerian_tools.py verify 4 --strict
sum-5	סיפורי-הבריאה-המסופוטמיים/sumerian_tools.py verify 5 --strict
sum-6	סיפורי-הבריאה-המסופוטמיים/sumerian_tools.py verify 6 --strict
sum-7	סיפורי-הבריאה-המסופוטמיים/sumerian_tools.py verify 7 --strict
laws-LE	חוקים-ובריתות/laws_verify.py LE
laws-LI	חוקים-ובריתות/laws_verify.py LI
laws-UN	חוקים-ובריתות/laws_verify.py UN
laws-MAL	חוקים-ובריתות/laws_verify.py MAL
laws-MALB	חוקים-ובריתות/laws_verify.py MALB
avesta	האווסטה/avesta_tools.py verify
avesta-self	האווסטה/avesta_tools.py selftest
control-self	האווסטה/control_check.py selftest
vedic	הוודה-והאווסטה/vedic_tools.py verify @VEDIC --strict
vedic-self	הוודה-והאווסטה/vedic_tools.py selftest
LIST
)
echo "$RES"; echo "logs: $OUT"
! grep -qvE '^0	|^[0-9]+	[^	]*\*	' <<< "$RES"
