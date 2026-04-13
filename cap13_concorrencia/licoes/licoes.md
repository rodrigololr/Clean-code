Aprendizados rápidos
- Separe o código concorrente do código sequencial (SRP)
- Limite o escopo dos dados compartilhados; prefira cópias imutáveis
- Use coleções/estruturas seguras para threads e frameworks de execução
- Mantenha seções sincronizadas pequenas e minimize pontos de bloqueio

Resumo
O capítulo 13 descreve dificuldades da concorrência e recomenda práticas: encapsular a lógica concorrente, reduzir dados compartilhados, usar coleções seguras e entender os algoritmos clássicos (producer-consumer, leitores/escritores).