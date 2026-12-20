import tempfile
import unittest
from pathlib import Path
from bygg import bygg, les, ROT


class Workshop(unittest.TestCase):
    def test_pakke(self):
        with tempfile.TemporaryDirectory() as tmp:
            ut = Path(tmp) / "NorskBokmal"
            antall, utelatt = bygg(ut)
            self.assertEqual(antall + utelatt, 3700)
            base = ut / "Localization/INT"
            self.assertEqual({p.relative_to(base).as_posix() for p in base.rglob("*.int")},
                             set(les(ROT / "byggnummer.json")))
            for fil in base.rglob("*.int"):
                raw = fil.read_bytes()
                self.assertTrue(raw.startswith(b"\xff\xfe"))
                tekst = raw[2:].decode("utf-16-le")
                self.assertNotIn("\n", tekst.replace("\r\n", ""))
                self.assertNotIn("\ufffd", tekst)
            meny = (base / "menus.int").read_text(encoding="utf-16")
            for key in ["Item_Language_Title", "Winter Event", "Summer Event"]:
                self.assertIn(key + " = ", meny)
            self.assertFalse((ut / "Classes").exists())
            self.assertFalse((ut / "modinfo.ini").exists())
            self.assertTrue((ut / "ikon.png").is_file())
            with self.assertRaises(FileExistsError):
                bygg(ut)


if __name__ == "__main__":
    unittest.main()
