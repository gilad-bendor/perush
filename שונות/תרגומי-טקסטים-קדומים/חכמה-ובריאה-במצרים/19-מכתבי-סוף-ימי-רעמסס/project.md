# Project 19: The Late Ramesside Letters (`מכתבי סוף ימי רעמסס`)

## Scope (Round 10 run 3, 2026-12-21)
Every letter AED dates to Ramesses XI (61 records with text, 1,037 lines; KEYs LR1 1–15, LR2 16–37, LR3 38–61): the
archive of the necropolis scribe Dhutmose (Tjaroy), his son Butehamun and their families, the general and viceroy of
Kush Piankh, and their correspondents, at Thebes and in Nubia, c. 1080–1070 BCE (the "Renaissance" era, year 6–10 and
after). Late Egyptian.

## Base text
AED-TEI (TLA 2018, CC BY-SA 4.0; the "bbawbriefe" records, ed. I. Hafemann), `../sources/AED-TEI/LRL--Late-Ramesside-Letters/`.
The order and our numbers: `../renderings.md` §15.1 (`LR_ORDER` in `../egypt_tools.py`).

### Concordance (our no. – papyrus – Černý 1939 page – Wente 1967 page – TLA id)
(generated from `LR_ORDER`; Černý's order, then the letters published later)

| No. | Papyrus | Černý 1939 p. | Wente 1967 p. | TLA id |
|---|---|---|---|---|
| 1 | pLeiden I 369 | 1 | 19 | XQIBKZICNBHLNKFCY3OQOZ7IXY |
| 2 | pBN 199.5-9+196.V+198.IV | 5 | 21 | BO3UM7W6A5EF5NLC2GVPSZSODY |
| 3 | pTurin 1972 | 7 | 24 | VR47O7E6QBFKXHIGUDTB24XO7A |
| 4 | pLeiden I 370 | 9 | 27 | KLYLW4LBA5GANHF4YGZN23ZEW4 |
| 5 | pGriffith (pAshmolean 1945.93) | 12 | 32 | HT5NT5XWFRC75P3Z2IJZREZ6PQ |
| 6 | pBN 197.IV | 13 | 32 | L4H7G4Z5TFA6TIULI5REUZC36A |
| 7 | pGeneva D 407 | 13 | 33 | H257VVDYLFCS5JG5L62R3YOKM4 |
| 8 | pGeneva D 407 (receipt) | 13 | 33 | CTLKU4K3SBGMRPEE5ZSDGNUM5Y |
| 9 | pBM 10326 | 17 | 37 | 2T4IOR3NSJF77JOUK37I4EZC6E |
| 10 | pBN 196.II | 21 | 42 | ZPYHBZYCQJBTBJDPAR7LKICGV4 |
| 11 | pBN 197.II | 22 | 43 | SKUAN2UWBNAPFPNOQJZNJFBOIM |
| 12 | pBerlin 10494 | 23 | 44 | 2GLER46REVGX3AMOGOT64MDKHQ |
| 13 | pTurin s.n./1 | 24 | 45 | BLMW24HE3ZER5FWQVE3ZQOSAKQ |
| 14 | pBM 10417 | 27 | 46 | TA2CTRHBXBHB3MX3OTRD576J3Y |
| 15 | pPhillipps | 28 | 46 | PELPOARYUVBJRJ43M5W6LMRPEA |
| 16 | pTurin 1971 | 31 | 49 | 6JVF4X6D6NBYJHLVXKYA2GLH7M |
| 17 | pGeneva D 192 | 33 | 51 | 3VB5M3QJMNDAPKUUM3M236Z53I |
| 18 | pBN 197.III | 34 | 52 | 6VZND2OIUZAIPE7TKXSU62EW44 |
| 19 | pBN 197.V | 35 | 52 | IKFFT3UH7BHPBLA4M4ZDN5SJ4I |
| 20 | pBN 196.I | 35 | 52 | 4TZGLHDHDBF35AQG4V7B3B2JX4 |
| 21 | pBerlin 10487 | 36 | 53 | P66LILDF5VH47KXWC4C3DYJ3CY |
| 22 | pTurin 1975 | 37 | 54 | 6RHSW5QAONHUJCVLC7WGNVU4DQ |
| 23 | pBM 10300 | 37 | 55 | ZLGJNRVFVBCVDJKUELMMIIE7NM |
| 24 | pTurin 1974+1945 | 39 | 56 | XA7LQXV4RNCHHIUMNYJTVHBTGI |
| 25 | pBN 196.IV | 40 | 56 | U2YBJVTO2JHPVL22ITWCTKYCTA |
| 26 | pGeneva D 187 | 41 | 57 | 7JLG7KMGTFD6PJACQLU5J23HLE |
| 27 | pTurin 1979 | 42 | 58 | GVI4GIKRDBD5FHUTRPSBSKK7NU |
| 28 | pBM 10433 | 43 | 59 | QCTCDOMISVH2VDMDGMVENMCPA4 |
| 29 | pBM 10375 | 44 | 59 | QBCSH4W6YBCIVGNRZOGAZHDPQU |
| 30 | pBM 10284 | 48 | 65 | IKSWRDYLOBEDPFXIZUNNAGTIPE |
| 31 | pBM 10100 | 50 | 65 | IGJLORBF4RDTZKMHGZXWZYNC2Y |
| 32 | pBN 196.III | 51 | 67 | TDEQNJW245DFLENYG43WTTZY44 |
| 33 | pBN 199.I | 53 | 68 | COLXNF4NWVHUHFQ6FLRLDQ5WAI |
| 34 | pBerlin 10488 | 53 | 69 | JQD5XCLYJNGZLIW6BPXF7CKQCI |
| 35 | pBerlin 10489 | 54 | 69 | KXC2KXQ2NZC5TEPWU6Q6QODUYQ |
| 36 | pBM 10412 | 55 | 70 | B6ZCNVVD5ZCDPOVS4AHHDJWAYU |
| 37 | pGeneva D 191 | 57 | 71 | 3FSGXM3IOZENPCOPVZFDB7ORZM |
| 38 | pTurin s.n./2 | 60 | 74 | QYVVNBW7IZDXJPXHASETYBAQFY |
| 39 | pTurin 2021 vs. | 61 | 75 | FSACTRURMVDH7KM25MTTSDLHGM |
| 40 | pTurin 2069 | 61 | 75 | XG7OFUBDV5H5NIMHLNCOFX3WSM |
| 41 | pCairo 58061 | 62 | 75 | 7E2MEWCE2VDIBGOWP5T7RTWWPU |
| 42 | pBN 197.VI | 64 | 76 | EPLWMEFTJJAPXMQPDDHES667OI |
| 43 | pBournemouth 17/1931 vs. | 65 | 77 | S6HCT6AVMRE5ZDXYA7QAC2HCCU |
| 44 | pBournemouth 17/1931 | 65 | 77 | GSZWU6DPNJEVLGHYP2VSJWVGVE |
| 45 | pBN 198.I | 65 | 78 | V4M2I6L475EDBF4HINRWTGFGWE |
| 46 | pBN 198.II | 67 | 81 | 6O6VXXIJQFH7VMEZR7Y4ABGVJY |
| 47 | pBN 198.III | 68 | 79 | ESP34Y3VTNBLROIJ56JQDI7EEU |
| 48 | pBN 199.III | 70 | 82 | VFRZRO7Z6JFDXPQ5MIXZY2EECA |
| 49 | pBN 199.IV | 71 | 83 | Z2ELMX2YEJCUBMNYPKERZCNZCM |
| 50 | pTurin 2026 | 71 | 83 | 7RJDO7MA6ZBI5MPBT2CTXL4BSQ |
| 51 | pBM EA 75017 (Bankes II) | – | – | 5YRQVAKUCVCBJDC3UK43DHNZBI |
| 52 | pBM EA 75025 (Bankes) | – | – | AF6KNMHK4RF5HBT6VFKBLDXVOU |
| 53 | pBM EA 75020 (Bankes) | – | – | 3BK3LBCT2JBQHLR7VX2D4TXHVA |
| 54 | pBM EA 75021 (Bankes) | – | – | A6SC75XYXNDTNA4RFMYDLJN5KA |
| 55 | pBM EA 75019+10302 (Bankes) | – | – | FIX5SHZLFZFBLPTDM5PLPBQWJM |
| 56 | pBM 10411 | – | – | T2FLXFJCLNGPNE66MEVDBJERGE |
| 57 | pBM 10419 | – | – | R2HMDJLSUFHQJFTOBYSXP3UZPA |
| 58 | pBM 10440 | – | – | ICIOXTCPNNCHZESUQWULNN2VQU |
| 59 | pBM 10190 | – | – | JI4AG5GZIFCJHO5WEBOUIA7QAI |
| 60 | pLouvre 3169 | – | – | 2UL2JJDAKRFXPHWPO2MLLXZUKM |
| 61 | pTurin 1896 | – | – | 67NHTAMXEJFOVNVQPPO2FLRJ3Q |

## What to look for (check the transliteration)
- The formulas of greeting and prayer, the news of the sick, the grain and the rations, the soldiers, the oracles of
  Amun, the robbery of the tombs, the order of Piankh to kill two Medjay-policemen secretly (our 21, 34, 35), the wives
  who run the household while the men are away.
- Bible: letters are unguarded voices; contacts are few (the greeting formulas ↔ the Lachish and Arad letters and
  `שָׁלוֹם` greetings, 1 Sam 25:6; the secret order ↔ 2 Sam 11:14–15, the letter of David to Joab) – motifs, said so.

## Parallels index
