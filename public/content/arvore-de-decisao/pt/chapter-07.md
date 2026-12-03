# Estudo de Caso Completo

Neste capítulo, vamos organizar um fluxo de trabalho mais próximo do que acontece em um projeto real. O problema escolhido será previsão de churn, isto é, estimar se um cliente tende a cancelar um serviço.

O foco aqui não é apenas treinar um modelo, mas estruturar o pensamento:

- compreender o problema de negócio;
- gerar ou organizar os dados;
- separar treino e teste;
- ajustar uma árvore interpretável;
- avaliar o resultado;
- extrair insight acionável.

## 7.1 Contexto do problema

Em churn, geralmente queremos identificar clientes com maior risco de cancelamento para agir antes da perda acontecer. Uma árvore de decisão é particularmente útil nesse contexto porque transforma o problema em regras compreensíveis para equipes de negócio.

## 7.2 Passo 1: gerando uma base sintética plausível

``` python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report

np.random.seed(42)
n = 1000

df = pd.DataFrame({
    "idade": np.random.randint(18, 70, n),
    "tempo_cliente": np.random.randint(1, 120, n),
    "gasto_mensal": np.random.normal(120, 40, n).clip(20, 400),
    "suporte_chamados": np.random.poisson(2, n),
    "atrasos_pagamento": np.random.poisson(1, n),
    "usa_app": np.random.binomial(1, 0.7, n),
})

logit = (
    -2.2
    + 0.012 * df["idade"]
    - 0.022 * df["tempo_cliente"]
    + 0.010 * df["gasto_mensal"]
    + 0.35 * df["suporte_chamados"]
    + 0.45 * df["atrasos_pagamento"]
    - 0.60 * df["usa_app"]
)

prob = 1 / (1 + np.exp(-logit))
df["churn"] = (np.random.rand(n) < prob).astype(int)

print(df.head())
print(df["churn"].mean())
```

## 7.3 Passo 2: separando atributos e alvo

``` python
X = df.drop(columns=["churn"])
y = df["churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print(X_train.shape, X_test.shape)
```

## 7.4 Passo 3: treinando uma árvore interpretável

``` python
clf = DecisionTreeClassifier(
    max_depth=5,
    min_samples_leaf=15,
    random_state=42
)
clf.fit(X_train, y_train)

pred = clf.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))
print("F1:", f1_score(y_test, pred))
print(classification_report(y_test, pred))
```

Esses hiperparâmetros foram escolhidos para equilibrar clareza e desempenho. Em problemas de negócio, uma árvore um pouco mais compacta pode ser mais útil do que uma estrutura enorme com pequenas vantagens marginais.

## 7.5 Passo 4: lendo a importância das variáveis

``` python
importances = pd.Series(clf.feature_importances_, index=X.columns)
print(importances.sort_values(ascending=False))
```

### 7.5.1 Interpretação

Se `suporte_chamados` e `atrasos_pagamento` aparecem no topo, isso sugere que experiência ruim e atrito operacional estão associados ao cancelamento. Se `tempo_cliente` tiver importância alta, o modelo pode estar distinguindo clientes ainda pouco fidelizados.

## 7.6 Passo 5: visualizando a árvore

``` python
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

plt.figure(figsize=(18, 10))
plot_tree(
    clf,
    feature_names=X.columns,
    class_names=["permanece", "churn"],
    filled=True,
    rounded=True,
    fontsize=9
)
plt.show()
```

![Saída gráfica do exemplo](assets/arvore-de-decisao/_freeze/section/07-estudo-caso/figure-html/cell-6-output-1.png)

***Figura 7.1.** Saída gráfica do exemplo*

Ao olhar a árvore, tente responder:

- qual variável foi para a raiz?
- quais pontos de corte apareceram?
- existem folhas muito pequenas?
- as regras parecem coerentes com o domínio?

## 7.7 Passo 6: extraindo regras textuais

``` python
from sklearn.tree import export_text

print(export_text(clf, feature_names=list(X.columns)))
```

Esse formato ajuda a comunicar o resultado para pessoas não técnicas.

## 7.8 Passo 7: comparando com uma árvore mais profunda

``` python
complex_clf = DecisionTreeClassifier(random_state=42)
complex_clf.fit(X_train, y_train)

pred_complex = complex_clf.predict(X_test)
print("Accuracy árvore livre:", accuracy_score(y_test, pred_complex))
print("F1 árvore livre:", f1_score(y_test, pred_complex))
print("Depth árvore livre:", complex_clf.get_depth())
print("Folhas árvore livre:", complex_clf.get_n_leaves())
```

A comparação evidencia um ponto importante do livro inteiro: nem sempre a árvore mais complexa é a mais interessante.

## 7.9 Passo 8: validação de negócio

Em projetos reais, score não basta. É preciso verificar se as regras são acionáveis.

Exemplos de perguntas úteis:

- clientes com muitos chamados estão recebendo suporte insuficiente?
- atrasos em pagamento refletem dificuldade financeira ou falha operacional?
- usuários que não usam o app estão menos engajados com o serviço?
- clientes novos precisam de onboarding melhor?

## 7.10 Passo 9: possíveis ações práticas

Se a árvore identificar grupos de alto risco, algumas ações podem ser desenhadas:

- campanha de retenção para clientes com alto gasto e muitos chamados;
- oferta de suporte proativo para clientes novos;
- automação de cobrança e regularização para perfis com atrasos;
- incentivo ao uso do aplicativo para aumentar engajamento.

## 7.11 Passo 10: próximos refinamentos

Em um projeto real, poderíamos ainda:

- usar validação cruzada para ajustar hiperparâmetros;
- avaliar desbalanceamento de classes;
- testar poda com `ccp_alpha`;
- comparar com Random Forest e Gradient Boosting;
- calibrar probabilidades, se necessário.

> **Resumo**
>
> - Um estudo de caso mostra a árvore como ferramenta de previsão e de descoberta de regras.
> - A interpretabilidade ajuda a ligar score a ação de negócio.
> - Comparar uma árvore compacta com uma árvore livre é uma forma concreta de estudar complexidade.
> - O valor prático da árvore aumenta quando as regras se tornam acionáveis.
>
> Este estudo de caso mostrou que uma árvore de decisão pode servir ao mesmo tempo como modelo preditivo e ferramenta de descoberta de regras. Em contextos empresariais, essa combinação é poderosa porque permite transformar previsões em ações concretas. No último capítulo, vamos consolidar o aprendizado com exercícios práticos.

> **Erros comuns**
>
> - focar apenas em score e ignorar a utilidade operacional das regras;
> - interpretar importância de atributo sem contexto de negócio;
> - construir uma árvore excessivamente detalhada para um público não técnico;
> - deixar de validar se a regra faz sentido fora da amostra sintética.

> **Perguntas de revisão**
>
> 1.  Por que churn é um problema interessante para árvores de decisão?
> 2.  O que uma variável importante sugere, e o que ela não prova?
> 3.  Por que uma árvore mais simples pode ser mais útil para negócio?
> 4.  Que tipo de ação prática pode surgir da leitura das regras?
