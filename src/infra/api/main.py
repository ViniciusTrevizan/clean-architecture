from fastapi import FastAPI
from infra.api.routers import cliente_router, pedido_router, produto_router
from infra.api.database import criar_tabelas

app = FastAPI()

app.include_router(cliente_router.router)
app.include_router(pedido_router.router)
app.include_router(produto_router.router)


@app.on_event("startup")
def on_startup():
	# Cria tabelas na inicialização da aplicação (evita tentativas durante import/reload)
	criar_tabelas()
