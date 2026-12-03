# Fundamentals of Arithmetic and Geometric Progressions

## 3.1 Historical Background

Progressions have been studied since very ancient peoples such as the Babylonians. Initially, people sought to establish patterns such as that of the flooding of the Nile River: 5,000 years ago, the Egyptians had to observe the periods in which the river flooded, because in order to plant at the right time and thus secure their food, they needed to know when the flood would come. It was therefore necessary to know the pattern of this event.

They observed that the river rose shortly after the star Sirius appeared in the east, just before sunrise. Noticing that this happened every 365 days, the Egyptians created a solar calendar consisting of twelve months of 30 days each. They divided the twelve months into three seasons of four months: the sowing period, the growing period, and the harvest period.

## 3.2 Arithmetic Progression (A.P.)

**Definition 3.1** (Arithmetic Progression). An arithmetic progression is a sequence of numbers $(a_1,a_2,a_3,\dots,a_n,\dots)$ in which the difference between each term $a_n$ and its predecessor $a_{n-1}$ is constant. This constant difference is called the *common difference* of the progression and is denoted by $r$. Thus, an arithmetic progression with common difference $r$ is a sequence $(a_n)$ in which $a_n-a_{n-1}=r$ for every positive integer $n$.

**Example 3.1**. The price of a certain new car is $R\textdollar{}\,39.000{,}00$. At the end of its first year of use it is worth $R\textdollar{}\,36.600{,}00$, and at the end of its second year it is worth $R\textdollar{}\,34.200{,}00$. How can we find the price of this car after $8$ years of use? In real life, quantities that change by equal amounts over equal time intervals are common. Note that the value of the car decreases by $R\textdollar{}\,2.400{,}00$ for each year of use. This value is called the common difference of the sequence, and such a sequence is called an Arithmetic Progression (AP).

**Classification 3.1**. Arithmetic progressions (APs) can be classified as:

1.  **Increasing** — APs in which each term is greater than the previous one. Clearly, this occurs only if $r>0$, since:
    $$
    a_n>a_{n-1}\Leftrightarrow a_n-a_{n-1}>0\Leftrightarrow r>0.
    $$
    For example: $(11,18,25,\dots)$ (increasing AP, $r=7$) (each term equals the previous one plus $7$).

2.  **Constant** — APs in which each term is equal to the previous one. This occurs only when $r=0$, since:
    $$
    a_n=a_{n-1}\Leftrightarrow a_n-a_{n-1}=0\Leftrightarrow r=0.
    $$
    For example: $(-1,-1,-1,\dots)$ (constant AP, $r=0$) (all terms are equal).

3.  **Decreasing** — APs in which each term is less than the previous one. This occurs only if $r<0$, since:
    $$
    a_n<a_{n-1}\Leftrightarrow a_n-a_{n-1}<0\Leftrightarrow r<0.
    $$
    For example: $(12,3,-6,\dots)$ (decreasing AP, $r=-9$) (each term equals the previous one minus $9$).

**Theorem 3.1**. *If $(a_n)$ is an arithmetic progression with common difference $r$, then $a_n=a_1+(n-1)r$ for every positive integer $n$.*

*Proof.* By the definition of an arithmetic progression, we have
$$
\begin{aligned}
a_2-a_1&=r\\
a_3-a_2&=r\\
a_4-a_3&=r\\
&\ \,\vdots\\
a_n-a_{n-1}&=r.
\end{aligned}
$$
Adding these $n-1$ equalities, we obtain $a_n-a_1=(n-1)r$, that is, $a_n=a_1+(n-1)r$. This expression is the general term of the arithmetic progression. ◻

**Example 3.2**. In each region specified by the Brazilian National Telecommunications Agency (Anatel), FM radio station frequencies must range from $87{,}9$ MHz to $107{,}9$ MHz, and the difference between two consecutive frequencies must be $0{,}2$ MHz. What is the maximum number of FM stations that can operate in a single region defined by Anatel?

*Solution.* Since the difference between the frequencies of two consecutive stations must be $0{,}2$ MHz, all the frequencies in a given region form an A.P. with common difference $r=0{,}2$, with $a_1=87{,}9$ and $a_n\le107{,}9$. To find the maximum number of stations, we just need to determine the number of elements of this A.P., that is, to find $n$ such that $a_n=107{,}9$. Since $a_n=a_1+(n-1)r$, we have
$$
107{,}9=87{,}9+(n-1)\cdot0{,}2\ \Rightarrow\ 20=(n-1)\cdot0{,}2\ \Rightarrow\ 100=n-1,
$$
that is, $n=101$. Therefore, $101$ FM radio stations.

When the great mathematician Carl F. Gauss (1777–1855) was seven years old, his teacher asked him to calculate the sum of the integers from $1$ to $100$. The teacher, expecting the task to take at least an hour, was surprised when, within a few minutes, young Gauss announced that the sum was $5050$. The answer was correct and, curious, the teacher asked how he had managed to do the calculation so quickly. Gauss explained that he had first added $1+100$, $2+99$, $3+98$, … In this way he obtained $50$ sums equal to $101$, and the answer was $50\cdot101=5050$.

Based on this same idea, we can calculate the sum of the terms of any arithmetic progression (AP).

**Theorem 3.2**. *The sum of the first $n$ terms of the arithmetic progression $(a_n)=(a_1,a_2,\dots,a_n,\dots)$ is equal to
$$

S_n=\frac{(a_1+a_n)\,n}{2}.\tag{3.1}
$$
*

*Proof.* We have
$$
S_n=a_1+a_2+a_3+\cdots+a_{n-2}+a_{n-1}+a_n
$$
and
$$
S_n=a_n+a_{n-1}+a_{n-2}+\cdots+a_3+a_2+a_1.
$$
Hence,
$$
2S_n=(a_1+a_n)+(a_2+a_{n-1})+(a_3+a_{n-2})+\cdots+(a_n+a_1).
$$
Note that, in moving from one pair of parentheses to the next, the first summand increases by $r$ and the second decreases by $r$, which does not change the sum. Therefore, all the parenthesized sums are equal to the first one, $(a_1+a_n)$. Thus, $2S_n=(a_1+a_n)n$, or
$$
S_n=\frac{(a_1+a_n)n}{2}.\qedhere
$$
 ◻

**Example 3.3**. The common difference of an A.P. is equal to $12\%$ of its first term. Given that the $11$th term is $33$, find the sum of the first $20$ terms of this A.P.

*Solution.*

- We have $r=12\%\,a_1=0{,}12\,a_1$.

- $a_{11}=33\Rightarrow a_1+(11-1)\cdot0{,}12\,a_1=33\Rightarrow a_1=15$.

- Therefore, $r=0{,}12\cdot15=1{,}8$ and $a_{20}=15+(20-1)\cdot1{,}8=49{,}2$.

- Thus, $S_{20}=\dfrac{(15+49{,}2)\cdot20}{2}\Rightarrow S_{20}=642$.

**Example 3.4**. Mr. Paulo decided to give his son Chiquinho an allowance of $R\textdollar{}\,300{,}00$ per month. Chiquinho, who is very clever, told his father that, instead of the $R\textdollar{}\,300{,}00$ allowance, he would like to receive a little bit each day: $R\textdollar{}\,1{,}00$ on the first day of each month and, each day, $R\textdollar{}\,1{,}00$ more than on the previous day until the end of each month. Mr. Paulo agreed, but at the end of the first month he soon realized that he had come out at a loss. Calculate how much more, in a $30$-day month, Chiquinho will receive than he would with the $R\textdollar{}\,300{,}00$ allowance.

*Solution.* Since Chiquinho receives $R\textdollar{}\,1{,}00$ on the first day and $R\textdollar{}\,1{,}00$ more than on the previous day thereafter, it is easy to see that the daily amounts form an increasing A.P. with common difference $1$. The total over $30$ days is the sum of this A.P. Therefore,

- $a_1=1$

- $a_{30}=1+29\cdot1=30$

- $S_{30}=\dfrac{(a_1+a_{30})\,n}{2}=\dfrac{(1+30)\cdot30}{2}=\dfrac{31\cdot30}{2}=31\cdot15=465.$

Thus, Chiquinho will receive $R\textdollar{}\,165{,}00$ more.

## 3.3 Geometric Progression (G.P.)

**Definition 3.2** (Geometric Progression). A geometric progression is a sequence of numbers $(a_1,a_2,a_3,\dots,a_n,\dots)$ in which the quotient of each term, from the second onward, by its predecessor is constant. This constant quotient is denoted by $q$ and called the *common ratio* of the progression. Thus, to go from the first term to the second, we multiply that term by $q$, that is, $a_2=a_1q$; and from the second term to the third we again multiply by $q$, obtaining $a_3=a_2q$. Thus, a geometric progression with common ratio $q$ is a sequence $(a_n)$ in which $a_n=a_{n-1}q$ for every positive integer $n$.

**Example 3.5**. The following are geometric progressions:

- $(1,2,4,8,16,\dots)$, where $a_1=1$ and $q=2$;

- $(-1,-3,-9,-27,\dots)$, where $a_1=-1$ and $q=3$;

- $(21,21,21,\dots)$, where $a_1=21$ and $q=1$.

**Classification 3.2**. Geometric progressions (GPs) can be classified as:

1.  **Increasing** — GPs in which each term is greater than the previous one. Note that this occurs in two ways:

    1.  GP with positive terms: $a_n>a_{n-1}\Leftrightarrow\dfrac{a_n}{a_{n-1}}>1\Leftrightarrow q>1$;  
        for example: $(3,12,48,\dots)$, where $a_1=3$ and $q=4$.

    2.  GP with negative terms: $a_n>a_{n-1}\Leftrightarrow0<\dfrac{a_n}{a_{n-1}}<1\Leftrightarrow0<q<1$;  
        for example: $\left(-28,-14,-7,-\tfrac72,\dots\right)$, where $a_1=-28$ and $q=\tfrac12$.

2.  **Constant** — GPs in which each term is equal to the previous one. Note that this occurs in two situations:

    1.  GP with all terms zero: $a_1=0$ and any $q$;

    2.  GP with equal nonzero terms: $a_n=a_{n-1}\Leftrightarrow\dfrac{a_n}{a_{n-1}}=1\Leftrightarrow q=1$;  
        for example: $(5,5,5,5,\dots)$, where $a_1=5$ and $q=1$.

3.  **Decreasing** — GPs in which each term is less than the previous one. Note that this occurs in two ways:

    1.  GP with positive terms: $a_n<a_{n-1}\Leftrightarrow0<\dfrac{a_n}{a_{n-1}}<1\Leftrightarrow0<q<1$;  
        for example: $\left(5,1,\tfrac15,\tfrac1{25},\dots\right)$, where $a_1=5$ and $q=\tfrac15$.

    2.  GP with negative terms: $a_n<a_{n-1}\Leftrightarrow\dfrac{a_n}{a_{n-1}}>1\Leftrightarrow q>1$;  
        for example: $(-3,-12,-48,-192,\dots)$, where $a_1=-3$ and $q=4$.

4.  **Alternating** — GPs in which each term has the opposite sign of the previous term. This occurs when $q<0$. For example: $(3,-6,12,-24,\dots)$, where $a_1=3$ and $q=-2$.

5.  **Stationary** — GPs in which $a_1\neq0$ and $a_2=a_3=a_4=\cdots=0$. This occurs when $q=0$. For example: $(3,0,0,0,\dots)$, where $a_1=3$ and $q=0$.

**Theorem 3.3**. *In every geometric progression $(a_n)$ with common ratio $q$, we have $a_n=a_1q^{n-1}$ for every positive integer $n$.*

*Proof.* By the definition of a geometric progression, we have
$$
\begin{aligned}
a_2&=a_1q\\
a_3&=a_2q\\
a_4&=a_3q\\
&\ \,\vdots\\
a_n&=a_{n-1}q.
\end{aligned}
$$
Multiplying these $n-1$ equalities, we obtain $a_n=a_1q^{n-1}$. This expression is the general term of the geometric progression. ◻

**Example 3.6**. Find the $9$th term of the GP $(3,12,48,\dots)$.

*Solution.* We must find $a_n=a_1q^{n-1}$ for this GP, with $a_1=3$, $q=\dfrac{a_2}{a_1}=\dfrac{12}{3}=4$, and $n=9$. Thus, $a_9=3\cdot4^8=3\cdot65.536=196.608$.

**Example 3.7**. An estimate predicts an annual growth of $0{,}15\%$ in the population of a city. Assuming this estimate is correct, calculate the population of the city $12$ years from now, given that the current population is $63.500$ inhabitants.

*Solution.* The increasing sequence of the city’s populations, year by year, starting from the present, is the GP with common ratio $1{,}0015$ and first term $63.500$. The term $a_{12}$ of this GP is the population of the city $12$ years from now. By the general term formula, we have
$$
a_{12}=63.500\cdot(1{,}0015)^{11}.
$$
Using a calculator, we obtain $(1{,}0015)^{11}\approx1{,}017$ and, therefore, $a_{12}\approx63.500\cdot1{,}017=64.579{,}5.$ Thus, $12$ years from now the city’s population will be approximately $64.579$ inhabitants.

**Theorem 3.4**. *The sum of the first $n$ terms of a geometric progression $(a_n)$ with common ratio $q\neq1$ is equal to
$$

S_n=a_1\cdot\frac{1-q^n}{1-q}.\tag{3.2}
$$
*

*Proof (first method).* Let $S_n=a_1+a_2+a_3+\dots+a_{n-1}+a_n$. Multiplying by $q$, we obtain
$$
qS_n=a_2+a_3+\dots+a_{n-1}+a_n+a_nq.
$$
Subtracting these equalities, we obtain
$$
S_n-qS_n=a_1-a_nq=a_1-a_1q^n,
$$
that is, $S_n(1-q)=a_1(1-q^n)$. Hence, since $q\neq1$, we have $S_n=a_1\cdot\dfrac{1-q^n}{1-q}$. ◻

*Proof (second method: Mathematical Induction).* Consider $S_n=a_1\cdot\dfrac{1-q^n}{1-q}$. Note that $P(1):S_1=a_1\cdot\dfrac{1-q^1}{1-q}=a_1$ is true.

Now suppose that $P(n)$ is true for some $n\in\mathbb{N}$, that is, formula [(3.2)](#3-3-geometric-progression-g-p) holds for that value of $n$. We want to prove that $P(n+1)$ is true, that is, $S_{n+1}=a_1\cdot\dfrac{1-q^{n+1}}{1-q}$. Expanding, we have $S_{n+1}=S_n+a_{n+1}$, so
$$
\begin{aligned}
S_{n+1}&=a_1\cdot\frac{1-q^n}{1-q}+a_1\cdot q^n
=a_1\cdot\frac{1-q^n+(1-q)q^n}{1-q}\\
&=a_1\cdot\frac{1-q^n+q^n-q^{n+1}}{1-q}
=a_1\cdot\frac{1-q^{n+1}}{1-q}.\qedhere
\end{aligned}
$$
 ◻

**Example 3.8**. Calculate the sum of the first $10$ terms of the series $(1+3+9+27+\cdots)$.

*Solution.* If $q=3$, $a_1=1$, and $n=10$, applying formula [(3.2)](#3-3-geometric-progression-g-p) gives
$$
S_{10}=1\cdot\frac{1-3^{10}}{1-3}=29.524.
$$

**Example 3.9**. Haroldo followed a diet for nine months. In the first month he lost $4$ kg and, in each of the following months, he lost half of what he had lost in the previous month. How many kilograms did Haroldo lose in these nine months?

*Solution.* It is easy to see that the monthly values form a decreasing G.P. with common ratio $\tfrac12$. To answer this question, let us build the sequence formed by the kilograms lost during this period:
$$
\left(4,\,2,\,1,\,\tfrac12,\,\tfrac14,\,\tfrac18,\,\tfrac1{16},\,\tfrac1{32},\,\tfrac1{64}\right).
$$
Let $S_9$ denote the sum of its nine terms:
$$
\begin{aligned}
S_9&=a_1\cdot\frac{1-q^9}{1-q}=4\cdot\frac{1-\left(\frac12\right)^9}{1-\frac12}
=8\left(1-\frac1{512}\right)\\
&=8-\frac{8}{512}=8-\frac1{64}=\frac{511}{64}\approx7{,}984.
\end{aligned}
$$
Thus, Haroldo lost approximately $8$ kg.
