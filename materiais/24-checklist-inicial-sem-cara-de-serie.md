# A IA que caça petição inicial em série

*Checklist para usar IA na inicial sem que ela pareça litigância abusiva*

Base: Recomendação CNJ 159/2024, arts. 2º e 3º e Anexos A e B · STJ, Tema 1198 · CPC, arts. 80 e 321

## Por que importa

| O fato | A fonte |
|---|---|
| O Bastião usa IA para identificar demandas repetitivas e litigância abusiva: analisa petições iniciais e documentos anexados, identifica padrões de repetição, emite alertas e etiquetas e classifica processos em lote | CNJ, Agência CNJ de Notícias, 09/12/2026 |
| Criado no TJPE, o Bastião foi nacionalizado em abril de 2026 pelo Conecta, do Programa Justiça 4.0, para uso pelos demais tribunais | idem |
| O CNJ recomenda aos tribunais sistemas de inteligência de dados que identifiquem padrões de conduta abusiva e enviem alertas aos magistrados | Recomendação CNJ 159/2024, Anexo C, item 2 |

> **Fundamento:** entre as condutas potencialmente abusivas, o CNJ lista a "distribuição de ações judiciais semelhantes, com petições iniciais que apresentam informações genéricas e causas de pedir idênticas, frequentemente diferenciadas apenas pelos dados pessoais das partes envolvidas, sem a devida particularização dos fatos do caso concreto" (Recomendação CNJ 159/2024, Anexo A, item 7).

> **Fundamento:** o STJ fixou que, "constatados indícios de litigância abusiva, o juiz pode exigir, de modo fundamentado e com observância à razoabilidade do caso concreto, a emenda da petição inicial a fim de demonstrar o interesse de agir e a autenticidade da postulação, respeitadas as regras de distribuição do ônus da prova" (Tema 1198, REsp 2.021.665, Corte Especial, julgado por maioria).

> **Atenção:** usar IA não é litigância abusiva. O que a Recomendação aponta são indícios, a serem vistos em conjunto (art. 2º). O risco é a IA produzir, em escala, exatamente o padrão que a lista descreve: o mesmo texto para clientes diferentes.

## O que costuma acender o alerta

| Indício (Anexo A) | Como a IA pode produzi-lo sem você perceber |
|---|---|
| Inicial genérica, com causa de pedir idêntica e só os dados pessoais trocados (item 7) | Mesmo prompt e mesmo modelo para todos os clientes da tese |
| Causas de pedir alternativas, ligadas por hipóteses (item 8) | Texto do tipo "caso o réu não tenha..., caso tenha..." |
| Pedidos vagos, hipotéticos ou sem relação com a causa de pedir (item 9) | Lista de pedidos copiada do modelo, sem conferir o caso |
| Procuração incompleta ou com assinatura eletrônica não qualificada (item 11) | Procuração antiga reaproveitada no lote |
| Sem documentos essenciais da relação jurídica (item 12) | A peça fica pronta antes da documentação |
| Valor da causa elevado e aleatório (item 16) | Valor sugerido pela IA, sem cálculo |
| Justiça gratuita sem comprovação mínima (item 1) | Pedido padrão de gratuidade em todas as iniciais |
| Pedido padronizado de dispensa da audiência de conciliação (item 2) | Parágrafo fixo do modelo |

## Antes de distribuir

- [ ] Os fatos foram escritos a partir da conversa com este cliente e dos documentos dele, com datas, valores e circunstâncias próprias.
- [ ] Li a peça inteira e retirei o que não se aplica a este caso (hipóteses, pedidos e parágrafos de modelo).
- [ ] Cada pedido tem ligação lógica com a causa de pedir.
- [ ] Procuração atualizada, completa, com a assinatura e a data conferidas.
- [ ] Documentos que comprovam minimamente a relação jurídica (contrato, extrato, fatura, protocolo) estão juntados e legíveis.
- [ ] Comprovante de residência atual, coerente com o endereço da qualificação.
- [ ] Gratuidade, se pedida, acompanhada de documentos da situação econômica atual.
- [ ] Valor da causa calculado, com a conta demonstrada.
- [ ] Tentativa de solução administrativa comprovada, quando houver (protocolo, reclamação, resposta).
- [ ] Se o mesmo pedido já foi extinto sem resolução de mérito, a ação anterior está mencionada, com pedido de distribuição por dependência (CPC, art. 286, II).
- [ ] Toda lei e todo julgado citados foram conferidos na fonte oficial.

## Prompt para revisar a inicial antes de protocolar

```Prompt · Revisão de particularização da inicial
Você vai revisar uma petição inicial que eu redigi com apoio de IA.
O objetivo é verificar se ela trata do caso concreto deste cliente
ou se parece um texto genérico de série.

1. Liste cada frase dos fatos que serviria, sem mudança, para qualquer
   outro cliente com a mesma tese.
2. Aponte causas de pedir alternativas ou hipotéticas ("caso...", "se...").
3. Verifique se cada pedido decorre logicamente da causa de pedir.
4. Indique quais documentos a peça menciona e quais fatos estão sem
   documento correspondente.
5. Não invente fatos nem preencha lacunas: onde faltar informação,
   escreva [PERGUNTAR AO CLIENTE].

Antes de colar, troquei nomes, CPF, endereço e número do processo
por "Cliente A", "Réu B" e "Processo X".

[cole aqui a peça anonimizada]
```

> **Na prática:** use a IA para a estrutura, o direito e a revisão. Os fatos, os documentos e a conferência final são do advogado que assina, e é isso que diferencia uma ação legítima de uma ação de série.

## Se o juiz mandar emendar

| Situação | O que fazer |
|---|---|
| Despacho exige procuração atualizada, declarações ou documentos | Cumpra no prazo de 15 dias (CPC, art. 321) e junte tudo de uma vez |
| Despacho genérico, sem indicar o que falta | Peça que o juízo indique com precisão o que deve ser corrigido (art. 321, parte final) |
| Exigência que inverte indevidamente o ônus da prova | Cumpra o que for razoável e demonstre o limite: o Tema 1198 manda respeitar as regras de distribuição do ônus da prova |
| Designação de audiência para ouvir o cliente (Anexo B, item 2) | Prepare o cliente: ele deve conhecer a ação e o pedido |

> **Erro comum:** desistir da ação logo depois do despacho que pede documentos. A própria Recomendação lista essa desistência como conduta potencialmente abusiva (Anexo A, item 3).

> **Atenção:** a litigância de má-fé tem hipóteses próprias, como alterar a verdade dos fatos e proceder de modo temerário (CPC, art. 80, II e V). Fatos inventados pela IA e não conferidos colocam a peça nessa zona de risco.

## Fontes

- CNJ, "Webinário apresenta ferramenta de IA que identifica litigância abusiva", 09/12/2026: https://www.cnj.jus.br/webinario-apresenta-ferramenta-de-ia-que-identifica-litigancia-abusiva/
- Recomendação CNJ 159/2024 (vigente): https://atos.cnj.jus.br/atos/detalhar/5822
- STJ, Tema 1198 (REsp 2.021.665, Corte Especial): https://processo.stj.jus.br/processo/revista/inteiroteor/?num_registro=202202627536&dt_publicacao=11%2F06%2F2026
- Código de Processo Civil (Lei 13.105/2015), arts. 80, 286 e 321: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm

Material informativo, sem caráter de consultoria.
