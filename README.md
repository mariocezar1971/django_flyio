# Django no Fly.io — Projeto de exemplo

Este repo contém um projeto Django pronto para rodar no Fly.io (Docker + Gunicorn + WhiteNoise).

## Requisitos
- Python 3.12+ (para rodar localmente, opcional)
- Conta e CLI do Fly: https://fly.io/docs/hands-on/install-flyctl/

## Executar localmente (opcional)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Deploy no Fly.io

1) **Login e inicialização**
```bash
flyctl auth login
flyctl launch --no-deploy
# responda:
# - app name: (ou deixe o sugerido)
# - region: (ex.: gru)
# - usar Dockerfile do repo (yes)
```

2) **Configurar SECRET_KEY e DEBUG**
```bash
flyctl secrets set DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')" 
flyctl secrets set DEBUG=false
```

3) **(Opcional) Criar Postgres gerenciado**
```bash
flyctl postgres create --name <nome-pg> --region gru
flyctl postgres attach --app <seu-app> <nome-pg>
# Isso define a env DATABASE_URL no app automaticamente
```

4) **Deploy**
```bash
flyctl deploy
flyctl open
```

## Variáveis úteis
- `DJANGO_SECRET_KEY` (obrigatória em produção)
- `DEBUG` (false em prod)
- `ALLOWED_HOSTS` (comma-separated, opcional; por padrão inclui *.fly.dev)
- `CSRF_TRUSTED_ORIGINS` (comma-separated, opcional; já inclui https://*.fly.dev)

## Notas
- Estáticos servidos via WhiteNoise.
- Healthcheck em `/health/` (configurado no fly.toml).
- Banco local padrão: SQLite; em produção, use Postgres via `flyctl postgres attach`.
