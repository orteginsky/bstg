import json
import time
from typing import Any, Dict, List
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# 1. Lista de IDs obtenidos de la lista de resultados (puedes agregar todos los que encuentres)
JOB_IDS = [
    "21263942",
    "21258666",
    "21268577",
    "21264729",
    "21259876",
    "21275292",
    "21274273",
    "21266851",
    "21266502",
    "21271127",
]

# 2. Encabezados HTTP esenciales identificados en la ingeniería inversa
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36",
    "Origin": "https://www.occ.com.mx",
    "Referer": "https://www.occ.com.mx/",
    "Accept": "application/json, text/plain, */*",
}


def fetch_offer_json(job_id: str) -> Dict[str, Any] | None:
    """Realiza la solicitud GET a la API de detalle de oferta de OCC."""
    url = f"https://oferta.occ.com.mx/offer/{job_id}/d/j?ipo=41&iapo=1"
    req = Request(url, headers=HEADERS)

    try:
        with urlopen(req, timeout=10) as response:
            if response.status == 200:
                data = response.read().decode("utf-8")
                return json.loads(data)
    except (HTTPError, URLError) as e:
        print(f"❌ Error al consultar la vacante {job_id}: {e}")
    except json.JSONDecodeError:
        print(f"❌ Error al decodificar el JSON de la vacante {job_id}")

    return None


def analyze_offers(job_ids: List[str]) -> None:
    """Itera sobre los IDs, extrae las variables clave y consolida sus valores para análisis semántico."""
    # Estructuras para acumular y comparar los valores observados en las respuestas
    summary_table = []
    semantic_mappings = {
        "iwt (Modalidad)": set(),
        "os (Estado)": set(),
        "me (Educación)": set(),
        "iet (Tipo Contrato)": set(),
        "icat (Categoría)": set(),
        "iscat (Subcategoría)": set(),
    }

    print(f"🚀 Iniciando consulta de {len(job_ids)} vacantes en OCC...\n")

    for idx, j_id in enumerate(job_ids, 1):
        print(f"[{idx}/{len(job_ids)}] Consultando ID: {j_id}...")
        raw_data = fetch_offer_json(j_id)

        if not raw_data:
            continue

        offer = raw_data.get("o", {})
        company = raw_data.get("c", {})

        # Extraer variables clave para el análisis
        title = offer.get("t") or offer.get("ltr", "Sin título")
        comp_name = offer.get("cn", "Confidencial")
        iwt = offer.get("iwt")
        uwt = offer.get("uwt", "")
        os_val = offer.get("os")
        me = offer.get("me", "")
        iet = offer.get("iet")
        lset = offer.get("lset", "")
        icat = offer.get("icat")
        cat = offer.get("cat", "")
        iscat = offer.get("iscat")
        scat = offer.get("scat", "")
        salary_str = offer.get("lss", "")

        # Guardar par (Código Numérico, Descripción Texto/URL) para descubrir relaciones semánticas
        semantic_mappings["iwt (Modalidad)"].add((iwt, uwt))
        semantic_mappings["os (Estado)"].add(os_val)
        semantic_mappings["me (Educación)"].add(me)
        semantic_mappings["iet (Tipo Contrato)"].add((iet, lset))
        semantic_mappings["icat (Categoría)"].add((icat, cat))
        semantic_mappings["iscat (Subcategoría)"].add((iscat, scat))

        summary_table.append(
            {
                "id": j_id,
                "titulo": title,
                "empresa": comp_name,
                "iwt": iwt,
                "uwt": uwt,
                "os": os_val,
                "sueldo": salary_str,
            }
        )

        # Pausa ligera antiban para respetar la API
        time.sleep(1)

    # ==============================================================================
    # REPORTE DE ANÁLISIS SEMÁNTICO
    # ==============================================================================
    print("\n" + "=" * 80)
    print("📊 RESULTADOS DEL ANÁLISIS EXPLORATORIO")
    print("=" * 80)

    print("\n1. Mapeo de Identificadores Observados (Código vs Texto/URL):")
    for field, values in semantic_mappings.items():
        print(f"\n   🔹 {field}:")
        for val in sorted(list(values), key=lambda x: str(x)):
            print(f"      • {val}")

    print("\n2. Resumen de Vacantes Inspeccionadas:")
    print(
        f"{'ID':<10} | {'iwt':<5} | {'os':<4} | {'Empresa':<20} | {'Título'}"
    )
    print("-" * 80)
    for row in summary_table:
        print(
            f"{row['id']:<10} | {str(row['iwt']):<5} | {str(row['os']):<4} | {row['empresa'][:20]:<20} | {row['titulo'][:30]}"
        )


if __name__ == "__main__":
    analyze_offers(JOB_IDS)