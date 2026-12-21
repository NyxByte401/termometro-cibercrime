# Termômetro do Cibercrime — RJ

**Hackathon de Natal — Papo de Dev RJ · 2026**  
**Tema:** Segurança Pública  
**Participante:** Loren Nunes de Sousa  
**Área de atuação:** Engenharia de Software / Operações e Infraestrutura de TI  
**Formato da entrega:** Aplicação web / Dashboard interativo com gerador de dados sintéticos em Python  
**Pitch:** Descritivo completo com prints em docs/perguntas-projeto.md
**Perfil para divulgação em caso de premiação:** https://www.instagram.com/theitgirl.lo/  

## Sobre o projeto

O **Termômetro do Cibercrime — RJ** é um painel interativo de monitoramento, análise e conscientização sobre golpes digitais no Estado do Rio de Janeiro. O projeto parte de um problema real de segurança pública: a **sazonalidade** das fraudes digitais (que disparam em datas de grande movimentação financeira como IPVA/IPTU, Carnaval, Black Friday e Natal) e a **desigualdade do impacto social** entre diferentes perfis socioeconômicos.

Além de destacar os picos sazonais em contraste com o patamar estável de golpes contínuos (Pix, phishing bancário, clonagem de WhatsApp, falsa central de atendimento, estelionato em e-commerce e invasão de contas), o painel traz um recorte de renda e território — da **Classe A (Bairros Nobres)** à **Classe E / Extrema Pobreza (Periferia)** — e inclui a categoria **Falsa ONG (Taxa p/ Cesta Básica)**, evidenciando golpes de baixo valor nominal, mas de alto impacto proporcional e alta subnotificação em populações vulneráveis.

A entrega utiliza **dados 100% sintéticos**, gerados por script Python reproduzível, sem qualquer dado pessoal ou representação de ocorrências reais.

## Acesso à entrega

- **Aplicação publicada (HostGator):** https://lorennunesdesousa1797420712557.1900073.meusitehostgator.com.br/web/
- **Código-fonte:** https://github.com/NyxByte401/termometro-cibercrime

## Versão entregue

**Identificação da versão:** Consulte o histórico de commits do repositório (o link exato do commit final foi enviado no e-mail de submissão).

Esta versão corresponde exatamente à aplicação publicada na HostGator e aos documentos entregues no primeiro e-mail de submissão. O repositório e a aplicação serão preservados sem alterações e mantidos acessíveis à organização de 21 a 25/12/2026, inclusive.

## Funcionalidades e resultados

- **Termômetro de Pressão Digital:** barra visual dinâmica que calcula e exibe um índice de risco (`Baixo`, `Moderado`, `Alto` ou `Crítico (Pico Sazonal)`) conforme os filtros aplicados.
- **Painel de Sazonalidade e Vulnerabilidade:** resumo contextual explicando o comportamento dos golpes em Jan–Fev (IPVA/IPTU), Fev–Mar (Carnaval), Abr–Out (Patamar Estável) e Nov–Dez (Black Friday e Natal).
- **Filtros combináveis em tempo real:**
  - Município (8 municípios do RJ)
  - Categoria do golpe (incluindo *Falsa ONG (Taxa p/ Cesta Básica)*)
  - Contexto sazonal (*Contínuo*, *Contínuo (Vulnerabilidade)* e picos sazonais)
  - Classe de renda (*Classe A* à *Classe E / Extrema Pobreza*)
  - Tipo de bairro (*Bairros Nobres*, *Intermediários* e *Periferia*)
- **Indicadores (KPIs):** total de registros filtrados, prejuízo estimado (R$), taxa de subnotificação (não denunciados) e prejuízo médio por caso.
- **Visualizações interativas (Chart.js):**
  - Evolução mensal de registros ao longo dos 12 meses de 2026 (evidenciando picos sazonais e meses zerados em filtros pontuais)
  - Ranking de ocorrências por categoria
  - Distribuição de canais mais utilizados (WhatsApp, E-mail, SMS, Instagram, Ligação Telefônica, Site Falso)
  - Comparativo de ocorrências por recorte socioeconômico (Classe A à Extrema Pobreza)
- **Gerador de dados sintéticos reproduzível:** script Python com `random.seed(42)` que gera **642 registros** em JSON com aviso ético embutido.

## Tecnologias utilizadas

- **Front-end / Dashboard:** HTML5, CSS3 (estética brutalista/minimalista de alto contraste), JavaScript (Vanilla) e Chart.js (via CDN).
- **Geração de dados sintéticos:** Python 3 (bibliotecas padrão `json`, `os`, `random`, `datetime`).
- **Hospedagem:** HostGator (cPanel / Gerenciador de Arquivos).
- **Versionamento:** Git e GitHub.

## Como executar e testar

### Pré-requisitos
- Python 3 instalado (apenas para rodar o servidor local ou regerar os dados).
- Navegador moderno (Chrome, Edge, Firefox etc.).

### Passos
1. Clone ou baixe este repositório e abra a pasta raiz (`termometro-cibercrime`) no terminal.
2. *(Opcional)* Para regerar a base sintética `data/ocorrencias_sinteticas_rj.json`:
   ```bash
   python scripts/gerar_dados.py
