"""Contrato do simulador. Sem dependências de Spark para os testes locais."""
import hashlib
import json
import re
from urllib.error import URLError
from urllib.request import urlopen

SYSTEM = (("D_E_L_E_T_", "STRING"), ("R_E_C_N_O_", "BIGINT"),
          ("R_E_C_D_E_L_", "BIGINT"))
TYPES = {"C": "STRING", "M": "STRING", "D": "STRING", "L": "BOOLEAN"}


def identifier(name):
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
        raise ValueError(f"Identificador inválido: {name!r}")
    return name


def spark_type(kind, size, scale):
    if type(size) is not int or type(scale) is not int or size < 0 or scale < 0:
        raise ValueError(f"Metadados inválidos: {kind}, {size}, {scale}")
    if kind == "N":
        if not 1 <= size <= 38 or scale > size:
            raise ValueError(f"DECIMAL inválido: {size}, {scale}")
        return f"DECIMAL({size},{scale})"
    if kind not in TYPES:
        raise ValueError(f"Tipo desconhecido: {kind}")
    return TYPES[kind]


def decode(data, name, spec):
    header = f"blob {len(data)}\0".encode()
    if hashlib.sha1(header + data).hexdigest() != spec["git_blob"]:
        raise ValueError(f"{name}: conteúdo difere do blob Git fixado")
    doc = json.loads(data)
    if doc["tabela"] != name or len(doc["campos"]) != spec["count"]:
        raise ValueError(f"{name}: tabela ou contagem divergente")
    return doc


def download(source):
    root = f"https://raw.githubusercontent.com/{source['repository']}/{source['commit']}"
    batch = {}
    for name, spec in source["tables"].items():
        url = f"{root}/tabelas/{name[0]}/{name}.json"
        try:
            with urlopen(url, timeout=60) as response:
                data = response.read()
        except (URLError, OSError) as exc:
            raise RuntimeError(f"Download interrompido em {name}: {exc}") from exc
        decode(data, name, spec)
        batch[name] = data
    return batch


def contract(rows, specs):
    """Valida o lote completo antes de produzir qualquer DDL."""
    groups = {identifier(name): [] for name in specs}
    for row in rows:
        if row["tabela"] not in groups:
            raise ValueError("Tabela inesperada")
        groups[row["tabela"]].append(row)
    result = {}
    for name, group in groups.items():
        ordered = sorted(group, key=lambda r: r["pos"])
        if [r["pos"] for r in ordered] != list(range(1, specs[name]["count"] + 1)):
            raise ValueError(f"{name}: falta, excesso ou repetição de posições")
        seen = {col for col, _ in SYSTEM}
        columns = []
        for row in ordered:
            col = identifier(row["campo"])
            if col.upper() in seen:
                raise ValueError(f"{name}: coluna reservada ou repetida {col}")
            seen.add(col.upper())
            columns.append((col, spark_type(row["tipo"], row["tam"], row["dec"])))
        result[name] = columns + list(SYSTEM)
    return result


def ddl(catalog, name, columns):
    body = ",\n  ".join(f"`{identifier(col)}` {dtype}" for col, dtype in columns)
    return (f"CREATE TABLE IF NOT EXISTS `{identifier(catalog)}`.bronze.`{identifier(name)}` "
            f"(\n  {body}\n) USING DELTA")


def compare_columns(expected, actual):
    """Inclui ordem, precisão, escala, adições e remoções."""
    def index(columns):
        return {col.upper(): (i, dtype.upper().replace(" ", ""))
                for i, (col, dtype) in enumerate(columns, 1)}
    left, right = index(expected), index(actual)
    return {key: (left.get(key), right.get(key)) for key in sorted(left.keys() | right.keys())
            if left.get(key) != right.get(key)}
