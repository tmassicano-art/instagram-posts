# Ensine o seu estilo à IA

*O método dos exemplos para a IA entregar um rascunho com a sua cara, sem expor nenhum cliente*

Base: LGPD (Lei 13.709/2018), arts. 12 e 46 · Estatuto da OAB (Lei 8.906/1994), art. 32

## Por que importa

> **Fundamento:** "Os dados anonimizados não serão considerados dados pessoais para os fins desta Lei, salvo quando o processo de anonimização ao qual foram submetidos for revertido [...] ou quando, com esforços razoáveis, puder ser revertido" (LGPD, art. 12). E "o advogado é responsável pelos atos que, no exercício profissional, praticar com dolo ou culpa" (Estatuto da OAB, art. 32).

Pedido solto gera texto genérico: a IA não conhece o seu tom, a ordem em que você argumenta nem o tamanho dos seus parágrafos. Quando você mostra 2 ou 3 trechos que já escreveu, ela passa a seguir esse padrão. O cuidado é um só: o exemplo é a sua peça antiga, e ela tem dados de cliente.

| O risco | A base |
|---|---|
| Colar peça antiga com nome, CPF ou número do processo | LGPD, art. 46 (medidas de segurança contra acesso não autorizado) |
| "Anonimizar" trocando só o nome, mas deixando datas, valores e cidade que identificam | LGPD, art. 12 (se der para reverter, continua sendo dado pessoal) |
| Copiar o rascunho sem revisar | Estatuto, art. 32 (quem assina responde) |

## O método em 3 passos

**1. Separe e anonimize 3 trechos seus.** Escolha trechos curtos (um parágrafo de fatos, um de fundamentação, um de pedidos) de peças que você assinou e de que gosta. Antes de colar, passe pelo checklist abaixo.

- [ ] Troquei nomes por "Cliente A", "Empresa B", "Réu C"
- [ ] Apaguei CPF, CNPJ, RG, endereço, telefone e e-mail
- [ ] Tirei o número do processo, a vara e a comarca
- [ ] Troquei datas e valores exatos por "em data X" e "valor Y"
- [ ] Tirei detalhes que identificam sozinhos (profissão rara, cargo, cidade pequena, fato noticiado)
- [ ] Nada de processo em segredo de justiça, nem anonimizado
- [ ] Uso a IA em conta do escritório, com o treino com as conversas desligado

**2. Cole como modelo de estilo.**

```Prompt · ensinar o estilo
Vou te mostrar 3 trechos escritos por mim. Eles servem só de MODELO DE ESTILO:
não use nenhum fato, nome ou argumento deles.

Analise e me diga, em tópicos curtos:
1. o tom (formal, direto, técnico...);
2. o tamanho médio das frases e dos parágrafos;
3. a ordem em que eu costumo argumentar;
4. as expressões que eu uso e as que eu evito.

Trecho 1 (fatos): ...
Trecho 2 (fundamentação): ...
Trecho 3 (pedidos): ...
```

**3. Peça o rascunho e revise tudo.**

```Prompt · rascunho no seu estilo
Agora escreva um rascunho de [tipo de peça] no MESMO estilo que você descreveu,
com estes fatos (já anonimizados): ...

Regras:
- não invente lei, súmula, julgado nem número de processo;
- onde precisar de citação, escreva [CONFERIR CITAÇÃO];
- marque com [DÚVIDA] tudo o que você deduziu sem estar nos fatos.
```

> **Na prática:** salve a "descrição do estilo" que a IA devolveu no passo 2 num arquivo de texto. Nas próximas peças, cole só essa descrição: você não precisa colar os trechos de novo.

> **Atenção:** os colchetes [CONFERIR CITAÇÃO] e [DÚVIDA] são marcas de revisão para você. Nenhum deles pode sobrar no texto final. Toda citação é conferida na fonte oficial antes de entrar na peça.

> **Erro comum:** achar que trocar o nome do cliente basta. Data, valor e cidade juntos podem identificar a pessoa, e aí o dado continua sendo pessoal (LGPD, art. 12).

## Tabela de decisão

| Se acontecer... | Faça... |
|---|---|
| O rascunho copiou um argumento do seu exemplo | Reforce no pedido: "use os exemplos só como estilo" e apague o trecho |
| O texto ficou longo demais | Peça "frases de até 25 palavras, parágrafos de até 4 linhas" |
| Não há trecho seu que dê para anonimizar | Escreva 3 parágrafos curtos de exemplo, sem caso real |
| Apareceu citação que você não conhece | Retire até conferir no site oficial do tribunal ou no Planalto |

> **Exemplo:** (fictício) A advogada Ana separa um parágrafo de fatos de uma ação de cobrança antiga e troca "Padaria Bom Pão Ltda., de Itu, em 14/03/2024, R$ 18.300,00" por "Empresa B, em data X, valor Y". Cola os 3 trechos, salva a descrição do estilo e, na peça seguinte, recebe um rascunho no seu tom, com 2 marcas [CONFERIR CITAÇÃO] que ela resolve antes de assinar.

## Fontes

- LGPD (Lei 13.709/2018), arts. 12 e 46: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
- Estatuto da Advocacia e da OAB (Lei 8.906/1994), art. 32: https://www.planalto.gov.br/ccivil_03/leis/l8906.htm#art32

Material informativo, sem caráter de consultoria.
