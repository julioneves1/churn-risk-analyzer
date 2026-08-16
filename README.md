# Analisador de Risco de Churn 📊

Programa em Python que lê uma base de clientes (CSV) e calcula automaticamente o **risco de churn** de cada um, aplicando sinais usados na prática de Customer Success: dias sem login, chamados abertos, NPS e tempo de casa.

## 💡 Por que esse projeto

Depois de mais de 10 anos atuando em Customer Success e Customer Experience — gerenciando contas B2B enterprise como a Shell — passei a estudar Análise e Desenvolvimento de Sistemas. Esse projeto nasceu como uma forma de aplicar, em código, a mesma lógica que eu usava manualmente (às vezes em planilhas, às vezes só na experiência) para identificar clientes em risco antes que cancelassem o contrato.

A ideia é simples: transformar um processo que fazia "no olho" em uma regra de negócio explícita e automatizada.

## ⚙️ Como funciona

1. O programa lê `clientes.csv`, onde cada linha representa um cliente.
2. Cada linha é transformada em um objeto `Cliente` (Programação Orientada a Objetos).
3. Cada `Cliente` calcula seu próprio score de risco, atribuindo pontos com base em 4 sinais:

| Sinal | Condição | Pontos |
|---|---|---|
| Dias sem login | > 30 dias | +2 |
| | 15–30 dias | +1 |
| Chamados abertos | ≥ 3 chamados | +2 |
| | 1–2 chamados | +1 |
| NPS | ≤ 7 (detrator) | +2 |
| | = 8 (neutro) | +1 |
| Meses como cliente | < 3 meses | +1 |

4. O score final é convertido em um nível de risco:
   - **0–1** → Baixo
   - **2–3** → Médio
   - **4+** → Alto
5. O programa imprime um relatório com o nível de risco de cada cliente.

## 📁 Estrutura do projeto

```
churn-risk-analyzer/
├── analisador.py     # código principal (classe Cliente + lógica de risco)
├── clientes.csv       # base de dados de clientes (exemplo/fictícia)
└── README.md
```

## ▶️ Como rodar

```bash
python analisador.py
```

Saída esperada (exemplo):

```
Analisador de Risco de Churn
-----------------------------
Ana Souza - Risco: Baixo (score: 1)
Carlos Lima - Risco: Alto (score: 6)
Marcos Cardoso - Risco: Alto (score: 4)
...
```

## 🧠 Conceitos de Python aplicados

- Leitura de arquivos (`with open(...) as`) e `encoding="utf-8"`
- Leitura de CSV com `csv.DictReader`
- Programação Orientada a Objetos: classe, `__init__`, `self`, atributos, métodos
- Desempacotamento de dicionário (`Cliente(**linha)`)
- Estruturas condicionais (`if` / `elif` / `else`)
- Listas e o padrão `for ... in ...`
- Retorno múltiplo de função (tuplas) e f-strings

## 🚀 Próximos passos

- [ ] Ordenar o relatório por nível de risco (Alto primeiro)
- [ ] Exportar o relatório para um novo arquivo CSV
- [ ] Testes automatizados
- [ ] Interface de linha de comando (CLI) com argumentos (ex.: filtrar por nível de risco)

## 🙋 Sobre

Projeto de estudo desenvolvido durante minha transição de carreira de Customer Success para Tecnologia, como parte da graduação em Análise e Desenvolvimento de Sistemas.
