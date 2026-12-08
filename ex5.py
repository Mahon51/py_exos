import json
import logging
import shutil
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s : %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("backup.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)


def backup_items(config_path: Path = Path("config.json")) -> None:
    """Sauvegarde les fichiers et dossiers de config.json"""
    try:
        with config_path.open("r", encoding="utf-8") as f:
            config = json.load(f)
    except (OSError, json.JSONDecodeError):
        logger.exception("Impossible de charger la configuration %s", config_path)
        return

    destination = Path(config.get("destination", "backup_out"))
    sources = config.get("sources", [])

    try:
        destination.mkdir(parents=True, exist_ok=True)
    except OSError:
        logger.exception("Impossible de créer la destination %s", destination)
        return

    for raw_path in sources:
        src = Path(raw_path)
        target = destination / src.name

        try:
            if src.is_file():
                shutil.copy2(src, target)
                logger.info("Fichier sauvegardé : %s -> %s", src, target)
            elif src.is_dir():
                shutil.copytree(
                    src,
                    target,
                    dirs_exist_ok=True,
                    ignore=shutil.ignore_errors,
                )
                logger.info("Répertoire sauvegardé : %s -> %s", src, target)
            else:
                logger.warning("Élément introuvable : %s", src)
        except PermissionError:
            logger.warning("Permission refusée pour : %s", src)
        except OSError:
            logger.exception("Erreur lors de la sauvegarde de : %s", src)


if __name__ == "__main__":
    backup_items()