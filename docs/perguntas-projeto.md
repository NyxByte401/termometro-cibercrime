# Entendimento do Projeto — Termômetro do Cibercrime — RJ

**Hackathon de Natal — Papo de Dev RJ · 2026**  
**Tema:** Segurança Pública  
**Participante:** Loren Nunes de Sousa  
**Projeto:** Termômetro do Cibercrime — RJ  

---

## 1. Motivação

A escolha do tema partiu de um problema cotidiano e crescente na segurança pública brasileira: os **golpes digitais**, que deixaram de ser apenas incidentes isolados e passaram a explorar datas específicas de grande movimentação financeira e vulnerabilidade emocional da população, como pagamento de IPVA/IPTU no início do ano, Carnaval, Black Friday e Natal [1][2].

Além da sazonalidade, existe uma camada invisibilizada nas análises superficiais: o **impacto desigual** conforme a classe social e o território. Enquanto golpes em bairros nobres costumam gerar prejuízos nominais maiores por caso, golpes voltados à população em vulnerabilidade (como falsas ONGs cobrando taxas via Pix para entrega de cestas básicas) provocam um impacto proporcional devastador no orçamento doméstico e sofrem taxas ainda maiores de **subnotificação**.

O **Termômetro do Cibercrime — RJ** nasceu com o objetivo de transformar esse cenário em uma ferramenta visual, acessível e educacional, permitindo compreender rapidamente quando, onde, por quais canais e sobre quais perfis socioeconômicos a pressão digital se intensifica.

---

## 2. Impacto social

O projeto contribui diretamente para a **conscientização preventiva** e para a **educação em segurança digital**, com foco em três frentes:

1. **Prevenção antecipada por sazonalidade:** ao destacar que golpes como IPVA/IPTU (jan–fev), Carnaval (fev–mar), Black Friday (nov) e Natal (dez) seguem um calendário previsível, o usuário e eventuais equipes de comunicação pública conseguem direcionar alertas antes que os picos aconteçam.
2. **Visibilidade à desigualdade e à subnotificação:** o recorte socioeconômico (da **Classe A — Bairros Nobres** à **Classe E / Extrema Pobreza — Periferia**) e a inclusão da categoria **Falsa ONG (Taxa p/ Cesta Básica)** ajudam a evidenciar que o prejuízo não deve ser medido apenas em valores absolutos, mas também pela dificuldade de denúncia e pelo peso no orçamento de famílias vulneráveis.
3. **Uso ético e educacional de dados:** toda a solução opera com **dados 100% sintéticos**, sem exposição de dados pessoais ou vítimas reais, permitindo demonstração livre e reprodutível em oficinas, campanhas comunitárias ou portais públicos.

---

## 3. Funcionamento do projeto

A solução é dividida em três componentes simples, leves e fáceis de manter:

1. **Gerador de dados sintéticos (`scripts/gerar_dados.py`):** script desenvolvido em Python (com bibliotecas padrão `json`, `os`, `random` e `datetime`) usando `random.seed(42)` para garantir reprodutibilidade. Ele gera **642 registros** em `data/ocorrencias_sinteticas_rj.json`, distribuídos ao longo dos 12 meses de 2026 com:
   - Picos sazonais (IPVA/IPTU em jan–fev, Carnaval em fev–mar, Black Friday em nov e Natal em dez);
   - Patamar estável de golpes contínuos entre abril e outubro (Pix, Phishing Bancário, Clonagem de WhatsApp, Falsa Central de Atendimento, Estelionato em E-commerce e Invasão de Conta);
   - Reforço da categoria **Falsa ONG (Taxa p/ Cesta Básica)** em perfis das Classes D e E / Extrema Pobreza;
   - Multiplicadores realistas de prejuízo médio e probabilidade de denúncia por faixa de renda.
2. **Dashboard interativo (`web/index.html`):** aplicação web estática em HTML5, CSS3 (estética brutalista/minimalista de alto contraste) e JavaScript (Vanilla) com **Chart.js**. Os dados são carregados dinamicamente via `fetch("../data/ocorrencias_sinteticas_rj.json")`.
3. **Recursos analíticos em tempo real:**
   - **Termômetro de Pressão Digital:** calcula dinamicamente um índice de 0% a 100% combinando a proporção de golpes sazonais/de vulnerabilidade e o volume filtrado, exibindo o nível (`BAIXO`, `MODERADO`, `ALTO` ou `CRÍTICO`).
   - **Filtros combináveis:** Município, Categoria, Contexto Sazonal, Classe de Renda e Tipo de Bairro.
   - **KPIs e gráficos:** total filtrado, prejuízo estimado (R$), subnotificação (%), prejuízo médio/caso, evolução mensal (sempre exibindo os 12 meses), ranking por categoria, canais mais utilizados e recorte socioeconômico.

A aplicação está publicada na **HostGator** em:  
https://lorennunesdesousa1797420712557.1900073.meusitehostgator.com.br/web/

---

## 4. Pitch (descritivo com prints)

Os golpes digitais no Brasil têm calendário e alvo. Em janeiro, exploram IPVA e IPTU; em fevereiro, o Carnaval; em novembro e dezembro, a Black Friday e o Natal, enquanto, nas periferias, golpes contínuos como a falsa ONG que cobra taxa via Pix para entregar cestas básicas atingem quem mais precisa e menos consegue denunciar.

O **Termômetro do Cibercrime — RJ** é um painel interativo que transforma esses padrões em alerta visual. Em segundos, qualquer cidadão ou gestor público consegue enxergar a "temperatura" da pressão digital no estado, filtrar por município, período sazonal, classe de renda e tipo de bairro, e comparar o prejuízo médio e a subnotificação entre diferentes realidades sociais.

### Print 1 — Visão geral e Termômetro de Pressão Digital
Na tela inicial (sem filtros), o painel apresenta o aviso ético de dados 100% sintéticos, o **Termômetro de Pressão Digital** em nível **ALTO (57°C)** e o resumo dos picos sazonais ao longo do ano.

![Visão geral do Termômetro do Cibercrime](imagens/visao-geral.png)

### Print 2 — Pico sazonal (ex.: Golpe de Black Friday)
Ao filtrar uma categoria sazonal específica, o gráfico anual mantém todos os 12 meses no eixo horizontal e evidencia com clareza o pico concentrado no mês correspondente (ex.: novembro na Black Friday).

![Pico sazonal no gráfico mensal](imagens/pico-sazonal.png)

### Print 3 — Recorte socioeconômico e vulnerabilidade
Com os filtros de renda e categoria, é possível analisar o impacto da **Classe A à Classe E / Extrema Pobreza**, incluindo golpes de baixo valor nominal e alta subnotificação, como a **Falsa ONG (Taxa p/ Cesta Básica)**.

![Recorte socioeconômico e vulnerabilidade](imagens/recorte-vulnerabilidade.png)

Construído com Python, HTML/CSS/JS, Chart.js e hospedado na HostGator, o projeto é leve, reproduzível e pronto para evoluir com dados públicos reais anonimizados.

---

## Bibliografia

1. **Repositório oficial do Hackathon de Natal 2026 — Papo de Dev RJ.** Organização: Papo de Dev RJ. Regras do desafio, critérios de avaliação e orientações de uso ético de dados (sem dados pessoais, com dados sintéticos identificados). Acesso em: 20/12/2026. Informação utilizada: estrutura da entrega, diretrizes de segurança pública e conformidade ética.
2. **Instituto de Segurança Pública do Rio de Janeiro (ISP-RJ) — Dados Abertos.** Disponível em: https://www.ispdados.rj.gov.br/. Acesso em: 20/12/2026. Informação utilizada: referência conceitual para categorização territorial por municípios do RJ e contextualização de futuros próximos passos com dados públicos anonimizados.
3. **Cartilha de Segurança para Internet — Golpes na Internet.** Instituição: CERT.br / NIC.br. Disponível em: https://cartilha.cert.br/. Acesso em: 20/12/2026. Informação utilizada: fundamentação dos principais tipos de golpes contínuos e sazonais (phishing bancário, falsa central, estelionato em e-commerce, clonagem de aplicativos de mensagem).
4. **Chart.js Documentation.** Disponível em: https://www.chartjs.org/docs/latest/. Acesso em: 20/12/2026. Informação utilizada: construção dos gráficos interativos de linha, barra horizontal, barra vertical e rosca no dashboard.