## Custom Running App — FastAPI MVP Backend

This is a minimal FastAPI backend scaffolding the MVP described in the specification. It provides stubbed logic for onboarding, run test processing, route retrieval, run finish, and weekly gamification.

### Features
- POST /onboarding/profile — save profile and return a weekly plan + run-test invite
- POST /run-test/schedule — schedule the 6-minute test
- POST /run-test/finish — compute zones, base pace, and hill tolerance (TS)
- GET /routes — return 2–3 routes (Plano/Equilíbrio/Subida) with "why this route"
- POST /runs/finish — save RPE/safety and return simple plan adjustment suggestion
- GET /gamification/weekly — compute weekly consistency points and missions

All persistence is in-memory for the MVP.

### Quickstart
1) Create venv (optional) and install deps
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

2) Run the server
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

3) Open API docs
```bash
xdg-open http://localhost:8000/docs || open http://localhost:8000/docs || true
```

### Notes
- Routing, risk, and GAP are simplified. Replace stubs in `app/services/` with real implementations.
- Replace in-memory stores in `app/deps.py` with a database (e.g., Postgres + PostGIS) when ready.
- All models are Pydantic v2. Adjust as needed.

# Nova Rede Golem - Light Bounty #1
## Compile VIM On Single Golem Node
*Sua missão é construir um VIM binário dentro de uma imagem rodando no topo da Rede Golem e depois rodar na sua máquina nativa.*

## É necessário:
- Python3 + Pip
- Docker + Compose + Machine + Virtualbox (no caso do MacOS)
- yagna - requestor
- gvmkit-build
- yapapi

## Passos Obrigatórios
- você precisa construir uma imagem docker que seja convertido com o VIM.
- você precisa converter essa imagem em uma Golem VM imagem.
- você precisa rodar a imagem na rede devnet-alpha.2 usando alto nível de Python API.
- você conseguiu rodar completamente o código binário na sua máquina nativa.

## Instruções
- instale o que é preciso
- crie um virtualenv
- ative o virtualenv
- instale gvmkit-build e yapapi via pip
- construa e marque a página do Docker.  build and tag the Dockerfile
- construa e puche a imagem marcada gvmkit-build. usando and push the tagged image using gvmkit-build
- copie e genre copy the generated hash link and paste it into IMAGE_HASH inside vim-gvm.py
- executar o serviço yagna em um terminal independente
- em outro terminal, inicialize o pagamento yagna e aguarde faucet e tx
- uma vez que a conta é registrada, crie um solicitante
- observe a chave de saída e exporte-a como a variável de ambiente YAGNA_APPKEY
- execute vim-gvm.py
- aguarde alguns minutos para o VIM compilar em sua máquina
- transforma o arquivo baixado em um executável via chmod
- abra o VIM :)

## Comandos Usados
- pip install -U gvmkit-build yapapi
- docker build -t vim:v1 .
- gvmkit-build vim:v1
- gvmkit-build vim:v1 --push
- yagna service run
- yagna payment init -r
- yagna app-key create requestor
- export YAGNA_APPKEY={requestor_output}
- python3 vim-gvm.py
- chmod +x vim
- open vim || ./vim

## Agradecimentos
- @canokaue pela ajuda