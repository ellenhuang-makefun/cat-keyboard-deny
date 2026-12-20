import os
import shutil
from pathlib import Path

here = Path(__file__).resolve().parent
source = here / "entry.png"
target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
target_dir.mkdir(parents=True, exist_ok=True)
target = target_dir / "entry.png"
shutil.copyfile(source, target)
print(target)
