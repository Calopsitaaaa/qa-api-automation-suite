# Casos de Teste (BDD / Gherkin)

### CT-01: Validar contrato de produto individual
- **Dado** que a API de produtos está disponível
- **Quando** envio uma requisição `GET` para `/products/1`
- **Então** o status code deve ser `200`
- **E** o corpo da resposta deve respeitar o JSON Schema esperado (`id`, `title`, `price`, `category`, `stock`)

### CT-02: Consultar produto inexistente
- **Dado** que o ID `999999` não existe na base
- **Quando** envio uma requisição `GET` para `/products/999999`
- **Então** o status code deve ser `404`
- **E** deve retornar uma mensagem descritiva de erro

### CT-03: Bloquear acesso sem token em rota protegida
- **Dado** que o usuário não enviou o header `Authorization`
- **Quando** envio uma requisição `GET` para `/auth/me`
- **Então** o status code deve ser `401`
-
