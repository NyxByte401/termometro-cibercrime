import json
import os
import random
from datetime import datetime

random.seed(42)  # Garante reprodutibilidade para avaliação

MUNICIPIOS_RJ = [
    "Rio de Janeiro",
    "Niterói",
    "São Gonçalo",
    "Duque de Caxias",
    "Nova Iguaçu",
    "Campos dos Goytacazes",
    "Petrópolis",
    "Volta Redonda",
]

PERFIS_SOCIOECONOMICOS = [
    {
        "faixa_renda": "Classe A (Alta)",
        "tipo_bairro": "Bairros Nobres",
        "peso": 12,
        "mult_prejuizo": 1.85,
        "prob_denuncia": 0.58,
    },
    {
        "faixa_renda": "Classe B (Média Alta)",
        "tipo_bairro": "Bairros Nobres / Intermediários",
        "peso": 18,
        "mult_prejuizo": 1.35,
        "prob_denuncia": 0.48,
    },
    {
        "faixa_renda": "Classe C (Média)",
        "tipo_bairro": "Bairros Intermediários",
        "peso": 28,
        "mult_prejuizo": 1.0,
        "prob_denuncia": 0.38,
    },
    {
        "faixa_renda": "Classe D (Média Baixa)",
        "tipo_bairro": "Periferia",
        "peso": 24,
        "mult_prejuizo": 0.55,
        "prob_denuncia": 0.28,
    },
    {
        "faixa_renda": "Classe E / Extrema Pobreza",
        "tipo_bairro": "Periferia",
        "peso": 18,
        "mult_prejuizo": 0.30,
        "prob_denuncia": 0.18,
    },
]

CATEGORIAS_NORMAIS = [
    "Golpe do Pix",
    "Phishing Bancário",
    "Clonagem de WhatsApp",
    "Falsa Central de Atendimento",
    "Estelionato em E-commerce",
    "Invasão de Conta (Redes Sociais)",
    "Falsa ONG (Taxa p/ Cesta Básica)",
]

CANAIS = ["WhatsApp", "E-mail", "SMS", "Instagram", "Ligação Telefônica", "Site Falso"]
FAIXAS_ETARIAS = ["18-24", "25-34", "35-44", "45-59", "60+"]


def gerar_por_mes(mes, quantidade):
    registros = []
    pesos_renda = [p["peso"] for p in PERFIS_SOCIOECONOMICOS]

    for _ in range(quantidade):
        dia = random.randint(1, 28)
        data_ocorrencia = datetime(2026, mes, dia)
        municipio = random.choices(
            MUNICIPIOS_RJ, weights=[40, 12, 11, 10, 9, 7, 6, 5], k=1
        )[0]
        perfil = random.choices(PERFIS_SOCIOECONOMICOS, weights=pesos_renda, k=1)[0]
        eh_vulneravel = perfil["faixa_renda"] in (
            "Classe D (Média Baixa)",
            "Classe E / Extrema Pobreza",
        )

        r = random.random()
        if mes == 1:
            if r < 0.45:
                categoria = "Golpe do IPVA/IPTU"
                contexto = "Sazonal (Início de Ano)"
            else:
                categoria = random.choice(CATEGORIAS_NORMAIS)
                contexto = "Contínuo"
        elif mes == 2:
            if r < 0.25:
                categoria = "Golpe do IPVA/IPTU"
                contexto = "Sazonal (Início de Ano)"
            elif r < 0.55:
                categoria = "Golpe de Carnaval"
                contexto = "Sazonal (Carnaval)"
            else:
                categoria = random.choice(CATEGORIAS_NORMAIS)
                contexto = "Contínuo"
        elif mes == 3:
            if r < 0.30:
                categoria = "Golpe de Carnaval"
                contexto = "Sazonal (Carnaval)"
            else:
                categoria = random.choice(CATEGORIAS_NORMAIS)
                contexto = "Contínuo"
        elif mes == 11:
            if r < 0.50:
                categoria = "Golpe de Black Friday"
                contexto = "Sazonal (Black Friday)"
            else:
                categoria = random.choice(CATEGORIAS_NORMAIS)
                contexto = "Contínuo"
        elif mes == 12:
            if r < 0.50:
                categoria = "Golpe de Natal"
                contexto = "Sazonal (Natal)"
            else:
                categoria = random.choice(CATEGORIAS_NORMAIS)
                contexto = "Contínuo"
        else:
            categoria = random.choice(CATEGORIAS_NORMAIS)
            contexto = "Contínuo"

        if eh_vulneravel and random.random() < 0.25:
            categoria = "Falsa ONG (Taxa p/ Cesta Básica)"
            contexto = "Sazonal (Natal)" if mes == 12 else "Contínuo (Vulnerabilidade)"

        if categoria == "Falsa ONG (Taxa p/ Cesta Básica)":
            prejuizo = round(random.uniform(35.0, 180.0), 2)
        elif categoria in ("Golpe do Pix", "Falsa Central de Atendimento", "Golpe do IPVA/IPTU"):
            prejuizo = round(random.uniform(450.0, 6200.0) * perfil["mult_prejuizo"], 2)
        elif categoria in ("Golpe de Black Friday", "Golpe de Natal", "Estelionato em E-commerce"):
            prejuizo = round(random.uniform(250.0, 3500.0) * perfil["mult_prejuizo"], 2)
        else:
            prejuizo = round(random.uniform(150.0, 2900.0) * perfil["mult_prejuizo"], 2)

        denunciado = random.random() < perfil["prob_denuncia"]

        registros.append({
            "data": data_ocorrencia.strftime("%Y-%m-%d"),
            "mes": data_ocorrencia.strftime("%Y-%m"),
            "municipio": municipio,
            "tipo_bairro": perfil["tipo_bairro"],
            "faixa_renda": perfil["faixa_renda"],
            "categoria": categoria,
            "contexto_sazonal": contexto,
            "canal": random.choice(CANAIS),
            "faixa_etaria": random.choice(FAIXAS_ETARIAS),
            "prejuizo_estimado_brl": prejuizo,
            "denunciado": denunciado,
        })
    return registros


def gerar_registros():
    volume_por_mes = {
        1: 68,   # Pico IPVA/IPTU
        2: 78,   # Pico IPVA/IPTU + Carnaval
        3: 52,   # Rescaldo Carnaval
        4: 38,   # Estável
        5: 36,   # Estável
        6: 39,   # Estável
        7: 37,   # Estável
        8: 38,   # Estável
        9: 36,   # Estável
        10: 40,  # Estável
        11: 86,  # Pico Black Friday
        12: 94,  # Pico Natal
    }

    todos = []
    for mes, qtd in volume_por_mes.items():
        todos.extend(gerar_por_mes(mes, qtd))

    todos.sort(key=lambda x: x["data"])
    for idx, item in enumerate(todos, start=1):
        item["id"] = f"SYN-{idx:04d}"

    return todos


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    ocorrencias = gerar_registros()
    dados = {
        "aviso_etico": "DADOS 100% SINTÉTICOS gerados para o Hackathon de Natal 2026 (Papo de Dev RJ). Não representam ocorrências ou pessoas reais.",
        "gerado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "uf": "RJ",
        "total_registros": len(ocorrencias),
        "ocorrencias": ocorrencias,
    }

    caminho_saida = os.path.join("data", "ocorrencias_sinteticas_rj.json")
    with open(caminho_saida, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

    print(f"Arquivo gerado com sucesso em: {caminho_saida} ({len(ocorrencias)} registros)")