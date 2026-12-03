# Fundamentos de Logaritmos e Exponenciais

## 4.1 Contexto Histórico

Com o desenvolvimento da astronomia e da navegação no fim do século XVI, a matemática dos cálculos aritméticos utilizados se tornou mais longa e laboriosa. Então, achar um método que permitisse efetuar com rapidez multiplicações, divisões, potenciações e extrações de raízes era na época um problema fundamental.

A invenção dos logaritmos veio a ter um tremendo impacto sobre a estrutura da matemática nos cálculos aritméticos. Diversos matemáticos contribuíram para o desenvolvimento dos logaritmos que conhecemos hoje, mas o escocês John Napier (1550–1617) foi de fato o primeiro a publicar uma obra em 1614 sobre logaritmo, sendo que ideias muito semelhantes foram desenvolvidas independentemente pelo suíço Jost Bürgi (1552–1632), mais ou menos ao mesmo tempo. Porém, Bürgi só publicou seus resultados em 1620.

## 4.2 Logaritmos

**Definição 4.1**. Para todo número real positivo $a\neq1$, uma função real $\log_a:\mathbb{R}^+\to\mathbb{R}$, cujo domínio é o conjunto $\mathbb{R}^+$ dos números reais positivos, chama-se uma *função logarítmica de base $a$* ou um *sistema de logaritmos* quando tem as seguintes propriedades:

1.  Se $a>1$, $\log_a$ é uma função crescente, isto é, $x<y\Rightarrow\log_a x<\log_a y$;

2.  $\log_a(xy)=\log_a x+\log_a y$ para quaisquer $x,y\in\mathbb{R}^+$.

Para todo $x\in\mathbb{R}^+$, o número $\log_a x$ chama-se o *logaritmo* de $x$.

A lista de propriedades das funções logarítmicas que seguem abaixo são consequências de A e B acima enunciadas.

**Propriedade 4.1**. *Uma função logarítmica $\log_a:\mathbb{R}^+\to\mathbb{R}$ é sempre injetiva, isto é, números diferentes têm logaritmos diferentes.*

*Proof.* Com efeito, se $x,y\in\mathbb{R}^+$ são diferentes, então ou $x<y$ ou $y<x$. No primeiro caso, resulta da propriedade A que $\log_a x<\log_a y$. No segundo caso tem-se $\log_a y<\log_a x$. Em qualquer hipótese, de $x\neq y$ conclui-se que $\log_a x\neq\log_a y$. ◻

**Propriedade 4.2**. *$\log_a1=0$.*

*Proof.* Com efeito, pela propriedade B temos $\log_a1=\log_a(1\cdot1)=\log_a1+\log_a1$, logo $\log_a1=0$. ◻

**Propriedade 4.3**. *Uma função logarítmica não está definida para $x=0$.*

*Proof.* Com efeito, se existisse $\log_a0$, para $x\neq0$, teríamos $\log_a0=\log_a(x\cdot0)=\log_ax+\log_a0$, então $\log_ax=0$. Assim a função seria identicamente nula, o que contraria a propriedade A. ◻

**Propriedade 4.4**. *Os números maiores do que $1$ têm logaritmos positivos e os números positivos menores do que $1$ têm logaritmos negativos.*

*Proof.* Com efeito, sendo $a>1$, temos $\log_a$ crescente, de $0<x<1<y$ resulta $\log_ax<\log_a1<\log_ay$, isto é, $\log_ax<0<\log_ay$. ◻

**Propriedade 4.5**. *Para todo $x>0$, tem-se $\log_a\!\left(\dfrac1x\right)=-\log_ax$.*

*Proof.* Com efeito, de $x\cdot\dfrac1x=1$ resulta que $\log_ax+\log_a\!\left(\dfrac1x\right)=\log_a1=0$, donde $\log_a\!\left(\dfrac1x\right)=-\log_ax$. ◻

**Propriedade 4.6**. *Para quaisquer $x,y\in\mathbb{R}^+$, vale
$$
\log_a\!\left(\frac xy\right)=\log_ax-\log_ay.
$$
*

*Proof.* Com efeito, $\log_a\!\left(\dfrac xy\right)=\log_a\!\left(x\cdot\dfrac1y\right)=\log_ax-\log_ay$. ◻

**Propriedade 4.7**. *Para todo $x\in\mathbb{R}^+$ e todo número racional $r=\dfrac pq$ tem-se $\log_ax^r=r\log_ax$.*

*Proof.* Em primeiro lugar, observa-se que $\log_a(xy)=\log_ax+\log_ay$ se estende para o produto de um número qualquer de fatores. Por exemplo,
$$
\log_a(xyz)=\log_a((xy)z)=\log_a(xy)+\log_az=\log_ax+\log_ay+\log_az.
$$
E assim por diante:
$$
\log_a(x_1x_2x_3\cdots x_n)=\log_ax_1+\log_ax_2+\log_ax_3+\cdots+\log_ax_n.
$$
Em particular, se $n\in\mathbb{N}$ então
$$
\log_a(x^n)=\log_a(x\cdot x\cdots x)=\log_ax+\log_ax+\cdots+\log_ax=n\log_ax.
$$
Portanto, vale quando $r=n$ é um natural. Para todo número $x\in\mathbb{R}^+$, tem-se que $x^0=1$, logo $\log_a(x^0)=\log_a1=0=0\cdot\log_ax$, isto é, vale também quando $r=0$.

Consideremos agora o caso em que $r=-n$, $n\in\mathbb{N}$, isto é, onde $r$ é um inteiro negativo. Então, para todo $x>0$ temos $x^n\cdot x^{-n}=1$. Logo
$$
\log_a(x^n)+\log_a(x^{-n})=\log_a1=0,
$$
e daí
$$
\log_a(x^{-n})=-\log_a(x^n)=-n\log_ax.
$$
Finalmente, o caso geral, em que $r=\dfrac pq$, onde $p\in\mathbb{Z}$ e $q\in\mathbb{N}$. Para todo $x\in\mathbb{R}^+$ temos $(x^r)^q=(x^{p/q})^q=x^p$. Logo
$$
q\cdot\log_a(x^r)=\log_a[(x^r)^q]=\log_a(x^p)=p\cdot\log_ax,
$$
em virtude do que já foi provado. Da igualdade $q\cdot\log_a(x^r)=p\cdot\log_ax$ resulta que $\log_a(x^r)=\left(\dfrac pq\right)\cdot\log_ax$, ou seja, que $\log_a(x^r)=r\cdot\log_ax$. ◻

**Propriedade 4.8**. *Uma função logarítmica $\log:\mathbb{R}^+\to\mathbb{R}$ é ilimitada superior e inferiormente.*

*Proof.* Primeiro iremos provar que ela é ilimitada superiormente. Seja $a>1$. Suponhamos que nos seja dado um número real $\alpha$ e que sejamos desafiados a achar um número $x\in\mathbb{R}^+$ tal que $\log_ax>\alpha$. Procederemos da seguinte maneira: tomamos um número natural $n$ tão grande que $n>\dfrac{\alpha}{\log2}$. Como $\log2$ é positivo (Propriedade [4](#4-2-logaritmos)), temos $n\cdot\log_a2>\alpha$. Usando a Propriedade [4](#4-2-logaritmos), vemos que $n\cdot\log2=\log_a(2^n)$. Portanto, $\log_a(2^n)>\alpha$. Agora é só escolher $x=2^n$. Temos $\log_ax>\alpha$. Isto mostra que $\log$ é ilimitada superiormente.

Para provar que $\log$ também é ilimitada inferiormente, basta lembrar que $\log_a\dfrac1x=-\log_ax$. Dado qualquer número real $\alpha$, como vimos acima, podemos achar $x\in\mathbb{R}^+$ tal que $\log x>-\alpha$. Então, pondo $y=\dfrac1x$, teremos $\log_ay=-\log_ax<\alpha$. ◻

**Teorema 4.1**. *Dadas as funções logarítmicas $L,M:\mathbb{R}^+\to\mathbb{R}$, existe uma constante $c>0$ tal que $M(x)=c\cdot L(x)$ para todo $x>0$.*

*Proof.* Suponhamos inicialmente que exista um número $a>1$ tal que $L(a)=M(a)$. Mostraremos, neste caso, que $L(x)=M(x)$ para todo $x>0$. Sendo $L(a)=M(a)$ concluímos que $L(a^r)=M(a^r)$ para todo $r$ racional, pois $L(a^r)=r\cdot L(a)=r\cdot M(a)=M(a^r)$. Suponhamos, por absurdo, que existisse algum $b>0$ tal que $L(b)\neq M(b)$. Sem perda de generalidade, consideramos $L(b)<M(b)$. Escolhamos um número $n$ suficientemente grande tal que
$$
n\cdot[M(b)-L(b)]>L(a).
$$
Então
$$
M(b)-L(b)>\frac{L(a)}{n}=L\!\left(a^{1/n}\right).
$$
Por simplicidade, escrevamos $c=L\!\left(a^{1/n}\right)$. Os números $c,2c,3c,\dots$ dividem a reta real em intervalos justapostos, de comprimento $c$. Como $c<M(b)-L(b)$, pelo menos um desses números, digamos $m\cdot c$, pertence ao interior do intervalo $(L(b),M(b))$, ou seja, $L(b)<m\cdot c<M(b)$. Daí tem-se que
$$
m\cdot c=m\cdot L\!\left(a^{1/n}\right)=L\!\left(a^{m/n}\right)=M\!\left(a^{m/n}\right).
$$
Então
$$
L(b)<L\!\left(a^{m/n}\right)=M\!\left(a^{m/n}\right)<M(b).
$$
Como $L(x)$ é crescente, segue da primeira desigualdade $b<a^{m/n}$. Por outro lado, como $M$ também é crescente, a segunda desigualdade implica $a^{m/n}<b$. Esta contradição mostra que $b$ não existe: devemos ter $M(x)=L(x)$ para todo $x>0$.

O caso geral reduz-se ao caso particular acima. Dadas $L$ e $M$, funções logarítmicas arbitrárias, consideremos os números $L(x_0)>0$ e $M(x_0)>0$ para algum $x_0>1$. Seja $c=\dfrac{M(x_0)}{L(x_0)}>0$. Consideremos a função logarítmica $N:\mathbb{R}^+\to\mathbb{R}$, definida por $N(x)=c\cdot L(x)$. Como $N(x_0)=c\cdot L(x_0)=\dfrac{M(x_0)}{L(x_0)}\cdot L(x_0)=M(x_0)$, segue-se do que se provou acima que $N(x)=M(x)$ para todo $x>0$, ou seja, que $M(x)=c\cdot L(x)$ para todo $x>0$, como queríamos demonstrar. ◻

**Teorema 4.2**. *Toda função logarítmica é sobrejetiva, isto é, dado qualquer número real $c$, existe sempre um (único) número real positivo $x$ tal que $L(x)=c$.*

Para verificar a validade do teorema acima, faremos uso do seguinte lema.

**Lema 4.1**. *Seja $L:\mathbb{R}^+\to\mathbb{R}$ uma função logarítmica. Dados arbitrariamente dois números reais $u<v$, existe $x>0$ tal que $u<L(x)<v$.*

*Proof.* Fixemos um número natural $n$ maior do que $\dfrac{L(2)}{v-u}$. Logo, é válido
$$
n>\frac{L(2)}{v-u}\ \Rightarrow\ \frac{L(2)}{n}<v-u.
$$
Considerando $c=\dfrac{L(2)}{n}$, temos que os múltiplos inteiros
$$
m\cdot c=m\cdot\frac{L(2)}{n}=L\!\left(2^{m/n}\right),\quad m\in\mathbb{Z},
$$
decompõem a reta real $(\mathbb{R}^+)$ em intervalos justapostos, cujo comprimento $c=\dfrac{L(2)}{n}$ é menor do que o comprimento $v-u$ do intervalo $I=(u,v)$. Portanto, pelo menos um desses múltiplos $m\cdot c=L\!\left(2^{m/n}\right)$ cai no interior do intervalo $I=(u,v)$. Denotando $x=2^{m/n}$, temos $u<L(x)<v$. ◻

Antes de demonstrar o Teorema, lembremos que todo número real $\alpha$ admite representação decimal
$$
\alpha=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n\ldots=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2}+\cdots+\frac{\alpha_n}{10^n}+\cdots,
$$
onde a parte inteira $\alpha_0$ é um número inteiro qualquer e os algarismos decimais $\alpha_n$, $n\ge1$, podem assumir os valores $0,1,\dots,9$. Para todo $n\ge0$, escrevemos
$$
\bar\alpha_n=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2}+\cdots+\frac{\alpha_n}{10^n}.
$$
Tem-se $\bar\alpha_n\le\alpha$ e $\alpha-\bar\alpha_n<\dfrac1{10^n}$ para todo $n\ge0$.

Se um número real $x$ é menor do que $\alpha$, então deve existir um $n\ge0$ tal que $x<\bar\alpha_n$. Com efeito, $x<\alpha$ significa que $\alpha-x$ é número real positivo. Tomemos $n$ tão grande que $\dfrac1{10^n}<\alpha-x$. Então
$$
\alpha-\bar\alpha_n<\frac1{10^n}<\alpha-x,
$$
logo $\alpha-\bar\alpha_n<\alpha-x$. Daí resulta $x<\bar\alpha_n$.

*Demonstração do Teorema [4](#4-2-logaritmos).* Dado arbitrariamente um número real $b$, devemos obter um número real positivo $\alpha$ tal que $L(\alpha)=b$. Vamos obter $\alpha$ determinando cada um dos seus algarismos que compõem a sua representação decimal. Para determinar a parte inteira $\alpha_0$, lembramos que $L$ é uma função crescente ilimitada, logo devem existir inteiros $k$ tais que $L(k)>b$. Seja $\alpha_0+1$ o menor inteiro tal que $L(\alpha_0+1)>b$. Então temos $L(\alpha_0)\le b<L(\alpha_0+1)$.

Em seguida, consideremos os números
$$
\alpha_0,\ \alpha_0+\frac1{10},\ \alpha_0+\frac2{10},\ \dots,\ \alpha_0+\frac9{10},\ \alpha_0+1.
$$
Como $L(\alpha_0)\le b<L(\alpha_0+1)$ devem existir dois elementos consecutivos $\bar\alpha_1$ e $\bar\alpha_1+\frac1{10}$ nessa sequência tais que $L(\bar\alpha_1)\le b<L\!\left(\bar\alpha_1+\frac1{10}\right)$, isto é, deve existir $\alpha_1$ inteiro, $0\le\alpha_1\le9$, tal que, pondo
$$
\bar\alpha_1=\alpha_0+\frac{\alpha_1}{10},
$$
tem-se $L(\bar\alpha_1)\le b<L\!\left(\bar\alpha_1+\frac1{10}\right)$.

Analogamente, considere os números
$$
\bar\alpha_1,\ \bar\alpha_1+\frac1{10^2},\ \bar\alpha_1+\frac2{10^2},\ \dots,\ \bar\alpha_1+\frac9{10^2},\ \bar\alpha_1+\frac1{10},
$$
vemos que existe $\alpha_2$, $0\le\alpha_2\le9$, tal que, pondo
$$
\bar\alpha_2=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2},
$$
tem-se $L(\bar\alpha_2)\le b<L\!\left(\bar\alpha_2+\frac1{10^2}\right)$.

Prosseguindo analogamente, encontramos a representação decimal de um número real
$$
\alpha=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n\ldots=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2}+\cdots+\frac{\alpha_n}{10^n}+\cdots
$$
tal que, pondo $\bar\alpha_n=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n$, tem-se
$$
L(\bar\alpha_n)\le b<L\!\left(\bar\alpha_n+\frac1{10^n}\right)
$$
para todo $n\ge0$.

Afirmamos que $L(\alpha)=b$. De fato, se fosse $L(\alpha)<b$, usaríamos o Lema [4](#4-2-logaritmos) para obter $x>0$ tal que $L(\alpha)<L(x)<b$. Como $L$ é crescente, isto implicaria $\alpha<x$. Então, tomando $n$ tão grande que $x-\alpha>\dfrac1{10^n}$ teríamos $\alpha+\dfrac1{10^n}<x$, logo
$$
\bar\alpha_n+\frac1{10^n}\le\alpha+\frac1{10^n}<x.
$$
Como $L$ é crescente, de $x>\bar\alpha_n+\dfrac1{10^n}$ resultaria
$$
L(x)>L\!\left(\bar\alpha_n+\frac1{10^n}\right)>b,
$$
um absurdo, pois o número $x$ foi obtido de modo que $L(x)<b$.

Analogamente, não se pode ter $L(\alpha)>b$. Com efeito, usando novamente o Lema, obteríamos $x>0$ tal que $b<L(x)<L(\alpha)$. Como $L$ é crescente, de $L(x)<L(\alpha)$ concluiríamos que $x<\alpha$. Isto implicaria, entretanto, que $x<\bar\alpha_n$ para algum $n$. Então $L(x)<L(\bar\alpha_n)\le b$, contrariando o fato de que $x$ foi obtido de modo a satisfazer $b<L(x)$. ◻

**Corolário 4.1**. *Toda função logarítmica $L:\mathbb{R}^+\to\mathbb{R}$ é uma correspondência biunívoca (bijeção) entre $\mathbb{R}^+$ e $\mathbb{R}$.*

## 4.3 Exponenciais

**Definição 4.2** (Exponencial). Uma bijeção $E:\mathbb{R}\to\mathbb{R}^+$ chama-se uma *função exponencial*, indicada pela notação $E(x)=a^x$, quando sua inversa $L:\mathbb{R}^+\to\mathbb{R}$ é uma função logarítmica, ou seja,
$$
L(x)=y=\log_ax\ \Leftrightarrow\ a^y=x.
$$
Seja $a$ um número real positivo diferente de $1$. A bijeção $E:\mathbb{R}\to\mathbb{R}^+$, com $E(x)=a^x$, é dita *função exponencial de base $a$*.

Para quaisquer $x,y\in\mathbb{R}$, a função exponencial possui as seguintes propriedades:

**Propriedade 4.9**. *$E(x+y)=E(x)\cdot E(y)$.*

*Com efeito, $E(x+y)=a^{x+y}=a^x\cdot a^y=E(x)\cdot E(y)$.*

**Propriedade 4.10**. *Se $E(x_0)=0$ para algum $x_0\in\mathbb{R}$, então $E$ é identicamente nula.*

*Com efeito, se existir algum $x_0\in\mathbb{R}$ tal que $E(x_0)=0$ então, para todo $x\in\mathbb{R}$ teremos
$$
E(x)=E\big(x_0+(x-x_0)\big)=E(x_0)\cdot E(x-x_0)=0\cdot E(x-x_0)=0,
$$
logo $E$ será identicamente nula. Mais ainda, a função é sempre positiva, $E(x)>0$ para todo $x\in\mathbb{R}$, pois
$$
E(x)=E\!\left(\frac x2+\frac x2\right)=E\!\left(\frac x2\right)\cdot E\!\left(\frac x2\right)=\left[E\!\left(\frac x2\right)\right]^2>0.
$$
*

**Propriedade 4.11**. *$E(1)=a$.*

*Com efeito, como $E(1)=x\Leftrightarrow\log_ax=1\Leftrightarrow x=a$. Então, $E(1)=a$.*

**Propriedade 4.12**. *$x<y\Leftrightarrow a^x<a^y$, quando $a>1$, e $x<y\Leftrightarrow a^x>a^y$, quando $0<a<1$.*

*A propriedade diz que a função exponencial é crescente para $a>1$ e decrescente quando $0<a<1$.*

Daí resultará que existe uma única maneira de definir o valor de $E(x)=a^x$ quando $x$ é irracional. Supondo que $a>1$, então $a^x$ tem a seguinte propriedade:
$$
r<x<s,\ \text{com }r,s\in\mathbb{Q}\ \Rightarrow\ a^r<a^x<a^s.
$$
Não podem existir dois números reais diferentes, digamos $\alpha<\beta$, com a propriedade acima. Se existissem tais $\alpha$ e $\beta$ teríamos
$$
r<x<s,\ r,s\in\mathbb{Q}\ \Rightarrow\ a^r<\alpha<\beta<a^s
$$
e então o intervalo $[\alpha,\beta]$ não conteria nenhuma potência de $a$ com expoente racional, o que é um absurdo.

Portanto, quando $x$ é irracional, $a^x$ é o único número real cujas aproximações por falta são as potências $a^r$, $r<x$, e cujas aproximações por excesso são as potências $a^s$, $x<s$.

**Propriedade 4.13**. *A função $E:\mathbb{R}\to\mathbb{R}^{+*}$, $E(x)=a^x$, $a\neq1$, é ilimitada superiormente.*

*Se $a>1$, então $a^x$ cresce indefinidamente quando $x>0$, ou seja, $\displaystyle\lim_{x\to\infty}a^x=+\infty$. E se $0<a<1$, $a^x$ torna-se arbitrariamente grande quando $x<0$, ou seja, $\displaystyle\lim_{x\to-\infty}a^x=+\infty$.*

**Propriedade 4.14**. *A função exponencial é contínua.*

*Isto significa que, dado $x_0\in\mathbb{R}$ é possível tornar a diferença $|a^x-a^{x_0}|$ tão pequena quanto se deseja, desde que $x$ seja tomado suficientemente próximo de $x_0$, ou seja, $\displaystyle\lim_{x\to x_0}a^x=a^{x_0}$.*

*Suponhamos $a>1$ e $h=x-x_0>0$. Dado arbitrariamente $\varepsilon>0$, mostraremos que, tomando $h$ pequeno, teremos $a^h<1+\varepsilon$. Seja $n\in\mathbb{N}$ tal que $n>\dfrac{a-1}{\varepsilon}$; temos que $n\varepsilon>a-1$ logo, $a<1+n\varepsilon$.*

**Desigualdade de Bernoulli*[^1]: se $n\in\mathbb{N}$ e $x\ge-1$, vale $(1+x)^n\ge1+nx$. Pela desigualdade, temos $(1+\varepsilon)^n>1+n\varepsilon$, então $a<(1+\varepsilon)^n$ e $\dfrac1{a^n}<1+\varepsilon$ (tomando $h=\frac1n$).*

*Agora fixado $x_0\in\mathbb{R}$ e $h=x-x_0$, temos
$$
a^x-a^{x_0}=a^{x_0+h}-a^{x_0}=a^{x_0}(a^h-1).
$$
Se $x$ se aproxima de $x_0$, $h$ tende a zero, $a^h$ tende a $1$, $a^h-1$ tende a zero, logo $\displaystyle\lim_{x\to x_0}(a^x-a^{x_0})=0$, ou seja, $\displaystyle\lim_{x\to x_0}a^x=a^{x_0}$.*

**Propriedade 4.15**. *A função $E:\mathbb{R}\to\mathbb{R}^{+*}$, $E(x)=a^x$, $a\neq1$, é sobrejetiva.*

*Esta afirmação quer dizer que para todo número real $b>0$ existe algum $x\in\mathbb{R}$ tal que $a^x=b$.*

*Supomos $a>1$, $n\in\mathbb{N}$, escolhemos uma potência $a^{r_n}$, com $r_n$, no intervalo $\left(b-\frac1n,b+\frac1n\right)$ de modo que $\left|b-a^{r_n}\right|<\dfrac1n$. Portanto, $\displaystyle\lim a^{r_n}=b$. Assim, escolhemos as potências $r_n$ sucessivamente, tais que
$$
a^{r_1}<a^{r_2}<\cdots<a^{r_n}<\cdots<b.
$$
Assim, $(r_n)$ é uma sequência crescente, limitada superiormente por $s$. Logo, os $r_n$ são valores aproximados por falta de um número real $x$, tal que $\displaystyle\lim r_n=x$. A função exponencial sendo contínua, temos então
$$
a^x=\lim a^{r_n}=b,
$$
como queríamos demonstrar.*

Vemos, pois, que para todo número real positivo $a$, diferente de $1$, a função exponencial $E:\mathbb{R}\to\mathbb{R}^+$, dada por $E(x)=a^x$, é uma correspondência biunívoca entre $\mathbb{R}$ e $\mathbb{R}^+$, crescente se $a>1$, decrescente se $0<a<1$, com propriedade de transformar somas em produtos, isto é, $E(x+y)=E(x)\cdot E(y)$.

[^1]: *Desigualdade demonstrada no Teorema [5](book:chapter-05#capitalização-composta-juros-compostos).*
