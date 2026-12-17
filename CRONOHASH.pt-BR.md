# CronoHash — a especificação mudou de lugar (esta cópia foi retirada)

**English:** [CRONOHASH.md](CRONOHASH.md)

A especificação normativa está, e sempre esteve, no repositório principal:
**[`HASH_TIME_BINDING.md` em ScorpionCodeBr/forensic-email](https://github.com/ScorpionCodeBr/forensic-email/blob/main/HASH_TIME_BINDING.md)**
(§8 para a forma de emissão, com versão em português ao lado), com `ARCHITECTURE.md` e
a implementação de referência junto. Em caso de qualquer divergência, é aquele
repositório quem manda. Para um resumo atual, veja [README.pt-BR.md](README.pt-BR.md).

## Por que a cópia que vivia aqui foi retirada

Este arquivo guardava uma cópia da especificação tirada na Rodada 5 (2026-12-09) e
deixada congelada enquanto o repositório principal seguia andando. Uma auditoria externa
a encontrou contradizendo a especificação atual em sete regras. Em vez de ressincronizar
uma segunda cópia — que apodreceria de novo do mesmo jeito —, a cópia foi removida, para
que ninguém copie regras velhas para dentro de uma implementação. O texto antigo continua
no histórico do git deste repositório, para rastreabilidade; é história, não especificação.

As sete contradições, brevemente:

1. **"Trustless"** no título e no §8.4. A especificação atual rejeita a palavra de
   propósito: o desenho minimiza confiança, e as premissas que restam são nomeadas.
2. **Intervalo a partir de zero**: `0 ≤ h_A − h_F ≤ G_max`. Atual:
   `1 ≤ h_A − h_F ≤ G_max` — uma âncora no mesmo bloco não pode ser emitida honestamente.
3. **Janela de "minutos a cerca de uma hora".** Referência atual: cerca de uma a duas
   horas, porque `F` é o tempo mediano passado, que atrasa cerca de uma hora em relação
   ao tempo real.
4. **Um tempo de âncora `A` genérico.** Atual: `A = MTP(h_A + K_A)`, referência
   `K_A` = 6, mais um teto publicado de largura `W_max = 10800 + 600·gap` segundos.
5. **"O sal impede ataques de dicionário"**, sem qualificação. Refutado para quem detém o
   sal (revisão adversarial C3, medida): o sal não é secreto, e conteúdo curto e
   previsível é recuperável por quem o detém.
6. **"§8 ainda não implementada"**, com uma contagem velha de testes. O §8 foi desde então
   implementado e testado no repositório principal — em laboratório regtest e sobre
   cabeçalhos reais congelados, nunca ancorado ao vivo. Contagens pertencem àquele lugar,
   não a uma cópia.
7. **A regra velha de um lado só** ("falso se, e somente se, `S > A`"). Atual: `S ≤ A`
   significa só *não contradito*, e `S > A` contra um carimbo bruto escolhido pelo
   minerador pode rejeitar falsamente uma alegação honesta.

Se você chegou aqui por um link para a especificação antiga: siga o link normativo acima
e, por favor, atualize o link.
