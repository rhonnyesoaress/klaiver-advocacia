# Verificação jurídica do site: Rhayron Klaiver Advocacia

- **Página verificada:** `index.html`. Conferi que é idêntico ao site no ar em https://klaiver-advocacia.vercel.app (comparação feita em 02/12/2026).
- **Data da conferência:** 02/12/2026.
- **Verificador:** Verificador Jurídico.
- **Método:** cada trecho foi conferido no texto oficial em vigor, baixado nesta data de:
  - Planalto, na versão compilada, já sem o texto revogado;
  - gov.br (INSS);
  - OAB;
  - TST.

  Cópias das fontes estão em `qa/tmp/juridico/fontes/`. Nada foi confirmado de memória.

## Resumo

| Status | Quantidade |
|---|---|
| CONFIRMADO | 44 |
| IMPRECISO | 2 |
| DESATUALIZADO | 0 |
| INCORRETO | 0 |
| NÃO VERIFICÁVEL | 2 |
| **Total** | **48** |

**Problemas que pedem correção:**

1. **F2b – "saque do FGTS com multa de 40%" (IMPRECISO).** Quem aderiu ao saque-aniversário **não** pode sacar o saldo do FGTS na demissão sem justa causa. Pode sacar só a multa (Lei 8.036/1990, arts. 20-A, §2º, II, e 20-D, §7º). Muitos trabalhadores aderiram a essa modalidade e podem criar uma expectativa errada.
2. **F3a – requisitos do vínculo sem carteira (IMPRECISO).** A palavra "frequente" não serve para quem trabalha em casa de família. Nesse caso, a lei exige trabalho em **mais de 2 dias por semana** (LC 150/2015, art. 1º). Uma diarista que vai 1 ou 2 vezes por semana pode concluir, errado, que tem vínculo.

**Itens que não consegui confirmar na fonte oficial (NÃO VERIFICÁVEL):**

- o número de inscrição OAB/PB 34.764;
- se "Rhayron Klaiver Advocacia" corresponde a uma sociedade registrada.

O Cadastro Nacional dos Advogados (cna.oab.org.br) recusou a consulta automática (erro 405). Os detalhes estão em T2 e S1.

**Aviso de mudança recente, sem erro no site:** a **Emenda Constitucional nº 141, de 16/10/2026**, alterou o art. 7º da Constituição:

- jornada normal de até 40 horas semanais, implantada de forma progressiva;
- 2 dias de repouso semanal remunerado.

O site não cita números de jornada, então nada fica errado hoje. Qualquer texto futuro sobre horas extras ou jornada precisa seguir a redação nova.

---

## 1. Topo (hero)

### T1 – "Você, trabalhador, tem direitos." / "Atuação em Direito Trabalhista, Previdenciário (INSS) e Civil na Paraíba."
- **Onde:** topo da página (título e subtítulo).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 7º, caput. https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm
- **Texto da lei:** "São direitos dos trabalhadores urbanos e rurais, além de outros que visem à melhoria de sua condição social: [...]"
- **Observação:** é uma afirmação genérica, sem promessa de resultado. Está em linha com o art. 3º do Provimento 205/2021 (ver R3).

### T2 – "Rhayron Klaiver · Advogado · OAB/PB 34.764"
- **Onde:** topo da página (linha de identificação). O mesmo texto se repete no rodapé.
- **Status:** NÃO VERIFICÁVEL.
- **Fonte tentada:** Cadastro Nacional dos Advogados, https://cna.oab.org.br. A consulta automática por inscrição 34764/PB foi recusada (HTTP 405, porque o site exige navegador e captcha).
- **Base da exigência:** Código de Ética e Disciplina da OAB, art. 44: "Na publicidade profissional que promover [...] o advogado fará constar seu nome ou o da sociedade de advogados, o número ou os números de inscrição na OAB." O site cumpre a exigência de **mostrar** nome e número. O que não pude confirmar é se o número está correto.
- **Correção sugerida:** nenhuma no texto. Peço que alguém confira o número à mão em cna.oab.org.br, com a inscrição 34764 e a seccional PB.

## 2. Sobre

### S1 – "A Rhayron Klaiver Advocacia é o escritório do advogado Rhayron Klaiver, na Paraíba."
- **Onde:** seção Sobre (primeiro parágrafo). O nome também aparece na logo, no título da página e no rodapé.
- **Status:** NÃO VERIFICÁVEL.
- **Fonte:** Estatuto da Advocacia (Lei 8.906/1994), art. 16, caput e §4º. https://www.planalto.gov.br/ccivil_03/leis/l8906.htm
- **Texto da lei:**
  - art. 16, caput: "Não são admitidas a registro nem podem funcionar todas as espécies de sociedades de advogados que [...] adotem denominação de fantasia [...]";
  - art. 16, §4º: "A denominação da sociedade unipessoal de advocacia deve ser obrigatoriamente formada pelo nome do seu titular, completo ou parcial, com a expressão 'Sociedade Individual de Advocacia'."
- **Por que não deu para confirmar:**
  - o site não diz que existe uma sociedade, só um "escritório";
  - não consegui consultar o cadastro de sociedades da OAB (CNSA) nem o CNA.

  A identificação exigida pelo CED, art. 44 (nome do advogado e número da OAB), já está presente.
- **Correção sugerida:** confirmar com o cliente se existe sociedade individual registrada na OAB/PB.
  - **Se existir:** usar a razão social registrada no rodapé, por exemplo "Rhayron Klaiver Sociedade Individual de Advocacia", com o número de registro.
  - **Se não existir:** o Maestro decide com o cliente se mantém a marca "Rhayron Klaiver Advocacia". A identificação principal continua sendo "Rhayron Klaiver · Advogado · OAB/PB 34.764".

## 3. Áreas de atuação

### 3.1 Direito Trabalhista

#### A1 – "Para quem trabalha ou já trabalhou, com ou sem carteira assinada, e quer entender e defender seus direitos."
- **Onde:** Áreas › Direito Trabalhista (texto de abertura).
- **Status:** CONFIRMADO.
- **Fonte:** CLT, art. 3º. https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm
- **Texto da lei:** "Considera-se empregado toda pessoa física que prestar serviços de natureza não eventual a empregador, sob a dependência deste e mediante salário." A lei não exige carteira assinada para que exista vínculo.

#### A2 – "Verbas rescisórias não pagas"
- **Onde:** Áreas › Direito Trabalhista (item 1).
- **Status:** CONFIRMADO.
- **Fonte:** CLT, art. 477, caput e §8º (redação da Lei 13.467/2017). https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm
- **Texto da lei:**
  - caput: "Na extinção do contrato de trabalho, o empregador deverá [...] realizar o pagamento das verbas rescisórias no prazo e na forma estabelecidos neste artigo.";
  - §8º: "A inobservância do disposto no § 6º deste artigo sujeitará o infrator à multa [...] bem assim ao pagamento da multa a favor do empregado, em valor equivalente ao seu salário [...]".

#### A3 – "Trabalho sem carteira assinada (reconhecimento de vínculo)"
- **Onde:** Áreas › Direito Trabalhista (item 2).
- **Status:** CONFIRMADO.
- **Fonte:** CLT, arts. 3º e 29. https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm
- **Texto da lei:** art. 29: "O empregador terá o prazo de 5 (cinco) dias úteis para anotar na CTPS, em relação aos trabalhadores que admitir, a data de admissão, a remuneração e as condições especiais, se houver [...]".

#### A4 – "Horas extras e adicional noturno"
- **Onde:** Áreas › Direito Trabalhista (item 3).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 7º, IX e XVI; CLT, arts. 59 e 73. https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm e https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm
- **Texto da lei:**
  - CF, art. 7º, IX: "remuneração do trabalho noturno superior à do diurno";
  - CF, art. 7º, XVI: "remuneração do serviço extraordinário superior, no mínimo, em cinqüenta por cento à do normal";
  - CLT, art. 73: "[...] o trabalho noturno terá remuneração superior a do diurno e, para esse efeito, sua remuneração terá um acréscimo de 20 % (vinte por cento), pelo menos, sobre a hora diurna."
- **Observação:** a EC 141/2026 deu nova redação ao art. 7º, XIII (jornada de até 40 horas semanais, implantada aos poucos pelo art. 6º da EC 141). O item do site continua correto porque não traz números.

#### A5 – "FGTS não depositado"
- **Onde:** Áreas › Direito Trabalhista (item 4).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 7º, III; Lei 8.036/1990, art. 15. https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm
- **Texto da lei:** art. 15: "[...] todos os empregadores ficam obrigados a depositar, até o vigésimo dia de cada mês, em conta vinculada, a importância correspondente a 8% (oito por cento) da remuneração paga ou devida, no mês anterior, a cada trabalhador [...]".

#### A6 – "Adicional de insalubridade e de periculosidade"
- **Onde:** Áreas › Direito Trabalhista (item 5).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 7º, XXIII; CLT, arts. 189, 192 e 193. https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm
- **Texto da lei:**
  - CF, art. 7º, XXIII: "adicional de remuneração para as atividades penosas, insalubres ou perigosas, na forma da lei";
  - CLT, art. 192: "O exercício de trabalho em condições insalubres, acima dos limites de tolerância [...] assegura a percepção de adicional respectivamente de 40%, 20% e 10% do salário-mínimo da região [...]";
  - CLT, art. 193: "São consideradas atividades ou operações perigosas [...]".

#### A7 – "Acidente de trabalho e doença ocupacional"
- **Onde:** Áreas › Direito Trabalhista (item 6).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 7º, XXVIII; Lei 8.213/1991, arts. 19 e 20. https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm
- **Texto da lei:**
  - CF, art. 7º, XXVIII: "seguro contra acidentes de trabalho, a cargo do empregador, sem excluir a indenização a que este está obrigado, quando incorrer em dolo ou culpa";
  - Lei 8.213, art. 20: "Consideram-se acidente do trabalho [...] I - doença profissional [...]; II - doença do trabalho [...]".

  "Doença ocupacional" é o nome usado no dia a dia para essas duas doenças.

#### A8 – "Assédio moral e justa causa aplicada sem motivo"
- **Onde:** Áreas › Direito Trabalhista (item 7).
- **Status:** CONFIRMADO.
- **Fonte:** CLT, arts. 223-B, 223-C, 482 e 483. https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm
- **Texto da lei:**
  - art. 223-C: "A honra, a imagem, a intimidade, a liberdade de ação, a autoestima, a sexualidade, a saúde, o lazer e a integridade física são os bens juridicamente tutelados inerentes à pessoa física.";
  - art. 482: "Constituem justa causa para rescisão do contrato de trabalho pelo empregador: [...]". É uma lista fechada de motivos.
- **Observação:** a CLT não tem um artigo que use as palavras "assédio moral" para empresas privadas. A proteção vem dos arts. 223-B e 223-C (dano extrapatrimonial) e do art. 483 (rescisão indireta). O item lista um tema de atuação e não afirma nada errado.

### 3.2 Direito Previdenciário (INSS)

#### A9 – "Orientação em pedidos ao INSS, recursos e ações judiciais quando o benefício é negado, cortado ou calculado com erro."
- **Onde:** Áreas › Direito Previdenciário (texto de abertura).
- **Status:** CONFIRMADO.
- **Fonte:** Decreto 3.048/1999, art. 305, I (redação do Decreto 10.410/2020); Constituição Federal, art. 5º, XXXV. https://www.planalto.gov.br/ccivil_03/decreto/d3048.htm
- **Texto da lei:**
  - Decreto 3.048, art. 305: "Compete ao CRPS processar e julgar: I - os recursos das decisões proferidas pelo INSS nos processos de interesse de seus beneficiários";
  - CF, art. 5º, XXXV: "a lei não excluirá da apreciação do Poder Judiciário lesão ou ameaça a direito".

#### A10 – "Aposentadoria programada, por idade (urbana e rural), especial e regras de transição"
- **Onde:** Áreas › Direito Previdenciário (item 1).
- **Status:** CONFIRMADO.
- **Fonte:** Decreto 3.048/1999, art. 25, I (redação do Decreto 10.410/2020); EC 103/2019, art. 18. https://www.planalto.gov.br/ccivil_03/decreto/d3048.htm e https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc103.htm
- **Texto da lei:**
  - Decreto 3.048, art. 25, I: "a) aposentadoria por incapacidade permanente; b) aposentadoria programada; c) aposentadoria por idade do trabalhador rural; d) aposentadoria especial; e) auxílio por incapacidade temporária [...]";
  - EC 103, art. 18: "O segurado [...] filiado ao Regime Geral de Previdência Social até a data de entrada em vigor desta Emenda Constitucional poderá aposentar-se quando preencher, cumulativamente, os seguintes requisitos: I - 60 (sessenta) anos de idade, se mulher, e 65 (sessenta e cinco) anos de idade, se homem; e II - 15 (quinze) anos de contribuição [...]".
- **Observação:** depois da EC 103/2019, a aposentadoria por idade **urbana** só existe como regra de transição (art. 18) ou por direito adquirido. Para quem começou a contribuir depois de 13/11/2019, o benefício se chama "aposentadoria programada". Como o item cita as duas coisas e também "regras de transição", está correto.

#### A11 – "Auxílio por incapacidade temporária (antigo auxílio-doença)"
- **Onde:** Áreas › Direito Previdenciário (item 2).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 201, I (redação da EC 103/2019); Decreto 3.048/1999, art. 71 (redação do Decreto 10.410/2020). https://www.planalto.gov.br/ccivil_03/decreto/d3048.htm
- **Texto da lei:**
  - CF, art. 201, I: "cobertura dos eventos de incapacidade temporária ou permanente para o trabalho e idade avançada";
  - Decreto 3.048, art. 71: "O auxílio por incapacidade temporária será devido ao segurado que [...] ficar incapacitado para o seu trabalho ou para a sua atividade habitual por mais de quinze dias consecutivos [...]".
- **Observação:** a Lei 8.213/1991, art. 59, ainda usa o nome "auxílio-doença". O nome novo vem da Constituição e do Regulamento, e é o que o INSS usa. "Antigo auxílio-doença" é uma forma correta de apresentar ao leitor.

#### A12 – "Aposentadoria por incapacidade permanente (antiga aposentadoria por invalidez)"
- **Onde:** Áreas › Direito Previdenciário (item 3).
- **Status:** CONFIRMADO.
- **Fonte:** Decreto 3.048/1999, art. 43 (redação do Decreto 10.410/2020). https://www.planalto.gov.br/ccivil_03/decreto/d3048.htm
- **Texto da lei:** "A aposentadoria por incapacidade permanente, uma vez cumprido o período de carência exigido, quando for o caso, será devida ao segurado que [...] for considerado incapaz para o trabalho e insuscetível de reabilitação [...]".
- **Observação:** a Lei 8.213/1991, art. 42, ainda usa "aposentadoria por invalidez", o que confirma que esse é o nome antigo.

#### A13 – "Benefício de Prestação Continuada (BPC/LOAS) para idosos e pessoas com deficiência"
- **Onde:** Áreas › Direito Previdenciário (item 4).
- **Status:** CONFIRMADO.
- **Fonte:** Lei 8.742/1993, art. 20, caput. https://www.planalto.gov.br/ccivil_03/leis/l8742.htm
- **Texto da lei:** "O benefício de prestação continuada é a garantia de um salário-mínimo mensal à pessoa com deficiência e ao idoso com 65 (sessenta e cinco) anos ou mais que comprovem não possuir meios de prover a própria manutenção nem de tê-la provida por sua família."
- **Observação:** o BPC é um benefício **assistencial**, não previdenciário, mas é o INSS que cuida dele. A pergunta F5 explica isso corretamente.

#### A14 – "Pensão por morte"
- **Onde:** Áreas › Direito Previdenciário (item 5).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 201, V; Decreto 3.048/1999, art. 105. https://www.planalto.gov.br/ccivil_03/decreto/d3048.htm
- **Texto da lei:** Decreto 3.048, art. 105: "A pensão por morte será devida ao conjunto dos dependentes do segurado que falecer, aposentado ou não [...]".

#### A15 – "Salário-maternidade e auxílio-acidente"
- **Onde:** Áreas › Direito Previdenciário (item 6).
- **Status:** CONFIRMADO.
- **Fonte:** Decreto 3.048/1999, arts. 93 e 104; Lei 8.213/1991, art. 86. https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm
- **Texto da lei:**
  - Decreto 3.048, art. 93: "O salário-maternidade é devido à segurada da previdência social, durante cento e vinte dias [...]";
  - Lei 8.213, art. 86: "O auxílio-acidente será concedido, como indenização, ao segurado quando, após consolidação das lesões decorrentes de acidente de qualquer natureza, resultarem seqüelas que impliquem redução da capacidade para o trabalho que habitualmente exercia."

#### A16 – "Revisão de benefícios e recurso contra benefício negado ou cortado"
- **Onde:** Áreas › Direito Previdenciário (item 7).
- **Status:** CONFIRMADO.
- **Fonte:** Decreto 3.048/1999, art. 305, I e §1º. https://www.planalto.gov.br/ccivil_03/decreto/d3048.htm
- **Texto da lei:** veja A9 e F4a.

### 3.3 Direito Civil

#### A17 – "Contratos: elaboração, revisão e descumprimento"
- **Onde:** Áreas › Direito Civil (item 1).
- **Status:** CONFIRMADO.
- **Fonte:** Código Civil, arts. 389 e 421. https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
- **Texto da lei:**
  - art. 389: "Não cumprida a obrigação, responde o devedor por perdas e danos, mais juros, atualização monetária e honorários de advogado.";
  - art. 421: "A liberdade contratual será exercida nos limites da função social do contrato."

#### A18 – "Cobranças e dívidas"
- **Onde:** Áreas › Direito Civil (item 2).
- **Status:** CONFIRMADO.
- **Fonte:** Código Civil, art. 389. Link e texto em A17.

#### A19 – "Indenização por danos materiais e morais"
- **Onde:** Áreas › Direito Civil (item 3).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 5º, X; Código Civil, arts. 186 e 927.
- **Texto da lei:**
  - CF, art. 5º, X: "são invioláveis a intimidade, a vida privada, a honra e a imagem das pessoas, assegurado o direito a indenização pelo dano material ou moral decorrente de sua violação";
  - CC, art. 927: "Aquele que, por ato ilícito (arts. 186 e 187), causar dano a outrem, fica obrigado a repará-lo."

#### A20 – "Direito do consumidor: cobrança indevida, negativação e produtos com defeito"
- **Onde:** Áreas › Direito Civil (item 4).
- **Status:** CONFIRMADO.
- **Fonte:** Código de Defesa do Consumidor (Lei 8.078/1990), arts. 12, 18, 42 e 43. https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm
- **Texto da lei:**
  - art. 42, parágrafo único: "O consumidor cobrado em quantia indevida tem direito à repetição do indébito, por valor igual ao dobro do que pagou em excesso [...] salvo hipótese de engano justificável.";
  - art. 43, §1º: "[...] não podendo conter informações negativas referentes a período superior a cinco anos.";
  - art. 18: "Os fornecedores de produtos de consumo duráveis ou não duráveis respondem solidariamente pelos vícios de qualidade ou quantidade [...]".

#### A21 – "Aluguel e questões envolvendo imóveis"
- **Onde:** Áreas › Direito Civil (item 5).
- **Status:** CONFIRMADO.
- **Fonte:** Lei do Inquilinato (Lei 8.245/1991), art. 1º. https://www.planalto.gov.br/ccivil_03/leis/l8245.htm
- **Texto da lei:** "A locação de imóvel urbano regula-se pelo disposto nesta lei".

#### A22 – "Família: divórcio, guarda e pensão alimentícia"
- **Onde:** Áreas › Direito Civil (item 6).
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 226, §6º (redação da EC 66/2010); Código Civil, arts. 1.583 e 1.694.
- **Texto da lei:**
  - CF, art. 226, §6º: "O casamento civil pode ser dissolvido pelo divórcio.";
  - CC, art. 1.583: "A guarda será unilateral ou compartilhada.";
  - CC, art. 1.694: "Podem os parentes, os cônjuges ou companheiros pedir uns aos outros os alimentos de que necessitem para viver [...]".

#### A23 – "Sucessões: inventário e partilha de bens"
- **Onde:** Áreas › Direito Civil (item 7).
- **Status:** CONFIRMADO.
- **Fonte:** Código Civil, art. 1.784; CPC (Lei 13.105/2015), art. 610. https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm
- **Texto da lei:**
  - CC, art. 1.784: "Aberta a sucessão, a herança transmite-se, desde logo, aos herdeiros legítimos e testamentários.";
  - CPC, art. 610, §1º: "Se todos forem capazes e concordes, o inventário e a partilha poderão ser feitos por escritura pública [...]".

## 4. Como funciona

### C1 – "Ouvimos sua história, vemos seus documentos e explicamos os caminhos possíveis, com os riscos de cada um."
- **Onde:** Como funciona › passo 2.
- **Status:** CONFIRMADO. O texto segue o dever ético do advogado.
- **Fonte:** Código de Ética e Disciplina da OAB (Resolução CFOAB 02/2015), art. 9º. https://www.oab.org.br/arquivos/resolucao-n-022015-ced-2030601765.pdf
- **Texto da norma:** "O advogado deve informar o cliente, de modo claro e inequívoco, quanto a eventuais riscos da sua pretensão, e das consequências que poderão advir da demanda."

### C2 – "Se você decidir seguir, os honorários são combinados em contrato escrito"
- **Onde:** Como funciona › passo 3.
- **Status:** CONFIRMADO.
- **Fonte:** Código de Ética e Disciplina da OAB, art. 48; Estatuto da Advocacia (Lei 8.906/1994), art. 22.
- **Texto da norma:**
  - CED, art. 48: "A prestação de serviços profissionais por advogado, individualmente ou integrado em sociedades, será contratada, preferentemente, por escrito.";
  - CED, art. 48, §1º: o contrato deve "estabelecer, porém, com clareza e precisão, o seu objeto, os honorários ajustados, a forma de pagamento [...]".
- **Observação:** o site não cita valores, formas de pagamento nem gratuidade. Isso está de acordo com o Provimento 205/2021, art. 3º, I.

## 5. Perguntas frequentes

### F1 – "Qual é o prazo para entrar com uma ação trabalhista?"

#### F1a – "Você tem até 2 anos depois do fim do contrato para entrar com a ação."
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 7º, XXIX (redação da EC 28/2000); CLT, art. 11 (redação da Lei 13.467/2017).
- **Texto da lei:**
  - CF: "ação, quanto aos créditos resultantes das relações de trabalho, com prazo prescricional de cinco anos para os trabalhadores urbanos e rurais, até o limite de dois anos após a extinção do contrato de trabalho";
  - CLT, art. 11: "A pretensão quanto a créditos resultantes das relações de trabalho prescreve em cinco anos para os trabalhadores urbanos e rurais, até o limite de dois anos após a extinção do contrato de trabalho."
- **Melhoria opcional (não é erro):**
  - quando o aviso prévio é indenizado, o prazo de 2 anos começa no fim do aviso (TST, OJ 83 da SBDI-1: "A prescrição começa a fluir no final da data do término do aviso prévio. Art. 487, § 1º, CLT.");
  - contra menores de 18 anos o prazo não corre (CLT, art. 440).

  Como o texto do site leva o leitor a agir antes do prazo, e não depois, a simplificação não traz risco.

#### F1b – "é possível cobrar os direitos dos últimos 5 anos, contados da data em que a ação é proposta"
- **Status:** CONFIRMADO.
- **Fonte:** TST, Súmula 308, I.
  - Livro oficial de Súmulas do TST: https://www.tst.jus.br/documents/10157/63003/Livro-Internet.pdf
  - notícia oficial do TST: https://www.tst.jus.br/en/-/direito-garantido-prescricao-trabalhista
- **Texto da súmula:** "Respeitado o biênio subseqüente à cessação contratual, a prescrição da ação trabalhista concerne às pretensões imediatamente anteriores a cinco anos, contados da data do ajuizamento da reclamação e, não, às anteriores ao qüinqüênio da data da extinção do contrato."
- **Limite da verificação:** a busca de jurisprudência do TST só funciona com JavaScript e não abriu. Usei o livro em PDF e a notícia, que estão no site oficial e citam a súmula com o mesmo texto.

#### F1c – Citação "(Constituição Federal, art. 7º, XXIX, e CLT, art. 11)"
- **Status:** CONFIRMADO. Os dispositivos citados são os corretos e estão em vigor; o art. 11 tem a redação da Lei 13.467/2017. O texto está em F1a.

### F2 – "Demissão sem justa causa: o que devo receber?"

#### F2a – "saldo de salário, aviso prévio, férias vencidas e proporcionais com 1/3, 13º salário proporcional"
- **Status:** CONFIRMADO.
- **Fonte:**
  - CLT, arts. 146, 147 e 487 (https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm);
  - Constituição Federal, art. 7º, XVII e XXI;
  - Lei 12.506/2011, art. 1º (https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12506.htm);
  - Lei 4.090/1962, art. 3º (https://www.planalto.gov.br/ccivil_03/leis/l4090.htm).
- **Texto da lei:**
  - CLT, art. 147: "O empregado que for despedido sem justa causa [...] antes de completar 12 (doze) meses de serviço, terá direito à remuneração relativa ao período incompleto de férias [...]";
  - CF, art. 7º, XVII: "gozo de férias anuais remuneradas com, pelo menos, um terço a mais do que o salário normal";
  - Lei 12.506, art. 1º: "O aviso prévio [...] será concedido na proporção de 30 (trinta) dias aos empregados que contem até 1 (um) ano de serviço na mesma empresa. Parágrafo único. [...] serão acrescidos 3 (três) dias por ano de serviço [...] até o máximo de 60 (sessenta) dias, perfazendo um total de até 90 (noventa) dias.";
  - Lei 4.090, art. 3º: "Ocorrendo rescisão, sem justa causa, do contrato de trabalho, o empregado receberá a gratificação devida [...]".

#### F2b – "saque do FGTS com multa de 40%"
- **Status:** IMPRECISO.
- **Fonte:** Lei 8.036/1990, arts. 18, §1º; 20, I; 20-A, §2º, II; e 20-D, §7º (incluídos pela Lei 13.932/2019). https://www.planalto.gov.br/ccivil_03/leis/l8036consol.htm
- **Texto da lei:**
  - art. 18, §1º: "Na hipótese de despedida pelo empregador sem justa causa, depositará este, na conta vinculada do trabalhador no FGTS, importância igual a quarenta por cento do montante de todos os depósitos realizados [...]";
  - art. 20-A, §2º, II: "para a sistemática de saque-aniversário, as previstas no art. 20 desta Lei, à exceção das estabelecidas nos incisos I, I-A, II, IX e X do caput do referido artigo." O inciso I é justamente a "despedida sem justa causa";
  - art. 20-D, §7º: "Na hipótese de despedida sem justa causa, o trabalhador que optar pela sistemática saque-aniversário também fará jus à movimentação da multa rescisória de que tratam os §§ 1º e 2º do art. 18 desta Lei."
- **Problema:** a multa de 40% é sempre devida. Já o **saque do saldo** não é liberado para quem aderiu ao saque-aniversário. Nesse caso, a pessoa saca só a multa. Do jeito que está, o leitor pode criar uma expectativa errada sobre o dinheiro que vai receber.
- **Correção sugerida (linguagem simples):**
  > "[...] 13º salário proporcional e a multa de 40% sobre o FGTS. O saldo do FGTS também pode ser sacado, exceto por quem aderiu ao saque-aniversário: nesse caso, só a multa é liberada."

#### F2c – "Também devem ser entregues as guias do seguro-desemprego, se você cumprir os requisitos."
- **Status:** CONFIRMADO.
- **Fonte:** Lei 7.998/1990, art. 3º (https://www.planalto.gov.br/ccivil_03/leis/l7998.htm); CLT, art. 477, §10.
- **Texto da lei:**
  - Lei 7.998, art. 3º: "Terá direito à percepção do seguro-desemprego o trabalhador dispensado sem justa causa que comprove: [...]";
  - CLT, art. 477, §10: "A anotação da extinção do contrato na Carteira de Trabalho e Previdência Social é documento hábil para requerer o benefício do seguro-desemprego [...]".

#### F2d – "O pagamento deve ser feito em até 10 dias após o fim do contrato (CLT, art. 477, §6º)."
- **Status:** CONFIRMADO.
- **Fonte:** CLT, art. 477, §6º (redação da Lei 13.467/2017).
- **Texto da lei:** "A entrega ao empregado de documentos que comprovem a comunicação da extinção contratual aos órgãos competentes bem como o pagamento dos valores constantes do instrumento de rescisão ou recibo de quitação deverão ser efetuados até dez dias contados a partir do término do contrato."

### F3 – "Trabalhei sem carteira assinada. Tenho direitos?"

#### F3a – "Se você trabalhou de forma pessoal, frequente, recebendo ordens e salário, a lei considera que existe vínculo de emprego (CLT, arts. 2º e 3º)."
- **Status:** IMPRECISO.
- **Fonte:** CLT, arts. 2º e 3º (https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm); Lei Complementar 150/2015, art. 1º (https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp150.htm).
- **Texto da lei:**
  - CLT, art. 2º: "[...] admite, assalaria e dirige a prestação pessoal de serviço.";
  - CLT, art. 3º: "Considera-se empregado toda pessoa física que prestar serviços de natureza não eventual a empregador, sob a dependência deste e mediante salário.";
  - LC 150, art. 1º: "Ao empregado doméstico, assim considerado aquele que presta serviços de forma contínua, subordinada, onerosa e pessoal e de finalidade não lucrativa à pessoa ou à família, no âmbito residencial destas, **por mais de 2 (dois) dias por semana**, aplica-se o disposto nesta Lei."
- **Problema:** para empresas, "frequente" resume bem o "não eventual" da CLT. Para quem trabalha em **casa de família**, a regra é outra e está em lei própria: é preciso trabalhar mais de 2 dias por semana. Uma diarista que vai 1 ou 2 vezes por semana, toda semana, pode ler "frequente" e concluir, errado, que tem vínculo.
- **Correção sugerida (linguagem simples):**
  > "Pode ter. Se você trabalhou pessoalmente, com frequência, recebendo ordens e salário, a lei considera que existe vínculo de emprego (CLT, arts. 2º e 3º). No trabalho em casa de família, a lei exige que o serviço seja feito em mais de 2 dias por semana (Lei Complementar nº 150/2015, art. 1º). [...]"

#### F3b – "Reconhecido o vínculo, podem ser devidos a anotação na carteira, FGTS, férias, 13º e as contribuições ao INSS."
- **Status:** CONFIRMADO.
- **Fonte:** CLT, art. 29; Constituição Federal, art. 7º, III, VIII e XVII. Para os domésticos, o mesmo vale pelo art. 7º, §1º, da Constituição, renumerado pela EC 141/2026.
- **Texto da lei:**
  - CF, art. 7º, III: "fundo de garantia do tempo de serviço";
  - CF, art. 7º, VIII: "décimo terceiro salário com base na remuneração integral [...]";
  - CF, art. 7º, §1º, parte final: "[...] bem como a sua integração à previdência social." O texto usa "podem ser devidos", o que está correto.

### F4 – "O INSS negou meu benefício. O que posso fazer?"

#### F4a – "recurso administrativo em até 30 dias, contados da data em que tomou ciência da decisão (Decreto nº 3.048/1999, art. 305, §1º)"
- **Status:** CONFIRMADO.
- **Fonte:**
  - Decreto 3.048/1999, art. 305, §1º, II (redação do Decreto 10.410/2020): https://www.planalto.gov.br/ccivil_03/decreto/d3048.htm
  - gov.br, serviço "Apresentar Recurso Ordinário (Inicial)": https://www.gov.br/pt-br/servicos/apresentar-recurso-ordinario-inicial
- **Texto da norma:**
  - Decreto: "O prazo para interposição de contestações e recursos ou para oferecimento de contrarrazões será de trinta dias, contado: [...] II - no caso dos recursos, da ciência da decisão";
  - gov.br: "O prazo para apresentação do recurso é de 30 dias após tomar conhecimento do resultado com o qual você não concorda."

#### F4b – "O pedido é feito pelo Meu INSS ou pela central 135."
- **Status:** CONFIRMADO.
- **Fonte:** gov.br, mesmo serviço de F4a.
- **Texto da página:** "Entre no Meu INSS [...] Ligue 135, caso o sistema esteja indisponível." A página também cita atendimento presencial com agendamento pelo 135.
- **Observação:** pelo gov.br, o canal principal é o Meu INSS, e o 135 é a alternativa. O texto do site está correto.

#### F4c – "Em muitos casos, também é possível entrar com ação na Justiça."
- **Status:** CONFIRMADO.
- **Fonte:** Constituição Federal, art. 5º, XXXV.
- **Texto da lei:** "a lei não excluirá da apreciação do Poder Judiciário lesão ou ameaça a direito".
- **Limite da verificação:** tentei abrir no portal do STF a página do Tema 350 (RE 631.240), que trata da exigência de pedido prévio ao INSS, mas o portal recusou o acesso automático (HTTP 400). O texto do site fala em "muitos casos" e diz que "o caminho adequado depende", então não promete que a ação será sempre possível.

### F5 – "Quem tem direito ao BPC/LOAS?"

#### F5a – "benefício assistencial de um salário mínimo por mês. Pode receber a pessoa idosa, a partir de 65 anos, ou a pessoa com deficiência, desde que a família tenha baixa renda (Lei nº 8.742/1993, art. 20)"
- **Status:** CONFIRMADO.
- **Fonte:** Lei 8.742/1993, art. 20, caput e §2º. https://www.planalto.gov.br/ccivil_03/leis/l8742.htm
- **Texto da lei:** "O benefício de prestação continuada é a garantia de um salário-mínimo mensal à pessoa com deficiência e ao idoso com 65 (sessenta e cinco) anos ou mais que comprovem não possuir meios de prover a própria manutenção nem de tê-la provida por sua família."

#### F5b – "Em regra, a renda por pessoa da família deve ser de até 1/4 do salário mínimo, mas outros elementos podem ser considerados."
- **Status:** CONFIRMADO.
- **Fonte:** Lei 8.742/1993, art. 20, §3º (redação da Lei 14.176/2021), §11 e §11-A.
- **Texto da lei:**
  - §3º: "[...] terão direito ao benefício [...] a pessoa com deficiência ou a pessoa idosa com renda familiar mensal per capita igual ou inferior a 1/4 (um quarto) do salário-mínimo.";
  - §11: "[...] poderão ser utilizados outros elementos probatórios da condição de miserabilidade do grupo familiar e da situação de vulnerabilidade, conforme regulamento.";
  - §11-A: "O regulamento [...] poderá ampliar o limite de renda mensal familiar per capita [...] para até 1/2 (meio) salário-mínimo [...]".

#### F5c – "Não exige contribuição ao INSS, mas exige inscrição atualizada no CadÚnico."
- **Status:** CONFIRMADO.
- **Fonte:**
  - Lei 8.742/1993, art. 20, §12 (incluído pela Lei 13.846/2019);
  - Decreto 6.214/2007, art. 12, caput e §2º (redação do Decreto 12.534/2025): https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/d6214.htm
  - gov.br: https://www.gov.br/pt-br/servicos/solicitar-beneficio-assistencial-a-pessoa-com-deficiencia
- **Texto da norma:**
  - Lei 8.742, §12: "São requisitos para a concessão, a manutenção e a revisão do benefício as inscrições no Cadastro de Pessoas Físicas (CPF) e no Cadastro Único [...]";
  - Decreto 6.214, art. 12, §2º: "O benefício será concedido ou mantido apenas quando o interessado estiver inscrito no CadÚnico e com as informações atualizadas há, no máximo, vinte e quatro meses [...]";
  - gov.br: "Para ter direito a esse benefício não é necessário ter contribuído para o INSS."
- **Melhoria opcional (não é erro):** o Decreto 6.214/2007, art. 12 (redação do Decreto 12.534/2025), também passou a exigir **registro biométrico**: "São requisitos para a concessão e a manutenção do benefício as inscrições no CPF e no Cadastro Único [...] e o registro biométrico, observadas as exceções previstas em ato do Poder Executivo federal." Veja também a Lei 8.742, art. 20, §12-B, incluído pela Lei 15.077/2024. A frase poderia virar: "exige inscrição atualizada no CadÚnico e cadastro de biometria (por exemplo, na CNH, no título de eleitor ou na nova carteira de identidade)".

#### F5d – "O BPC não paga 13º nem gera pensão por morte."
- **Status:** CONFIRMADO.
- **Fonte:** Decreto 6.214/2007, arts. 22 e 23; gov.br (link em F5c).
- **Texto da norma:**
  - art. 22: "O Benefício de Prestação Continuada não está sujeito a desconto de qualquer contribuição e não gera direito ao pagamento de abono anual.";
  - art. 23: "O Benefício de Prestação Continuada é intransferível, não gerando direito à pensão por morte aos herdeiros ou sucessores.";
  - gov.br: "não dá direito ao 13º salário e não deixa pensão por morte."

### F6 – "Que documentos devo separar para o atendimento?"
- **Trecho:** "INSS: extrato do CNIS e a carta de decisão do INSS (os dois ficam no Meu INSS)". Os demais documentos listados são orientação prática, sem afirmação legal.
- **Status:** CONFIRMADO.
- **Fonte:**
  - gov.br, "Emitir Extrato de Contribuição (CNIS)": https://www.gov.br/pt-br/servicos/emitir-extrato-de-contribuicao-cnis
  - gov.br, "Solicitar Cópia de Processo no INSS": https://www.gov.br/pt-br/servicos/solicitar-copia-de-processo-no-inss
  - gov.br, "Emitir Carta de Concessão de Benefício": https://www.gov.br/pt-br/servicos/emitir-carta-de-concessao-de-beneficio
- **Texto das páginas:**
  - CNIS: "Entre no Meu INSS [...]";
  - cópia de processo: "Entre no Meu INSS; Clique no botão 'Consultar Pedidos' e localize e clique no processo que você quer; Clique em 'Detalhar' e depois em 'Baixar Processo'."

## 6. Rodapé (aviso legal)

### R1 – "Código de Ética e Disciplina da OAB"
- **Onde:** rodapé.
- **Status:** CONFIRMADO. A norma existe e está publicada pela OAB como o código em vigor.
- **Fonte:** Resolução CFOAB nº 02/2015. https://www.oab.org.br/arquivos/resolucao-n-022015-ced-2030601765.pdf (o link está na página https://www.oab.org.br/leisnormas/legislacao/codigo-de-etica)
- **Texto da norma:** "RESOLUÇÃO N. 02/2015. Aprova o Código de Ética e Disciplina da Ordem dos Advogados do Brasil - OAB."

### R2 – "Provimento nº 205/2021 do Conselho Federal da OAB"
- **Onde:** rodapé.
- **Status:** CONFIRMADO. O número, o órgão e o assunto estão corretos. A página oficial não tem aviso de revogação.
- **Fonte:** https://www.oab.org.br/leisnormas/legislacao/provimentos/205-2021
- **Texto da norma:** "Provimento Nº 205/2021. Dispõe sobre a publicidade e a informação da advocacia. Data: 15 de julho de 2021." O art. 12 diz: "Fica revogado o Provimento n. 94, de 05 de setembro de 2000 [...]".

### R3 – "As informações deste site têm caráter exclusivamente informativo [...] Conteúdo elaborado em conformidade com o Código de Ética e Disciplina da OAB e o Provimento nº 205/2021"
- **Onde:** rodapé.
- **Status:** CONFIRMADO para os pontos conferidos.
- **Fonte:** Provimento 205/2021, arts. 3º e 6º; CED, arts. 39 e 44 (links em R1 e R2).
- **Texto da norma:**
  - Provimento 205, art. 3º: "A publicidade profissional deve ter caráter meramente informativo e primar pela discrição e sobriedade [...] sendo vedadas [...] I - referência, direta ou indireta, a valores de honorários [...]; III - anúncio de especialidades para as quais não possua título certificado [...]; IV - utilização de orações ou expressões persuasivas, de autoengrandecimento ou de comparação";
  - Provimento 205, art. 6º: "Fica vedada, na publicidade ativa, [...] a menção à promessa de resultados ou a utilização de casos concretos para oferta de atuação profissional."
- **O que conferi:**
  - o site não promete resultado;
  - não usa "especialista";
  - não cita valores nem gratuidade;
  - não cita casos concretos;
  - traz nome e OAB (CED, art. 44);
  - diz que tem caráter informativo;
  - os contatos (WhatsApp, e-mail, Instagram) podem aparecer, porque o art. 4º, §3º, do Provimento os equipara ao e-mail.
- **Ponto de atenção (risco baixo, decisão do Maestro):** os valores "Seriedade, ética e transparência" e o título "Defesa dos seus direitos com compromisso" são sóbrios. Mesmo assim, ficam perto do limite do art. 3º, IV ("autoengrandecimento"). Não considero infração. Veja também a questão do nome em S1.

---

## Fontes consultadas (todas em 02/12/2026)

**Planalto (texto compilado):**
- Constituição Federal (inclui a EC 141/2026);
- EC 103/2019;
- EC 141/2026;
- CLT;
- Lei 13.467/2017;
- Lei 8.213/1991;
- Decreto 3.048/1999;
- Lei 8.742/1993;
- Decreto 6.214/2007;
- Lei 8.036/1990;
- Lei 4.090/1962;
- Lei 12.506/2011;
- Lei 7.998/1990;
- LC 150/2015;
- Código Civil;
- CDC;
- Lei 8.245/1991;
- CPC;
- Lei 8.906/1994.

**gov.br:**
- Apresentar Recurso Ordinário (Inicial);
- Emitir Extrato de Contribuição (CNIS);
- Solicitar Cópia de Processo no INSS;
- Emitir Carta de Concessão;
- Solicitar Benefício Assistencial à Pessoa com Deficiência.

**OAB:**
- Resolução 02/2015 (CED);
- Provimento 205/2021.

**TST:**
- Livro de Súmulas e OJs (PDF oficial);
- notícia "Direito garantido: prescrição trabalhista".

**Não foi possível abrir:**
- CNA/CNSA da OAB (HTTP 405);
- página do Tema 350 no portal do STF (HTTP 400);
- busca de jurisprudência do TST (só funciona com JavaScript).

## Atualização em 02/12/2026 (Maestro)
- **OAB/PB 34.764:** o usuário conferiu à mão no CNA (cna.oab.org.br), e o número está correto. Passa a CONFIRMADO.
- **Nome do escritório:** o Rhayron atua como advogado autônomo, sem sociedade individual registrada. O nome "Rhayron Klaiver Advocacia" fica como está.
- **F1a, F2b, F3a e F5c:** textos corrigidos pela Pena e publicados no site oficial nesta data.
