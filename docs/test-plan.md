# Plano de Testes — API REST (E-commerce & Autenticação)

## 1. Objetivo
Garantir a integridade funcional, conformidade de contrato (JSON Schema), tratamento adequado de erros e segurança básica dos endpoints de produtos e autenticação.

## 2. Escopo
- **Incluído:** Listagem de produtos, busca por termo, paginação (`limit`/`skip`), validação de schema, criação de recursos, login inválido e proteção de rotas autenticadas.
- **Excluído:** Testes de carga/estresse (performance) e testes de interface gráfica.

## 3. Estratégia de Testes
- **Testes Positivos (Happy Path):** Verificação de códigos HTTP `200`/`201` e estrutura dos dados retornados.
- **Testes Negativos e Casos de Borda:** Envio de payloads vazios, IDs inexistentes (`404`), credenciais inválidas (`400`) e acesso não autorizado (`401`).
- **Teste de Contrato:** Validação rigorosa dos tipos de dados utilizando `jsonschema`.

## 4. Critérios de Entrada e Saída
- **Entrada:** Ambiente de API acessível e dependências instaladas via `requirements.txt`.
- **Saída:** 100% dos testes automatizados aprovados na pipeline de CI (GitHub Actions) e relatório HTML gerado sem falhas críticas.
-
