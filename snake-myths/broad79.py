"""Broad, Sutherland and Coulter 1979, Toxicon 17(6):661-664, as printed.

Transcribed from the paper itself in December 2026, after fifteen months in which
this book cited it from compilations. Table 1 is subcutaneous LD50 in 18-21 g
mice, in two diluents, with 95 per cent confidence limits. Table 2 is the
authors' own arithmetic turning yields into counts of mouse lethal doses.

Names are as the paper prints them. Parademansia microlepidotus is now Oxyuranus
microlepidotus; Enhydrina schistosa is now Hydrophis schistosus; Austrelaps
superba is now A. superbus; Cryptophis nigrescens was then Rhinoplocephalus.
"""

# (binomial, common name, saline, saline 95% CI, BSA, BSA 95% CI)
TABLE1 = [
 ("Parademansia microlepidotus", "Small-scaled snake",     0.025, "0.020-0.029", 0.010, "0.007-0.014"),
 ("Pseudonaja textilis",         "Brown snake",            0.053, "0.041-0.065", 0.041, "0.033-0.051"),
 ("Oxyuranus scutellatus",       "Taipan",                 0.099, "0.081-0.123", 0.064, "0.052-0.078"),
 ("Notechis scutatus",           "Tiger snake",            0.118, "0.095-0.146", 0.118, "0.088-0.157"),
 ("Notechis ater niger",         "Reevesby Island Tiger snake", 0.131, "0.107-0.163", 0.099, "0.083-0.120"),
 ("Enhydrina schistosa",         "Beaked sea snake",       0.164, "0.149-0.185", 0.173, "0.144-0.210"),
 ("Notechis ater occidentalis",  "Western Australian Tiger snake", 0.194, "0.161-0.234", 0.124, "0.102-0.152"),
 ("Notechis ater serventyi",     "Chappell Island Tiger snake", 0.338, "0.278-0.414", 0.271, "0.220-0.335"),
 ("Acanthophis antarcticus",     "Death adder",            0.400, "0.336-0.472", 0.338, "0.278-0.413"),
 ("Pseudonaja nuchalis",         "Gwardar",                0.473, "0.393-0.570", 0.338, "0.271-0.423"),
 ("Austrelaps superba",          "Australian Copperhead",  0.560, "0.448-0.700", 0.500, "0.415-0.605"),
 ("Naja naja",                   "Indian Cobra",           0.565, "0.450-0.705", 0.500, "0.415-0.605"),
 ("Pseudonaja affinis",          "Dugite",                 0.660, "0.550-0.800", 0.560, "0.505-0.620"),
 ("Pseudechis papuanus",         "Papuan black snake",     1.09,  "0.865-1.35",  1.36,  "1.23-1.51"),
 ("Hoplocephalus stephensii",    "Yellow banded snake",    1.36,  "1.12-1.66",   1.44,  "1.27-1.63"),
 ("Tropidechis carinatus",       "Rough scaled snake",     1.36,  "1.19-1.56",   1.09,  "0.980-1.21"),
 ("Ophiophagus hannah",          "King Cobra",             1.80,  "1.50-2.18",   1.91,  "1.55-2.37"),
 ("Pseudechis guttatus",         "Blue-Bellied black snake", 2.13, "1.79-2.51",  1.53,  "1.24-1.89"),
 ("Pseudechis colletti",         "Collett's snake",        2.38,  "2.08-2.74",   None,  None),
 ("Pseudechis australis",        "King brown snake",       2.38,  "1.93-2.92",   1.91,  "1.57-2.33"),
 ("Pseudechis porphyriacus",     "Red-Bellied black snake", 2.52, "2.09-3.04",   2.53,  "2.05-3.14"),
 ("Cryptophis nigrescens",       "Small-Eyed snake",       2.67,  "2.40-2.96",   None,  None),
 ("Crotalus adamanteus",         "Eastern Diamond-Back Rattlesnake", 11.4, "9.10-14.25", 7.70, "6.30-9.40"),
 ("Demansia olivacea",           "Spotted snake",          14.2,  ">14.2",       None,  None),
 ("Bothrops atrox",              "Barba amarilla",         27.8,  ">27.8",       None,  None),
]

# (species, average yield mg, source, total LD50 doses, max yield mg, source, total doses)
TABLE2 = [
 ("P. microlepidotus", 44,  "Broad et al., in press", 217821, 110, "Broad et al., in press", 544554),
 ("O. scutellatus",    120, "Campbell, 1967",          94488, 400, "Campbell, 1967",         314961),
 ("P. textilis",       2,   "Worrell, 1970",            2469,  67, "Kellaway, 1931",          82716),
 ("N. scutatus",       35,  "Worrell, 1970",           14893, 189, "Freeman and Kellaway, 1934", 80426),
 ("N. ater serventyi", 75,  "Worrell, 1970",           13838, 388, "Kellaway and Thomson, 1932", 71587),
 ("N. naja",           169, "Deoras, 1971",            16900, 610, "Minton and Minton, 1969", 61000),
 ("A. antarcticus",    78,  "Fairley and Splatt, 1929", 11538, 236, "Fairley and Splatt, 1929", 34911),
 ("O. hannah",         421, "Ganthavorn, 1969",        11050, None, "Minton, 1974 suggests 500", 13123),
 ("C. adamanteus",     410, "Brown, 1973",              2662, 848, "Brown, 1973",              5505),
]

METHOD = dict(
    strain="Commonwealth Serum Laboratories white Swiss mice, either sex",
    weight="18-21 g",
    route="subcutaneous, into the flank, 0.2 ml",
    stock="5 mg/ml in 0.85% saline, stored at -20 C",
    diluents="0.85% saline, or 0.1% bovine serum albumin in 0.85% saline",
    levels="five dose levels at a dilution interval of 1:1.25",
    per_level="four mice",
    read_at="48 hours",
    total_mice="about 5000",
    statistic="Spearman-Karber (Finney, 1964)",
)

# The species this book ranks that do not appear in Table 1 at all.
NOT_IN_BROAD = [
    "Dubois' sea snake", "Yellow-bellied sea snake", "Peron's sea snake",
    "Black-banded sea krait", "Many-banded krait", "Malayan krait", "Common krait",
    "Banded krait", "Russell's viper", "Monocled cobra", "Cape cobra", "Black mamba",
    "Saw-scaled viper",
]
