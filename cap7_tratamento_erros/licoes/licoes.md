Aprendizados rápidos
- Use exceções (não códigos de erro) para manter a lógica clara.
- Defina o escopo try/except/ finally cedo para estruturar a transação.
- Forneça exceções com contexto útil (mensagens e causa).
- Empacote APIs de terceiros para reduzir acoplamento e duplicação de tratamento.

Resumo
O capítulo 7 mostra que o tratamento de erro deve tornar o fluxo principal claro. Use exceções para separar lógica de erro, envolva APIs externas com wrappers que traduzam exceções e garanta que as exceções carreguem contexto suficiente para diagnóstico.

Tópicos importantes
- Prefira exceções não verificadas em código de aplicação para evitar poluição de assinaturas.
