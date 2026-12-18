# ARA 2090 · Caderno de Pet Robô

[English](README.md) · **Português** · [Español](README.es.md)

![Demonstração da base do pet robô ARA 2090](assets/demo.gif)

<img src="assets/logo.svg" alt="Logo ARA 2090" width="96" align="left">

**Uma base de recarga para pets robôs na terapia e em casa — registre
sessões, mudança de calma, custo de cuidado e os limites que mantêm o
contato real de verdade.**

O ARA 2090 é um caderno para pets robôs (foca, gato, cachorro, pássaro,
dinossauro) em terapia, casa, escola e ambientes de cuidado. Para cada
registro você anota sessões por semana, minutos por sessão, engajamento,
estresse antes/depois, minutos de manutenção, custo mensal, contato real
com animal/pessoas mantido, contexto de alergia, se o pet é acreditado
vivo e se grava dados. Retorna nota de benefício, custo de cuidado, risco
de limites, nota de adequação, veredito (manter / ajustar /
reconsiderar), alertas e notas. Tudo roda na sua máquina: sem conta, sem
telemetria, sem rede externa, zero dependências (só biblioteca padrão do
Python 3).

<br clear="left">

![Página da base do pet robô com registros do caderno](assets/print.png)

## O que faz

- **Nota de benefício (0–100)** — engajamento (50 pts), ganho de calma do
  estresse antes/depois (30) e sessões regulares até 7/semana (20);
  aumento de estresse subtrai até 20.
- **Custo de cuidado (0–100)** — manutenção até 180 min/semana (40),
  custo até 300/mês (35) e tempo de sessão até 600 min/semana (25).
- **Risco de limites (0–100)** — contato real escasso abaixo de 3 h/semana
  (30), acreditado vivo (25), grava dados (25) e sem ganho de calma (20).
- **Alertas e notas** — sem ganho de calma, substituindo contato real,
  acreditado vivo, grava dados, manutenção alta, custo alto; mais notas
  positivas como amigo de alérgicos, ganho forte de calma e supervisionado
  em terapia.
- **Página trilíngue da base** — interface completa em inglês (padrão),
  português e espanhol, com seletor EN/PT/ES visível e preferência salva
  em `localStorage`. Arco de recarga ciano, pet dormindo e barras de
  bateria; clique num registro para ver barras, alertas e notas.

## Demo (dados fictícios, 2026-12-18)

```text
$ ./bin/ara2090 demo
ARA 2090 — Robot Pet Notebook (demo, 2026-12-18)
- P2 Allergy-Safe Cat at Home     suitability  73.3 keep        benefit 61.0 burden 21.0 limit-risk 0.0 calm +2.0
- P1 Harbor Seal at the Clinic    suitability  69.7 adjust      benefit 57.6 burden 27.8 limit-risk 0.0 calm +3.0
- P5 Always-Recording Bird        suitability  30.1 reconsider  benefit 46.0 burden 88.7 limit-risk 90.0 calm -1.0
6 entries · mean suitability 59.6 · mean calm gain +1.5 · 1240 min/week · cost 720/month · best: Allergy-Safe Cat at Home
```

![Gráfico de adequação versus custo de cuidado](assets/grafico.svg)

## Como rodar

Requer Python 3.10+. Sem instalação.

```sh
./bin/ara2090 demo                        # demo offline
./bin/ara2090 demo --json                 # demo em JSON
./bin/ara2090 demo --lang pt              # título da demo em português
./bin/ara2090 notebook exemplo/pets.json  # seus registros
./bin/ara2090 grafico assets/grafico.svg  # regenerar o gráfico
./bin/ara2090 serve                       # http://127.0.0.1:20900/
./bin/ara2090 --version
make check                                # testes + diff do gráfico + demo + exemplo
```

O JSON de entrada é uma lista de registros ou `{"entries":[...]}`; veja
`exemplo/pets.json` para campos e faixas exatos.

## API (só local, 127.0.0.1:20900)

- `GET /api/health` → `{"ok":true,"agente":"ara2090","porta":20900}`
- `GET /api/demo` → o caderno da demo em JSON
- `POST /api/notebook` com `{"entries":[...]}` → análise completa em JSON

## Testes

```sh
python3 -m unittest discover -s tests -v
```

Os testes de i18n verificam que os dicionários EN/PT/ES têm exatamente as
mesmas chaves, que o HTML servido embute os três com seletor, inglês
padrão e preferência em `localStorage`, e que os três READMEs existem e
se linkam.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:20900`,
sem CDN, sem telemetria e sem chamada de rede externa; os dados do seu
caderno nunca saem da máquina. Se um pet robô grava dados, esse
comportamento é do pet para auditar — este caderno só sinaliza o que
você declarou.

## Limites honestos

É um caderno sobre números que você registra. Não observa nada por si e
**não** faz alegação terapêutica: não substitui cuidado profissional, um
animal de verdade, companhia humana nem as orientações de segurança do
fabricante. Calma e engajamento são observações subjetivas, e uma boa
nota de adequação não é evidência de que um pet robô funciona para uma
pessoa — isso exige avaliação adequada com a equipe de cuidado.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
