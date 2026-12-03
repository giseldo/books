# Fundamentos de Progressões Aritméticas e Geométricas

## 3.1 Contexto Histórico

As progressões foram estudadas desde povos muito antigos como os babilônios. Inicialmente, procurou-se estabelecer padrões como o da enchente do Rio Nilo, onde os egípcios de 5000 anos atrás tiveram que observar os períodos em que ocorria a enchente do rio, pois para poderem plantar na época certa e assim garantir seus alimentos, os egípcios precisavam saber quando haveria inundação. Havia, portanto, necessidade de se conhecer o padrão desse acontecimento.

Eles observaram que o rio subia logo depois que a estrela Sirius se levantava a leste, um pouco antes do sol. Notando que isso acontecia a cada 365 dias, os egípcios criaram um calendário solar composto de doze meses, de 30 dias cada mês. Os egípcios dividiram os doze meses em três estações de quatro meses: período de semear, período de crescimento e período da colheita.

## 3.2 Progressão Aritmética (P.A.)

**Definição 3.1** (Progressão Aritmética). Uma progressão aritmética é uma sequência de números $(a_1,a_2,a_3,\dots,a_n,\dots)$ na qual é constante a diferença entre cada termo $a_n$ e o seu antecessor $a_{n-1}$. Essa diferença constante é chamada de *razão* da progressão e será representada por $r$. Assim, uma progressão aritmética de razão $r$ é uma sequência $(a_n)$ na qual $a_n-a_{n-1}=r$, para todo $n$ inteiro e positivo.

**Exemplo 3.1**. O preço de um certo carro novo é $R\textdollar{}\,39.000{,}00$. No final do primeiro ano de uso ele vale $R\textdollar{}\,36.600{,}00$ e no final do segundo ano de uso ele vale $R\textdollar{}\,34.200{,}00$. Como saber o preço desse carro com $8$ anos de uso? São comuns, na vida real, grandezas que sofrem variações iguais em intervalos de tempos iguais. Note que o valor do carro decresce de $R\textdollar{}\,2.400{,}00$ em $R\textdollar{}\,2.400{,}00$ para cada ano de uso. Este valor é chamado de razão desta sequência e tal sequência é chamada de Progressão Aritmética (PA).

**Classificação 3.1**. As progressões aritméticas (PA) podem ser classificadas em:

1.  **Crescentes** — são as PA’s em que cada termo é maior que o anterior. É imediato que isso ocorre somente se $r>0$, pois:
    $$
    a_n>a_{n-1}\Leftrightarrow a_n-a_{n-1}>0\Leftrightarrow r>0.
    $$
    Por exemplo: $(11,18,25,\dots)$ (PA crescente, $r=7$) (cada termo é igual ao anterior mais $7$).

2.  **Constantes** — são as PA’s em que cada termo é igual ao anterior. Isso só ocorre quando $r=0$, pois:
    $$
    a_n=a_{n-1}\Leftrightarrow a_n-a_{n-1}=0\Leftrightarrow r=0.
    $$
    Por exemplo: $(-1,-1,-1,\dots)$ (PA constante, $r=0$) (todos os termos iguais).

3.  **Decrescentes** — são as PA’s em que cada termo é menor que o anterior. Isso ocorre somente se $r<0$, pois:
    $$
    a_n<a_{n-1}\Leftrightarrow a_n-a_{n-1}<0\Leftrightarrow r<0.
    $$
    Por exemplo: $(12,3,-6,\dots)$ (PA decrescente, $r=-9$) (cada termo é igual ao anterior menos $9$).

**Teorema 3.1**. *Se $(a_n)$ é uma progressão aritmética de razão $r$, então $a_n=a_1+(n-1)r$, para todo $n$ inteiro e positivo.*

*Proof.* Pela definição de progressão aritmética, temos
$$
\begin{aligned}
a_2-a_1&=r\\
a_3-a_2&=r\\
a_4-a_3&=r\\
&\ \,\vdots\\
a_n-a_{n-1}&=r.
\end{aligned}
$$
Somando essas $n-1$ igualdades, obtemos $a_n-a_1=(n-1)r$, isto é, $a_n=a_1+(n-1)r$. Esta expressão representa o termo geral da progressão aritmética. ◻

**Exemplo 3.2**. Em cada região especificada pela Agência Nacional de Telecomunicações (Anatel), as frequências das emissoras de rádio FM devem variar de $87{,}9$ MHz a $107{,}9$ MHz, e a diferença entre duas frequências consecutivas deve ser $0{,}2$ MHz. Qual o número máximo de emissoras FM que podem funcionar em uma mesma região determinada pela Anatel?

*Solução.* Como a diferença entre as frequências de duas emissoras consecutivas deve ser $0{,}2$ MHz, temos que todas as frequências de determinada região formam uma P.A. de razão $r=0{,}2$, com $a_1=87{,}9$ e $a_n\le107{,}9$. Para saber o número máximo de emissoras, basta determinar o número de elementos dessa P.A., ou seja, determinar $n$ tal que $a_n=107{,}9$. Sendo $a_n=a_1+(n-1)r$, temos
$$
107{,}9=87{,}9+(n-1)\cdot0{,}2\ \Rightarrow\ 20=(n-1)\cdot0{,}2\ \Rightarrow\ 100=n-1,
$$
isto é, $n=101$. Portanto, $101$ emissoras de rádio FM.

Quando o grande matemático Carl F. Gauss (1777–1855) tinha sete anos de idade, seu professor lhe pediu que calculasse a soma dos inteiros de $1$ até $100$. O professor, esperando que o trabalho durasse pelo menos uma hora, ficou surpreso quando, em poucos minutos, o pequeno Gauss anunciou que o valor da soma era $5050$. A resposta estava correta e, curioso, o professor lhe perguntou como conseguira fazer o cálculo tão rapidamente. Gauss explicou-lhe que somara primeiramente $1+100$, $2+99$, $3+98$, … Assim obtivera $50$ somas iguais a $101$ e a resposta era $50\cdot101=5050$.

Baseado nessa mesma ideia, podemos calcular a soma dos termos de uma progressão aritmética (PA) qualquer.

**Teorema 3.2**. *A soma dos $n$ primeiros termos da progressão aritmética $(a_n)=(a_1,a_2,\dots,a_n,\dots)$ é igual a
$$

S_n=\frac{(a_1+a_n)\,n}{2}.\tag{3.1}
$$
*

*Proof.* Temos
$$
S_n=a_1+a_2+a_3+\cdots+a_{n-2}+a_{n-1}+a_n
$$
e
$$
S_n=a_n+a_{n-1}+a_{n-2}+\cdots+a_3+a_2+a_1.
$$
Daí,
$$
2S_n=(a_1+a_n)+(a_2+a_{n-1})+(a_3+a_{n-2})+\cdots+(a_n+a_1).
$$
Observe que, ao passar de um parêntese para o seguinte, a primeira parcela aumenta de $r$ e a segunda parcela diminui de $r$, o que não altera a soma. Portanto, todos os parênteses são iguais ao primeiro, $(a_1+a_n)$. Logo, $2S_n=(a_1+a_n)n$ ou
$$
S_n=\frac{(a_1+a_n)n}{2}.\qedhere
$$
 ◻

**Exemplo 3.3**. A razão de uma P.A. é igual a $12\%$ do primeiro termo. Sabendo que o $11^{\circ}$ termo vale $33$, determine o valor da soma dos $20$ primeiros termos dessa P.A.

*Solução.*

- Temos $r=12\%\,a_1=0{,}12\,a_1$.

- $a_{11}=33\Rightarrow a_1+(11-1)\cdot0{,}12\,a_1=33\Rightarrow a_1=15$.

- Portanto, $r=0{,}12\cdot15=1{,}8$ e $a_{20}=15+(20-1)\cdot1{,}8=49{,}2$.

- Assim, $S_{20}=\dfrac{(15+49{,}2)\cdot20}{2}\Rightarrow S_{20}=642$.

**Exemplo 3.4**. Senhor Paulo resolveu dar a seu filho Chiquinho uma mesada de $R\textdollar{}\,300{,}00$ por mês. Chiquinho, que é muito esperto, disse a seu pai que, em vez da mesada de $R\textdollar{}\,300{,}00$, gostaria de receber um pouquinho a cada dia: $R\textdollar{}\,1{,}00$ no primeiro dia de cada mês e, a cada dia, $R\textdollar{}\,1{,}00$ a mais que no dia anterior até o final de cada mês. Senhor Paulo concordou, mas ao final do primeiro mês, logo percebeu que havia saído no prejuízo. Calcule quanto, em um mês com $30$ dias, Chiquinho receberá a mais do que receberia com a mesada de $R\textdollar{}\,300{,}00$.

*Solução.* Como Chiquinho recebe $R\textdollar{}\,1{,}00$ no primeiro dia e um $R\textdollar{}\,1{,}00$ a mais que no dia anterior, é fácil ver que os valores diários formam uma P.A. crescente de razão igual a $1$. O montante em $30$ dias é a soma dessa P.A. Portanto,

- $a_1=1$

- $a_{30}=1+29\cdot1=30$

- $S_{30}=\dfrac{(a_1+a_{30})\,n}{2}=\dfrac{(1+30)\cdot30}{2}=\dfrac{31\cdot30}{2}=31\cdot15=465.$

Logo, Chiquinho receberá a mais $R\textdollar{}\,165{,}00$.

## 3.3 Progressão Geométrica (P.G.)

**Definição 3.2** (Progressão Geométrica). Uma progressão geométrica é uma sequência de números $(a_1,a_2,a_3,\dots,a_n,\dots)$ na qual é constante o quociente da divisão de cada termo a partir do segundo pelo seu antecessor. Esse quociente constante é representado por $q$ e chamado de *razão* da progressão. Logo, para avançar do primeiro termo para o segundo, multiplicamos por $q$ este termo, ou seja, $a_2=a_1q$ e do segundo termo para o terceiro de novo multiplicamos por $q$ este termo e temos $a_3=a_2q$. Assim, uma progressão geométrica de razão $q$ é uma sequência $(a_n)$ na qual $a_n=a_{n-1}q$, para todo $n$ inteiro positivo.

**Exemplo 3.5**. São progressões geométricas:

- $(1,2,4,8,16,\dots)$ em que $a_1=1$ e $q=2$;

- $(-1,-3,-9,-27,\dots)$ em que $a_1=-1$ e $q=3$;

- $(21,21,21,\dots)$ em que $a_1=21$ e $q=1$.

**Classificação 3.2**. As progressões geométricas (PG) podem ser classificadas em:

1.  **Crescente** — São as PG’s em que cada termo é maior que o anterior. Notemos que isso ocorre de duas maneiras:

    1.  PG com termos positivos: $a_n>a_{n-1}\Leftrightarrow\dfrac{a_n}{a_{n-1}}>1\Leftrightarrow q>1$;  
        por exemplo: $(3,12,48,\dots)$ em que $a_1=3$ e $q=4$.

    2.  PG com termos negativos: $a_n>a_{n-1}\Leftrightarrow0<\dfrac{a_n}{a_{n-1}}<1\Leftrightarrow0<q<1$;  
        por exemplo: $\left(-28,-14,-7,-\tfrac72,\dots\right)$ em que $a_1=-28$ e $q=\tfrac12$.

2.  **Constante** — São PG’s em que cada termo é igual ao anterior. Observemos que isso ocorre em duas situações:

    1.  PG com termos todos nulos: $a_1=0$ e $q$ qualquer;

    2.  PG com termos iguais e não nulos: $a_n=a_{n-1}\Leftrightarrow\dfrac{a_n}{a_{n-1}}=1\Leftrightarrow q=1$;  
        por exemplo: $(5,5,5,5,\dots)$ em que $a_1=5$ e $q=1$.

3.  **Decrescente** — São as PG’s em que cada termo é menor que o anterior. Notemos que isso ocorre de duas maneiras:

    1.  PG com termos positivos: $a_n<a_{n-1}\Leftrightarrow0<\dfrac{a_n}{a_{n-1}}<1\Leftrightarrow0<q<1$;  
        por exemplo: $\left(5,1,\tfrac15,\tfrac1{25},\dots\right)$ em que $a_1=5$ e $q=\tfrac15$.

    2.  PG com termos negativos: $a_n<a_{n-1}\Leftrightarrow\dfrac{a_n}{a_{n-1}}>1\Leftrightarrow q>1$;  
        por exemplo: $(-3,-12,-48,-192,\dots)$ em que $a_1=-3$ e $q=4$.

4.  **Alternantes** — São as PG’s em que cada termo tem sinal contrário ao do termo anterior. Isso ocorre quando $q<0$. Por exemplo: $(3,-6,12,-24,\dots)$ em que $a_1=3$ e $q=-2$.

5.  **Estacionária** — São as PG’s em que $a_1\neq0$ e $a_2=a_3=a_4=\cdots=0$. Isso ocorre quando $q=0$. Por exemplo: $(3,0,0,0,\dots)$ em que $a_1=3$ e $q=0$.

**Teorema 3.3**. *Em toda progressão geométrica $(a_n)$ de razão $q$, tem-se $a_n=a_1q^{n-1}$, para todo $n$ inteiro e positivo.*

*Proof.* Pela definição de progressão geométrica, temos que
$$
\begin{aligned}
a_2&=a_1q\\
a_3&=a_2q\\
a_4&=a_3q\\
&\ \,\vdots\\
a_n&=a_{n-1}q.
\end{aligned}
$$
Multiplicando essas $n-1$ igualdades, obtemos $a_n=a_1q^{n-1}$. Esta expressão representa o termo geral da progressão geométrica. ◻

**Exemplo 3.6**. Determinar o $9^{\circ}$ termo da PG $(3,12,48,\dots)$.

*Solução.* Devemos determinar $a_n=a_1q^{n-1}$ dessa PG tal que $a_1=3$, $q=\dfrac{a_2}{a_1}=\dfrac{12}{3}=4$ e $n=9$. Logo, $a_9=3\cdot4^8=3\cdot65.536=196.608$.

**Exemplo 3.7**. Uma estimativa prevê um crescimento anual de $0{,}15\%$ na população de uma cidade. Supondo que essa estimativa esteja correta, calcular a população dessa cidade daqui a $12$ anos, sabendo que a população atual é de $63.500$ habitantes.

*Solução.* A sequência crescente das populações, ano a ano, dessa cidade, a partir do momento atual, é a PG de razão $1{,}0015$ e primeiro termo $63.500$. O termo $a_{12}$ dessa PG é a população da cidade daqui a $12$ anos. Pela expressão do termo geral, temos que
$$
a_{12}=63.500\cdot(1{,}0015)^{11}.
$$
Com o auxílio de uma calculadora, obtemos $(1{,}0015)^{11}\approx1{,}017$ e, portanto, $a_{12}\approx63.500\cdot1{,}017=64.579{,}5.$ Logo, daqui a $12$ anos a população da cidade será de $64.579$ habitantes, aproximadamente.

**Teorema 3.4**. *A soma dos $n$ primeiros termos de uma progressão geométrica $(a_n)$ de razão $q\neq1$ é igual a
$$

S_n=a_1\cdot\frac{1-q^n}{1-q}.\tag{3.2}
$$
*

*Demonstração (primeiro método).* Seja $S_n=a_1+a_2+a_3+\dots+a_{n-1}+a_n$ e, multiplicando por $q$, obtemos
$$
qS_n=a_2+a_3+\dots+a_{n-1}+a_n+a_nq.
$$
Subtraindo essas igualdades, obtemos
$$
S_n-qS_n=a_1-a_nq=a_1-a_1q^n,
$$
ou seja, $S_n(1-q)=a_1(1-q^n)$. Daí, já que $q\neq1$, temos $S_n=a_1\cdot\dfrac{1-q^n}{1-q}$. ◻

*Demonstração (segundo método: Indução Matemática).* Considere $S_n=a_1\cdot\dfrac{1-q^n}{1-q}$. Note que $P(1):S_1=a_1\cdot\dfrac{1-q^1}{1-q}=a_1$ é verdadeiro.

Agora, suponhamos que para algum $n\in\mathbb{N}$, tenhamos $P(n)$ verdadeiro, isto é, a fórmula [(3.2)](#3-3-progressão-geométrica-p-g) é válida para tal valor $n$. Queremos provar que $P(n+1)$ é verdadeiro, isto é, $S_{n+1}=a_1\cdot\dfrac{1-q^{n+1}}{1-q}$. Desenvolvendo, temos que $S_{n+1}=S_n+a_{n+1}$, logo
$$
\begin{aligned}
S_{n+1}&=a_1\cdot\frac{1-q^n}{1-q}+a_1\cdot q^n
=a_1\cdot\frac{1-q^n+(1-q)q^n}{1-q}\\
&=a_1\cdot\frac{1-q^n+q^n-q^{n+1}}{1-q}
=a_1\cdot\frac{1-q^{n+1}}{1-q}.\qedhere
\end{aligned}
$$
 ◻

**Exemplo 3.8**. Calcule a soma das $10$ parcelas iniciais da série $(1+3+9+27+\cdots)$.

*Solução.* Se $q=3$, $a_1=1$ e $n=10$, aplicando a fórmula [(3.2)](#3-3-progressão-geométrica-p-g), então
$$
S_{10}=1\cdot\frac{1-3^{10}}{1-3}=29.524.
$$

**Exemplo 3.9**. Haroldo fez um regime alimentar durante nove meses. No primeiro mês, emagreceu $4$ kg e, em cada um dos demais meses, emagreceu metade do que emagrecera no mês anterior. Quantos quilogramas Haroldo perdeu nesses nove meses?

*Solução.* É fácil ver que os valores mensais formam uma P.G. decrescente de razão igual a $\tfrac12$. Para responder a essa pergunta, vamos construir a sequência formada pelos quilogramas perdidos nesse período:
$$
\left(4,\,2,\,1,\,\tfrac12,\,\tfrac14,\,\tfrac18,\,\tfrac1{16},\,\tfrac1{32},\,\tfrac1{64}\right).
$$
Indiquemos por $S_9$ a soma de seus nove termos:
$$
\begin{aligned}
S_9&=a_1\cdot\frac{1-q^9}{1-q}=4\cdot\frac{1-\left(\frac12\right)^9}{1-\frac12}
=8\left(1-\frac1{512}\right)\\
&=8-\frac{8}{512}=8-\frac1{64}=\frac{511}{64}\approx7{,}984.
\end{aligned}
$$
Logo, Haroldo emagreceu $8$ kg aproximadamente.
