# Checklist de Revisão Independente — CronoHash

Este repositório é a porta de entrada para discussão; a especificação normativa e o código de referência vivem em `ScorpionCodeBr/forensic-email`. Use este checklist ao revisar a proposta *"frescor abaixo, âncora acima, uma janela e não um instante"*:

- [ ] **Limite inferior (frescor):** Verifique o que impede um atacante de antedatar um compromisso antes de a fonte de frescor existir.
- [ ] **Limite superior (âncora):** Verifique como o compromisso entra em uma árvore Merkle ancorada em timechain pública e como a profundidade de confirmações limita a pós-datação.
- [ ] **Semântica de janela:** Confirme que nenhuma API, interface ou laudo colapsa o intervalo `[inferior, superior]` em um único instante enganoso.
- [ ] **Escopo de chave e assinatura:** Confira se a assinatura do autor cobre bytes canônicos (incluindo sal e anexos) sem ambiguidade.
- [ ] **Verificação offline:** Confirme que um terceiro cético consegue verificar o pacote sem contatar o remetente nem confiar em servidor central.
- [ ] **Limites honestos:** Confirme que a documentação declara claramente o que o protocolo não prova (comprometimento do dispositivo, autoria humana vs. posse da chave, reorganizações profundas).
