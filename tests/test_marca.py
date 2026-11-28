"""La marca pública es TrendPulseShop: ni las páginas ni los generadores deben volver a «CompraFaro»."""
import importlib.util
import pathlib
import subprocess

RAIZ = pathlib.Path(__file__).resolve().parents[1]
MARCA_ANTIGUA = "comprafaro"
TEXTO = {".html", ".xml", ".md", ".json", ".js", ".css", ".py", ".yml", ".yaml", ".txt", ".toml", ".svg"}


def archivos_del_repo():
    salida = subprocess.run(["git", "ls-files"], cwd=RAIZ, capture_output=True, text=True, check=True).stdout
    return [RAIZ / r for r in salida.splitlines()]


def test_ningun_archivo_del_repo_menciona_la_marca_antigua():
    culpables = []
    for ruta in archivos_del_repo():
        if ruta.name == "test_marca.py" or not ruta.is_file():
            continue
        if ruta.suffix.lower() in TEXTO:
            contenido = ruta.read_text(encoding="utf-8", errors="ignore").lower()
        else:
            contenido = ruta.read_bytes().decode("latin-1").lower()
        if MARCA_ANTIGUA in contenido:
            culpables.append(str(ruta.relative_to(RAIZ)))
    assert not culpables, f"Marca antigua en: {culpables}"


def test_no_hay_bytecode_versionado():
    assert not [r for r in archivos_del_repo() if r.suffix == ".pyc" or "__pycache__" in r.parts]


def test_el_mayordomo_genera_trendpulseshop(tmp_path):
    spec = importlib.util.spec_from_file_location("mayordomo", RAIZ / "scripts" / "mayordomo.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.MARCA == "TrendPulseShop"
    mod.TOP = tmp_path
    productos = [{"title": f"Producto {i}", "asin": f"B00000000{i}"} for i in range(12)]
    mod.pagina_categoria("Hogar y cocina", productos, "15/11/2026", mod.fecha_catalogo("15/11/2026", None), ["Belleza"])
    mod.pagina_indice({"Hogar y cocina": productos}, ["Hogar y cocina"], "15/11/2026")
    for nombre in ("hogar-y-cocina.html", "index.html"):
        html = (tmp_path / nombre).read_text(encoding="utf-8")
        assert "TrendPulseShop" in html
        assert MARCA_ANTIGUA not in html.lower()
        assert "tag=trendpulsesho-21" in html or nombre == "index.html"
