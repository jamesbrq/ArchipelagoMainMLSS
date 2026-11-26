"""Addresses of main.dol symbols, for the patcher and the client.

main.dol is rebuilt from the decomp with the mod linked in, so code and data can sit at other
addresses than in the vanilla game (dead-stripping, other versions). Rom.py and the client use these
symbols plus offsets instead of fixed numbers. data/dol_symbols.json is generated from the build's
MarioSt.elf by ttyd-decomp ap/tools/dol_symbols.py (keys in data/dol_symbols.keys).
"""

import json
import pkgutil
import struct
from typing import Union
import io

# Supported releases: game id -> its data directory (US's is data/ itself). ttyd-decomp ap/tools/ship.py --version
# writes each one's main.dol patch, REL patches, unit packs and symbols.
VERSIONS = {"G8ME01": "data", "G8MP01": "data/G8MP01", "G8MJ01": "data/G8MJ01"}
_TABLES = {}
_current = "G8ME01"


def _table(version: str) -> dict:
    if version not in _TABLES:
        raw = json.loads(pkgutil.get_data(__name__, f"{VERSIONS[version]}/dol_symbols.json").decode("utf-8"))
        _TABLES[version] = {key: int(value, 16) for key, value in raw["symbols"].items()}
    return _TABLES[version]


def set_version(version: str) -> None:
    """The release dol_addr answers for by default (the client sets it from the running game's id)."""
    global _current
    if version not in VERSIONS:
        raise ValueError(f"unsupported game version {version}")
    _current = version


def current_version() -> str:
    return _current


def dol_addr(key: str, offset: int = 0, version: str = None) -> int:
    """RAM address of a main.dol symbol ("name" for globals, "source:name" for statics) plus offset, in version
    (default: set_version's, US unless set)."""
    return _table(version or _current)[key] + offset


def dol_file_offset(dol: Union[bytes, io.BytesIO], address: int) -> int:
    """File offset of a RAM address in a DOL image, from its section table."""
    if isinstance(dol, io.BytesIO):
        pos = dol.tell()
        dol.seek(0)
        header = dol.read(0x100)
        dol.seek(pos)
    else:
        header = dol[:0x100]
    offsets = struct.unpack_from(">18I", header, 0)
    addresses = struct.unpack_from(">18I", header, 0x48)
    sizes = struct.unpack_from(">18I", header, 0x90)
    for off, addr, size in zip(offsets, addresses, sizes):
        if size and addr <= address < addr + size:
            return off + address - addr
    raise ValueError(f"0x{address:08X} is in no section of main.dol")
