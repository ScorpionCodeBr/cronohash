# time-hash-trustless

**English:** [README.md](README.md) · **Especificação:** [CRONOHASH.pt-BR.md](CRONOHASH.pt-BR.md) · **Spec EN:** [CRONOHASH.md](CRONOHASH.md) · **Discussão:** [DISCUSSION.md](DISCUSSION.md)

## O que é isto

Um repositório avulso, para discussão, do **CronoHash** — o vínculo bilateral hash-tempo, trustless:

> Um hash vinculado ao tempo nos dois lados. Frescor embaixo, âncora em cima.

- **Hash:** `H = SHA-256(canônico || B_F || sal)`, onde `B_F` é o hash do bloco público mais recente na emissão. A assinatura cobre `H`; a folha de Merkle é `SHA-256(H || sig)`.
- **Tempo:** prova-se que o conteúdo foi emitido dentro de uma janela pública estreita `S ∈ [F, A]`, onde `F` é o tempo do bloco de frescor e `A` é o tempo da âncora, com intervalo máximo publicado `0 ≤ h_A − h_F ≤ G_max` (referência: 6 blocos, cerca de 1 hora no Bitcoin).
- **Trustless:** sem autoridade de carimbo, sem relógio central, sem carimbo de provedor. O frescor é lido direto dos cabeçalhos da cadeia. A ancoragem é sem permissão. A verificação é offline. O ancorador é uma conveniência não confiável.

Uma janela, não um segundo exato. Esse limite está declarado na especificação, de propósito.

## O que isto não é

- **Não é uma nova função de hash.** A primitiva é estabelecida: Haber & Stornetta (1991), RFC 3161 (2001), OpenTimestamps (2016). A contribuição aqui é estreita: um compromisso de frescor mais um intervalo máximo de âncora publicado, que transforma uma prova unilateral de “existia até `A`” numa janela bilateral de emissão `[F, A]`.
- **Não é o projeto BlythexPP/CronoHash.** Esse é outro projeto, um algoritmo de hash quântico. Este repo é sobre vínculo hash-tempo para comunicações e registros. Mesmo nome curto na busca, coisa diferente — ver [DISCUSSION.md](DISCUSSION.md).
- **Não é um quebra-cabeça de time-lock.** Um CronoHash não atrasa a abertura. Ele vincula um hash a um tempo.
- **Não é uma implementação pronta.** A especificação (§8 em [CRONOHASH.pt-BR.md](CRONOHASH.pt-BR.md)) está escrita. Sua prova de conceito, não: sem compromisso de frescor, sem checagem de intervalo máximo, sem verificação de `[F, A]` ainda.

## Por que um repo separado

Esta especificação vive dentro do [E-mail Forense](https://github.com/ScorpionCodeBr/forensic-email) como sua camada reutilizável (`HASH_TIME_BINDING.md`, §8). Essa é sua primeira aplicação: e-mails e certidões.

Este repo existe para que o vínculo de tempo em si possa ser discutido por conta própria, sem a bagagem jurídica do e-mail — para contratos, certidões, fotografias, registros públicos, snapshots de banco, dados de oráculo, ou qualquer outra coisa que possa ser hashed.

## Estado

- Especificação: escrita, EN + PT-BR, em [CRONOHASH.pt-BR.md](CRONOHASH.pt-BR.md)
- PoC do §8: ainda não implementada
- Perguntas abertas: ver [DISCUSSION.md](DISCUSSION.md) — `G_max`, fonte do frescor, segunda cadeia, tratamento de reorg

Por favor, discuta nas Issues. Sem dados pessoais nas issues, por favor.
