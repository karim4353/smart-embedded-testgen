import re
from pathlib import Path

def parse_spec(path):
    """Simple spec parser: returns extracted entities like signals, thresholds, modes."""
    p = Path(path)
    if not p.exists():
        return {'error':'spec not found', 'path': str(p)}
    text = p.read_text(encoding='utf-8')
    # naive regex extraction
    signals = re.findall(r"\b([A-Za-z_][A-Za-z0-9_]{2,})\b", text)
    thresholds = re.findall(r"([0-9]+(?:\.[0-9]+)?)\s*(?:V|v|volts|%|deg|C|ms)", text)
    modes = re.findall(r"\b(mode_[A-Za-z0-9]+)\b", text, re.IGNORECASE)
    # dedupe
    signals = sorted(set(signals))[:30]
    thresholds = thresholds[:10]
    modes = sorted(set([m.lower() for m in modes]))
    return {'signals': signals, 'thresholds': thresholds, 'modes': modes}
