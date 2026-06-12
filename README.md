# Crawler — VivaReal

Spider Scrapy para coletar imóveis à venda na API do VivaReal, com suporte a proxy, rotação de browser fingerprint e estratégia divide-e-conquista para superar o limite de paginação da API.

## Requisitos

- Python 3.11+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/crawler.git
cd crawler

# Instale as dependências
uv sync
```

## Configuração

Copie o arquivo de exemplo e preencha suas variáveis:

```bash
cp .env.example .env
```

Edite o `.env`:

```env
PROXY=http://user:password@host:port
```

> Deixe vazio ou remova a linha `PROXY` para rodar sem proxy.

Para ajustar cidade, bairro, faixa de preço e outros parâmetros da busca, edite `crawler/spiders/vivareal/config.py`.

## Execução

```bash
# Coleta todos os imóveis e salva em vivareal.jsonl
uv run scrapy crawl vivareal -o vivareal.jsonl
```

O spider usa uma estratégia de **divide-e-conquista por faixa de preço** para contornar o limite de 1.000 itens por pesquisa da API. O progresso aparece no log:

```
[vivareal] INFO: [R$0–R$50.0M] 52202 itens → dividindo em R$0–R$25.0M e R$25.0M–R$50.0M
[vivareal] INFO: [R$0–R$25.0M] 800 itens → 29 páginas
[vivareal] INFO: [R$0–R$25.0M] página 7 → 28 itens
```

## Estrutura

```
crawler/
├── middlewares/
│   └── curl_cffi.py        # Downloader com rotação de browser fingerprint e retry
├── spiders/
│   └── vivareal/
│       ├── config.py       # Parâmetros da busca, proxy, faixas de preço
│       └── spider.py       # Lógica do spider
├── items.py                # Definição dos campos coletados
└── settings.py             # Configurações gerais do Scrapy
```

## Dependências

| Pacote | Descrição |
|---|---|
| `scrapy` | Framework de crawling |
| `curl-cffi` | HTTP com impersonação de browser (TLS fingerprint) |
| `python-dotenv` | Leitura do arquivo `.env` |
