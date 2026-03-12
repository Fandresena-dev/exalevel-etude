from __future__ import annotations
import json
import re
import unicodedata
from pathlib import Path
from difflib import get_close_matches
from typing import Any, Dict, List, Optional

def _norm(s: str) -> str:
    """Normalisation tolérante (accents, casse, ponctuation)."""
    s = s.strip().lower()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))  # supprime accents
    s = re.sub(r"[^a-z0-9]+", " ", s)  # remplace tirets/ponctuation par espace
    return " ".join(s.split())

class CountryCatalog:
    def __init__(self, data: Dict[str, Any], data_file: Optional[Path] = None):
        self.__data_file = data_file  # utile pour debug
        # tri systématique par nom (ordre alphabétique, robuste aux accents)
        self._countries = sorted(list(data.get("countries", [])), key=lambda c: _norm(c.get("name", "")))
        self._regions = list(data.get("regions", []))

        # index rapides
        self._by_alpha2 = {c["alpha2"].upper(): c for c in self._countries if "alpha2" in c}
        self._by_alpha3 = {c["alpha3"].upper(): c for c in self._countries if "alpha3" in c}
        self._by_name_norm = {_norm(c["name"]): c for c in self._countries if "name" in c}

        # alias -> pays
        self._by_alias_norm: Dict[str, Dict[str, Any]] = {}
        for c in self._countries:
            for alias in c.get("aliases", []):
                self._by_alias_norm[_norm(alias)] = c

        # index régions
        self._regions_by_code = {r["code"].upper(): r for r in self._regions if "code" in r}
        self._regions_by_name_norm = {_norm(r["name"]): r for r in self._regions if "name" in r}
        for r in self._regions:
            for alias in r.get("aliases", []):
                self._regions_by_name_norm[_norm(alias)] = r

    @classmethod
    def from_file(cls, path: str | Path) -> "CountryCatalog":
        path = Path(path)
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls(data, data_file=path)

    @classmethod
    def default(cls) -> "CountryCatalog":
        """
        Charge data/countries_catalog.json (dossier data au même niveau que app/).
        """
        # __file__ = .../app/<ton_module>/countries_catalog.py
        app_dir = Path(__file__).resolve().parents[1]   # .../app
        project_root = app_dir.parent                   # ...
        data_file = project_root / "data" / "countries_catalog.json"
        return cls.from_file(data_file)

    # === Equivalents à pycountry ===

    def get_by_alpha2(self, code: str) -> Optional[Dict[str, Any]]:
        return self._by_alpha2.get(code.upper())

    def get_by_alpha3(self, code: str) -> Optional[Dict[str, Any]]:
        return self._by_alpha3.get(code.upper())

    def lookup(self, name_or_code: str, fuzzy: bool = True) -> Optional[Dict[str, Any]]:
        if not name_or_code:
            return None
        # d'abord, essais directs par codes
        c = self.get_by_alpha2(name_or_code) or self.get_by_alpha3(name_or_code)
        if c:
            return c

        # puis nom/alias normalisés
        key = _norm(name_or_code)
        c = self._by_name_norm.get(key) or self._by_alias_norm.get(key)
        if c or not fuzzy:
            return c

        # fallback fuzzy (difflib) sur noms + alias
        universe = list(self._by_name_norm.keys()) + list(self._by_alias_norm.keys())
        matches = get_close_matches(key, universe, n=1, cutoff=0.85)
        if matches:
            mk = matches[0]
            return self._by_name_norm.get(mk) or self._by_alias_norm.get(mk)
        return None

    def list_countries(self, region: Optional[str] = None) -> List[Dict[str, Any]]:
        if region is None:
            return list(self._countries)
        r = self.get_region(region)
        if not r:
            return []
        members = set((r.get("members") or []))
        return [self._by_alpha2[c] for c in members if c in self._by_alpha2]

    def country_names_lower(self) -> List[str]:
        return [c["name"].lower() for c in self._countries if "name" in c]

    # === Régions ===

    def get_region(self, name_or_code: str) -> Optional[Dict[str, Any]]:
        return (
            self._regions_by_code.get(name_or_code.upper())
            or self._regions_by_name_norm.get(_norm(name_or_code))
        )

    def is_in_region(self, alpha2: str, region: str) -> bool:
        r = self.get_region(region)
        if not r:
            return False
        return alpha2.upper() in set(r.get("members") or [])

    # === Utilitaires ===

    def to_simple_list(self) -> List[Dict[str, str]]:
        """Pour UI: [{'code': 'MG', 'name': 'Madagascar'}, ...]"""
        out = []
        for c in self._countries:
            if "alpha2" in c and "name" in c:
                out.append({"code": c["alpha2"], "name": c["name"]})
        return out
