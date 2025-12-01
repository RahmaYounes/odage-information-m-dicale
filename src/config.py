from pathlib import Path

# ════════════════════ TYPES D’ENTITÉS (pour le gold standard) ════════════════════
# IMPORTANT : ces labels doivent correspondre à ceux définis dans Label Studio
ENTITY_TYPES = [
    "SYMPTOME",
    "PATHOLOGIE",
    "ACTE_CHIRURGICAL",
    "ANTECEDENT",
    "PARAMETRE_CLINIQUE",
    "EVENEMENT"
]

# ════════════════════ CHEMINS PRINCIPAUX ════════════════════
BASE_DIR = Path(__file__).resolve().parent.parent

# Nom du fichier principal (sans extension)
FILE_NAME = "resume_sortie"

# Fichier texte contenant le résumé de sortie médical à analyser
DATA_PATH = BASE_DIR / "input" / f"{FILE_NAME}.txt"

# Répertoires d'entrée et de sortie
OUTPUT_DIR = BASE_DIR / "output"
INPUT_DIR = BASE_DIR / "input"

# Prédictions générées par GLiNER
PRED_PATH = OUTPUT_DIR / f"{FILE_NAME}_predictions.json"

# Fichier gold standard généré par Label Studio (annotation manuelle)
TRUE_PATH = INPUT_DIR / f"{FILE_NAME}_gold_standard.json"

# Fichier contenant la terminologie SNOMED + LOINC
NOMENCLATURE_PATH = INPUT_DIR / "nomenclature.json"

# ════════════════════ MODÈLES NER ════════════════════
# Liste de modèles NER disponibles pour la partie 1
MODELS = [
    {"name": "urchade/gliner_small", "backend": "gliner"},
    {"name": "numind/NuNER-large", "backend": "nunER"},
    {"name": "GAIR/uniner-base", "backend": "uniner"},
]

# Modèle plus léger si besoin
SMALL_GLINER = "knowledgator/gliner-bi-small-v1.0"

# Seuil minimal de confiance pour accepter une prédiction
THRESHOLD = 0.6

# ════════════════════ COULEURS POUR VIZ (entités vraies vs prédites) ════════════════════
PRED_COLORS = [
    "#85C1E9", "#FF6961", "#F8C471", "#77DD77",
    "#CBAACB", "#FFB347", "#AEC6CF", "#CFCFC4"
]

TRUE_COLORS = [
    "#557388", "#BE8787", "#B9770E",
    "#228B22", "#D296D2", "#FF8C00",
    "#779ECB", "#808080"
]
