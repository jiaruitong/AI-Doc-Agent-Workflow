from pathlib import Path
from typing import Union
import pandas as pd
from docx import Document


def load_text(path: Union[str, Path]) -> str:
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".txt" or suffix == ".md":
        return path.read_text(encoding="utf-8")
    if suffix == ".docx":
        doc = Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    if suffix in {".xlsx", ".xls"}:
        df = pd.read_excel(path)
        return df.to_csv(index=False)
    raise ValueError(f"Unsupported file type: {suffix}")
