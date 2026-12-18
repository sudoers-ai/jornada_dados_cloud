# E se tivermos que trocar de provedor?

**De:** Mariana, da Plataforma de Dados

> O jurídico pediu um **plano de saída**: se um dia a gente precisar trocar de
> provedor de nuvem, o que vem junto e o que fica preso? Olhei a nossa stack
> (`arquitetura/stack.csv`) e tem um ponto que me preocupa — um componente guarda
> o dado num formato que só aquele provedor lê. Quero isso resolvido: troque esse
> ponto por algo **portável** e escreva o plano de saída, mostrando que cada peça
> roda nos três grandes (AWS, Azure e Google Cloud).

**Está resolvido quando:** a stack `arquitetura/stack.csv` não tem mais nenhum
formato proprietário (a tabela analítica passa a um formato aberto), **e** existe
um `arquitetura/plano_saida.md` que cobre os três provedores e justifica a
portabilidade.

## O que entregar

1. Em `arquitetura/stack.csv`, troque o formato proprietário da tabela analítica
   por um **formato aberto** (Iceberg, Delta, Hudi ou Parquet).
2. Escreva `arquitetura/plano_saida.md`: como cada componente migra para outro
   provedor, citando **AWS, Azure e Google Cloud**, e por que o formato aberto
   destrava a troca.
3. Suba os dois para o lake e confira: `make conferir c=s1`.
