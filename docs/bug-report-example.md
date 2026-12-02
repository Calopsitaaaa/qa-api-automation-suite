# Exemplo de Bug Report Estruturado

**ID:** BUG-014  
**Título:** `[API][Produtos] Endpoint de busca aceita parâmetros negativos de paginação sem validação`  
**Severidade:** Média | **Prioridade:** Baixa  
**Ambiente:** REST API v1 (`GET /products?limit=-5`)  

### Descrição
Ao enviar valores negativos para o parâmetro `limit`, a API não retorna erro `400 Bad Request`, podendo gerar comportamento inesperado na camada de apresentação.

### Passos para Reproduzir
1. Realizar uma requisição `GET` para `/products?limit=-5`.
2. Observar o status code e o payload retornado.

### Resultado Atual
A API processa a requisição sem validar o limite mínimo permitido.

### Resultado Esperado
Retornar status code `400 Bad Request` com mensagem indicando que `limit` deve ser um inteiro positivo.
