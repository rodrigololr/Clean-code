# T001 - Resumo: Estrutura de pastas dos capítulos (versão inicial)

Data: 2026-04-13

1) O que foi implementado
- Criadas 18 pastas no diretório raiz (sem pasta "raiz" adicional):
  - cap1_codigo_limpo
  - cap2_nomes_significativos
  - cap3_funcoes
  - cap4_comentarios
  - cap5_formatacao
  - cap6_objetos_e_estruturas
  - cap7_tratamento_erros
  - cap8_fronteiras
  - cap9_testes_unitarios
  - cap10_classes
  - cap11_sistemas
  - cap12_design_emergente
  - cap13_concorrencia
  - cap14_refinamento_sucessivo
  - cap15_estudo_de_caso_1
  - cap16_estudo_de_caso_2
  - cap17_estudo_de_caso_3
  - cap18_heuristicas_e_odores
- Dentro de cada pasta, criadas as subpastas:
  - licoes/
  - exemplos/
- Adicionados arquivos `.gitkeep` em cada subpasta para permitir o tracking no Git.
- Nenhum README ou conteúdo de lições/exemplos foi adicionado — a estrutura ficou vazia por solicitação.

2) Por que essa abordagem foi escolhida
- O usuário solicitou uma estrutura modular onde cada capítulo é uma pasta e cada aprendizado terá arquivos separados.
- Separar `licoes/` e `exemplos/` facilita organização futura entre conteúdo escrito (.md) e código (.py).
- Não criar uma pasta raiz adicional e usar nomes sem zero-padding foi uma escolha explícita do usuário.

3) Decisões tomadas e edge cases
- Nomes exatos (sem zero-padding) conforme solicitado — isso pode afetar a ordenação alfabética em listas.
- Usei `.gitkeep` para garantir que Git persista diretórios vazios; é uma convenção comum.
- Se alguma pasta já existia, o comando `mkdir -p` não sobrescreveu nada — apenas garante a existência.
- Não criei arquivos de conteúdo nem testes agora (solicitado).
- Excluir a criação de infra/CI por enquanto (solicitado).

4) Como verificar / testar rapidamente
- No terminal, a partir da raiz do repositório:
  - ls -la cap1_codigo_limpo
  - ls -la cap1_codigo_limpo/licoes
  - find . -maxdepth 2 -type d -name "cap*"   # lista as pastas de capítulo
- Verificar o commit e o branch:
  - git branch --show-current
  - git log -1 --pretty=oneline

5) Dívida técnica (o que falta)
- Adicionar os arquivos de conteúdo nas pastas `licoes/` (.md) e `exemplos/` (.py).
- Decidir sobre zero-padding para melhor ordenação (cap01_...).
- Criar README por capítulo e um índice (TOC) no futuro.
- (Opcional) Adicionar linter, formatação automática e CI quando quisermos rodar testes/formatar código.
- Documentar convenções de nomenclatura e fluxo de contribuição.

