# CronoHash — Vínculo Hash-Tempo Bilateral

**English:** [README.md](README.md) · **Discussão:** [DISCUSSION.md](DISCUSSION.md)

> **Este repositório é uma porta de discussão, não uma cópia da especificação.**
> A fonte normativa única é
> **[github.com/ScorpionCodeBr/forensic-email](https://github.com/ScorpionCodeBr/forensic-email)**,
> em particular
> [`HASH_TIME_BINDING.md` §8](https://github.com/ScorpionCodeBr/forensic-email/blob/main/HASH_TIME_BINDING.md)
> (com versão em português ao lado), `ARCHITECTURE.md` e a implementação de referência
> em `proof-of-concept/`. Se algo aqui um dia divergir daquele repositório, **é ele
> quem manda**. Uma segunda cópia da especificação já viveu aqui e apodreceu até se
> contradizer; veja em [CRONOHASH.pt-BR.md](CRONOHASH.pt-BR.md) o que foi retirado e
> por quê. Por isso esta página evita contagens e números de status que envelhecem
> mal: para a contagem atual de testes, rode `proof-of-concept/run_tests.py` lá; para
> a versão atual, leia `VERSION` lá.

## O que é o CronoHash

Um hash vinculado ao tempo dos dois lados — frescor embaixo, âncora em cima. Na forma
básica, ele responde só *"este conteúdo exato existia no máximo até este bloco
público?"* Na forma de emissão (§8 da especificação normativa), responde à pergunta
mais forte: *"esta forma assinada, comprometida com o frescor, foi montada dentro
desta janela pública estreita `[F, A]`?"* O conteúdo em si pode ter existido antes,
em outra forma. Uma janela, nunca um instante.

É a camada de tempo reutilizável do Forensic Email, sua primeira aplicação, discutida
aqui por si só — para contratos, certificados, fotografias, registros públicos ou
qualquer coisa que você possa hashear.

## As regras atuais, em resumo

Resumo só para orientação; o texto normativo manda.

- **Frescor.** Antes de assinar, o emissor lê o hash do bloco mais recente `B_F`, na
  altura `h_F`, de uma cadeia pública externa qualificada, e o inclui no hash:
  `H = SHA-256(canonical || B_F || salt)`. `F` é o **tempo mediano passado
  (median-time-past) em `h_F`** — a mediana dos 11 blocos que terminam em `h_F`,
  inclusive — nunca o carimbo bruto, escolhido pelo minerador, sozinho.
- **Intervalo.** A altura da âncora deve satisfazer **`1 ≤ h_A − h_F ≤ G_max`**
  (referência: `G_max` = 6 blocos, fixado antes da emissão; o verificador impõe o
  menor entre o valor do bundle e o valor publicado da cadeia, que ele conhece de
  forma independente). O limite inferior é 1, não 0: uma âncora no mesmo bloco
  exigiria que o conteúdo se comprometesse com o hash de um bloco contendo a própria
  âncora.
- **Limite superior.** `A` é atrasado por confirmações: **`A = MTP(h_A + K_A)`**,
  referência `K_A` = 6 — não o carimbo bruto do bloco da âncora, que um único carimbo
  baixo poderia usar para rejeitar falsamente um emissor honesto. Vale também um teto
  publicado de largura: **`W_max = 10800 + 600·gap`** segundos.
- **Janela.** Na configuração de referência, a janela é de **cerca de uma a duas
  horas**, porque o tempo mediano passado atrasa cerca de uma hora em relação ao tempo
  real; numa cadeia mais lenta ou mais irregular, o mesmo `G_max` abrange mais tempo
  de relógio. O verificador reporta o `[F, A]` medido e a sua largura, nunca um
  instante único nem uma largura presumida.
- **Folhas.** Conteúdo assinado ancora a **folha vinculada à assinatura**
  `SHA-256(H || sig)`, de modo que uma chave obtida depois não possa assinar um hash
  antigo já ancorado e jogá-lo para o passado. A forma Lite, sem assinatura, tem folha
  própria, com domínio separado, `SHA-256("FE-LITE-1" || 0x00 || H)`, com frescor
  obrigatório na forma implementada; ela alega só a existência da forma comprometida —
  sem posse de chave, sem tempo de assinatura, sem entrega — e não pode ser promovida
  depois a uma alegação assinada. `H` bruto não é folha em nenhum modo.
- **Sal, com honestidade.** Um sal novo de 256 bits impede pré-computação e ataques de
  dicionário por um observador que não o detém. Ele **não** impede quem detém o sal,
  que testa conteúdos candidatos a um SHA-256 cada um — o sal não é secreto, ele viaja
  com o bundle (revisão adversarial C3, medida no repositório principal). Conteúdo
  curto e previsível deve ser tratado como recuperável por quem tem o sal, e o bundle
  como confidencial.
- **Alegações de um lado só são fracas.** Sem frescor, não há limite inferior: `S ≤ A`
  significa só *não contradito*, e `S > A` contra um carimbo bruto escolhido pelo
  minerador pode rejeitar falsamente uma alegação honesta, já que um bloco carimbado
  baixo pode conter um hash criado depois do horário declarado. Alegações datadas
  pertencem à forma de emissão.
- **"Trustless" é rejeitado de propósito.** O desenho minimiza confiança: sem
  autoridade de carimbo de tempo, sem relógio central, sem carimbo de provedor,
  ancoragem sem permissão, verificação offline contra os cabeçalhos do próprio
  verificador. Mas premissas reais permanecem — a durabilidade e a honestidade da
  maioria da cadeia, a correção dos cabeçalhos que o verificador confere, o dispositivo
  e a chave do emissor, e o emissor de fato seguir o protocolo. Nomeá-las é o ponto;
  "trustless" as esconde.
- **Posse de chave não é identidade.** Uma assinatura mostra quem detinha a chave, não
  qual pessoa era; chave compartilhada, vazada ou roubada assina igual. Nada aqui prova
  entrega, verdade, ou que um cabeçalho `From` seja honesto.

## O que isto não é

- **Não é uma função de hash nova, e provavelmente nem uma combinação nova.** Haber &
  Stornetta (1991), RFC 3161 (2001), OpenTimestamps (2016) e décadas de correio assinado
  e carimbado vieram antes; não foi feita busca exaustiva de arte anterior. A
  contribuição estreita alegada é uma canonicalização especificada com vetor de teste
  congelado, folhas vinculadas à assinatura, um verificador que recusa raízes de
  confiança fornecidas pelo bundle, um mapeamento para as regras de prova com os limites
  declarados e — no §8 — um compromisso de frescor mais um intervalo máximo de âncora
  publicado, transformando uma prova de um lado só numa janela bilateral. Regra de
  protocolo, não primitiva.
- **Não é o projeto BlythexPP/CronoHash**, outro projeto (um algoritmo de hash resistente
  a quantum). Mesmo nome curto na busca, coisa diferente.
- **Não é um quebra-cabeça de trava de tempo.** Um CronoHash não atrasa a abertura; ele
  vincula um hash a um tempo.

## Estado real

Implementado e testado no repositório principal — inclusive o FE4 (nomes de anexo, tipos
e a árvore MIME vinculados) dentro da janela bilateral do §8 no `cronohash-bundle/2`,
conferido pelo verificador de produção, e a forma Lite acima. Esse caminho é exercitado
num **laboratório regtest e sobre cabeçalhos reais congelados; nenhuma âncora do §8 já
foi executada ao vivo**. O `cronohash-bundle/1` continua FE3, com nomes e tipos de anexo
não vinculados. O recibo de servidor e o Completo existem no verificador de produção
(`cronohash-bundle/3`), só nesse laboratório regtest — atestação assinada de quem detinha
a chave fixada, nunca entrega observada nem leitura, e ainda sem recibo de cliente. A
única âncora ao vivo observada é uma folha de teste OpenTimestamps **não assinada**,
conferida offline num bloco Bitcoin real, um calendário de quatro: não é âncora assinada,
não é §8. Há um app local em português primeiro e um instalador Windows 11 sem
assinatura digital, testado como usuário no Wine em modo Windows 11; o Windows 11 real
ainda não foi retestado pelo autor, e esse reteste é a prova final. O download, o SHA-256 e a nota do SmartScreen moram no [repositório principal](https://github.com/ScorpionCodeBr/forensic-email/blob/main/README.pt-BR.md#baixar-para-windows). A diversidade de
e-mails foi medida só num corpus sintético — que mede as formas que lhe foram ditas,
não um percentual do e-mail real — e **não há adoção, nem implantação, nem serviço de
ancoragem, nem revisão independente do código** — os testes, e uma auditoria interna
adversarial que fechou seis furos reais, foram escritos pelo mesmo projeto que escreveu
o código. Uma cadeia que o
próprio projeto minera prova o caminho do código, não resistência à reorganização de
ninguém.

Se você constrói clientes de correio, trabalha com prova digital ou faz criptografia:
pegue, ataque, melhore. As perguntas abertas estão em [DISCUSSION.md](DISCUSSION.md).
Nenhuma permissão necessária (MIT).
