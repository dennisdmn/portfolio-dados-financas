import json
import os
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

from src.dictionary_ddl import compare_columns, contract, ddl, decode, download, spark_type

ROOT = Path(__file__).resolve().parents[1]
SOURCE = json.loads((ROOT / "knowledge/sources.json").read_text(encoding="utf-8"))
SPECS = {"SG1": {"count": 2}}
A = dict(tabela="SG1", pos=1, campo="G1_COD", tipo="C", tam=15, dec=0)
B = dict(tabela="SG1", pos=2, campo="G1_QUANT", tipo="N", tam=12, dec=6)


class DictionaryTests(unittest.TestCase):
    def test_types(self):
        for kind in "CDM":
            self.assertEqual(spark_type(kind, 8, 0), "STRING")
        self.assertEqual(spark_type("L", 1, 0), "BOOLEAN")
        self.assertEqual(spark_type("N", 38, 38), "DECIMAL(38,38)")

    def test_invalid_types(self):
        for args in [("X", 1, 0), ("N", 0, 0), ("N", 39, 2), ("N", 2, 3),
                     ("N", 2, -1), ("N", None, 1), ("N", 2, None)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                spark_type(*args)

    def test_invalid_batch(self):
        for rows in [[], [A], [A, A], [A, B, B], [A, dict(B, pos=3)],
                     [A, dict(B, campo="g1_cod")], [A, dict(B, campo="R_E_C_N_O_")],
                     [A, dict(B, campo="a-b")], [A, dict(B, tabela="SB1")]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                contract(rows, SPECS)

    def test_order_and_system(self):
        cols = contract([B, A], SPECS)["SG1"]
        self.assertEqual(cols, [("G1_COD", "STRING"), ("G1_QUANT", "DECIMAL(12,6)"),
                                ("D_E_L_E_T_", "STRING"), ("R_E_C_N_O_", "BIGINT"),
                                ("R_E_C_D_E_L_", "BIGINT")])
        sql = ddl("lab", "SG1", cols)
        self.assertTrue(sql.startswith("CREATE TABLE IF NOT EXISTS"))
        self.assertTrue(sql.endswith("USING DELTA"))
        self.assertIn("G1_QUANT", sql)

    def test_diff(self):
        cols = [("A", "STRING"), ("B", "DECIMAL(12,6)")]
        self.assertFalse(compare_columns(cols, [("a", "string"), ("b", "decimal(12, 6)")]))
        self.assertEqual(set(compare_columns(cols, [("C", "STRING"), ("B", "DECIMAL(12,2)")])),
                         {"A", "B", "C"})
        self.assertTrue(compare_columns(cols, cols[::-1]))

    def test_bad_hash(self):
        with self.assertRaises(ValueError):
            decode(b"{}", "SG1", SOURCE["tables"]["SG1"])

    @patch("src.dictionary_ddl.urlopen", side_effect=URLError("offline"))
    def test_download_failure(self, _):
        with self.assertRaises(RuntimeError):
            download(SOURCE)

    @unittest.skipUnless(os.getenv("DICT_DIR"), "Defina DICT_DIR para os cinco JSONs")
    def test_pinned_source(self):
        rows = []
        for name, spec in SOURCE["tables"].items():
            data = (Path(os.environ["DICT_DIR"]) / f"{name}.json").read_bytes()
            doc = decode(data, name, spec)
            rows.extend(dict(c, tabela=name, pos=i) for i, c in enumerate(doc["campos"], 1))
        result = contract(rows, SOURCE["tables"])
        self.assertEqual(len(rows), 830)
        self.assertEqual({name: len(cols) for name, cols in result.items()},
                         dict(NNR=17, SA1=262, SA2=244, SB1=293, SG1=29))
        for name, cols in result.items():
            self.assertEqual(ddl("lab", name, cols).count("\n  "), len(cols))
