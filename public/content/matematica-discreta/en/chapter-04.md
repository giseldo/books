# Fundamentals of Logarithms and Exponentials

## 4.1 Historical Background

With the development of astronomy and navigation at the end of the 16th century, the arithmetic calculations in use became longer and more laborious. Finding a method for quickly performing multiplications, divisions, powers, and root extractions was therefore a fundamental problem at the time.

The invention of logarithms came to have a tremendous impact on the structure of mathematics in arithmetic calculations. Several mathematicians contributed to the development of the logarithms we know today, but the Scotsman John Napier (1550–1617) was in fact the first to publish a work on logarithms, in 1614, although very similar ideas were developed independently by the Swiss Jost Bürgi (1552–1632) at roughly the same time. Bürgi, however, did not publish his results until 1620.

## 4.2 Logarithms

**Definition 4.1**. For every positive real number $a\neq1$, a real function $\log_a:\mathbb{R}^+\to\mathbb{R}$, whose domain is the set $\mathbb{R}^+$ of positive real numbers, is called a *logarithmic function with base $a$*, or a *system of logarithms*, when it has the following properties:

1.  If $a>1$, $\log_a$ is an increasing function, that is, $x<y\Rightarrow\log_a x<\log_a y$;

2.  $\log_a(xy)=\log_a x+\log_a y$ for all $x,y\in\mathbb{R}^+$.

For every $x\in\mathbb{R}^+$, the number $\log_a x$ is called the *logarithm* of $x$.

The properties of logarithmic functions listed below are consequences of A and B above.

**Property 4.1**. *A logarithmic function $\log_a:\mathbb{R}^+\to\mathbb{R}$ is always injective, that is, different numbers have different logarithms.*

*Proof.* Indeed, if $x,y\in\mathbb{R}^+$ are different, then either $x<y$ or $y<x$. In the first case, it follows from property A that $\log_a x<\log_a y$. In the second case, $\log_a y<\log_a x$. In either case, from $x\neq y$ we conclude that $\log_a x\neq\log_a y$. ◻

**Property 4.2**. *$\log_a1=0$.*

*Proof.* Indeed, by property B we have $\log_a1=\log_a(1\cdot1)=\log_a1+\log_a1$, so $\log_a1=0$. ◻

**Property 4.3**. *A logarithmic function is not defined at $x=0$.*

*Proof.* Indeed, if $\log_a0$ existed, then for $x\neq0$ we would have $\log_a0=\log_a(x\cdot0)=\log_ax+\log_a0$, so $\log_ax=0$. The function would then be identically zero, which contradicts property A. ◻

**Property 4.4**. *Numbers greater than $1$ have positive logarithms, and positive numbers less than $1$ have negative logarithms.*

*Proof.* Indeed, since $a>1$, $\log_a$ is increasing, so from $0<x<1<y$ it follows that $\log_ax<\log_a1<\log_ay$, that is, $\log_ax<0<\log_ay$. ◻

**Property 4.5**. *For every $x>0$, we have $\log_a\!\left(\dfrac1x\right)=-\log_ax$.*

*Proof.* Indeed, from $x\cdot\dfrac1x=1$ it follows that $\log_ax+\log_a\!\left(\dfrac1x\right)=\log_a1=0$, whence $\log_a\!\left(\dfrac1x\right)=-\log_ax$. ◻

**Property 4.6**. *For all $x,y\in\mathbb{R}^+$,
$$
\log_a\!\left(\frac xy\right)=\log_ax-\log_ay.
$$
*

*Proof.* Indeed, $\log_a\!\left(\dfrac xy\right)=\log_a\!\left(x\cdot\dfrac1y\right)=\log_ax-\log_ay$. ◻

**Property 4.7**. *For every $x\in\mathbb{R}^+$ and every rational number $r=\dfrac pq$, we have $\log_ax^r=r\log_ax$.*

*Proof.* First, note that $\log_a(xy)=\log_ax+\log_ay$ extends to the product of any number of factors. For example,
$$
\log_a(xyz)=\log_a((xy)z)=\log_a(xy)+\log_az=\log_ax+\log_ay+\log_az.
$$
And so on:
$$
\log_a(x_1x_2x_3\cdots x_n)=\log_ax_1+\log_ax_2+\log_ax_3+\cdots+\log_ax_n.
$$
In particular, if $n\in\mathbb{N}$ then
$$
\log_a(x^n)=\log_a(x\cdot x\cdots x)=\log_ax+\log_ax+\cdots+\log_ax=n\log_ax.
$$
Therefore, the property holds when $r=n$ is a natural number. For every $x\in\mathbb{R}^+$, we have $x^0=1$, so $\log_a(x^0)=\log_a1=0=0\cdot\log_ax$; that is, it also holds when $r=0$.

Now consider the case $r=-n$, $n\in\mathbb{N}$, that is, where $r$ is a negative integer. Then, for every $x>0$ we have $x^n\cdot x^{-n}=1$. Thus
$$
\log_a(x^n)+\log_a(x^{-n})=\log_a1=0,
$$
and hence
$$
\log_a(x^{-n})=-\log_a(x^n)=-n\log_ax.
$$
Finally, consider the general case, in which $r=\dfrac pq$, where $p\in\mathbb{Z}$ and $q\in\mathbb{N}$. For every $x\in\mathbb{R}^+$ we have $(x^r)^q=(x^{p/q})^q=x^p$. Thus
$$
q\cdot\log_a(x^r)=\log_a[(x^r)^q]=\log_a(x^p)=p\cdot\log_ax,
$$
by what has already been proved. From the equality $q\cdot\log_a(x^r)=p\cdot\log_ax$ it follows that $\log_a(x^r)=\left(\dfrac pq\right)\cdot\log_ax$, that is, $\log_a(x^r)=r\cdot\log_ax$. ◻

**Property 4.8**. *A logarithmic function $\log:\mathbb{R}^+\to\mathbb{R}$ is unbounded both above and below.*

*Proof.* First we prove that it is unbounded above. Let $a>1$. Suppose we are given a real number $\alpha$ and challenged to find a number $x\in\mathbb{R}^+$ such that $\log_ax>\alpha$. We proceed as follows: we take a natural number $n$ so large that $n>\dfrac{\alpha}{\log2}$. Since $\log2$ is positive (Property [4](#4-2-logarithms)), we have $n\cdot\log_a2>\alpha$. Using Property [4](#4-2-logarithms), we see that $n\cdot\log2=\log_a(2^n)$. Therefore, $\log_a(2^n)>\alpha$. Now we just choose $x=2^n$. We have $\log_ax>\alpha$. This shows that $\log$ is unbounded above.

To prove that $\log$ is also unbounded below, it suffices to recall that $\log_a\dfrac1x=-\log_ax$. Given any real number $\alpha$, as seen above, we can find $x\in\mathbb{R}^+$ such that $\log x>-\alpha$. Then, setting $y=\dfrac1x$, we have $\log_ay=-\log_ax<\alpha$. ◻

**Theorem 4.1**. *Given logarithmic functions $L,M:\mathbb{R}^+\to\mathbb{R}$, there is a constant $c>0$ such that $M(x)=c\cdot L(x)$ for all $x>0$.*

*Proof.* Suppose first that there is a number $a>1$ such that $L(a)=M(a)$. We will show that, in this case, $L(x)=M(x)$ for all $x>0$. Since $L(a)=M(a)$, we conclude that $L(a^r)=M(a^r)$ for every rational $r$, because $L(a^r)=r\cdot L(a)=r\cdot M(a)=M(a^r)$. Suppose, for contradiction, that there were some $b>0$ such that $L(b)\neq M(b)$. Without loss of generality, we take $L(b)<M(b)$. Choose a sufficiently large number $n$ such that
$$
n\cdot[M(b)-L(b)]>L(a).
$$
Then
$$
M(b)-L(b)>\frac{L(a)}{n}=L\!\left(a^{1/n}\right).
$$
For simplicity, write $c=L\!\left(a^{1/n}\right)$. The numbers $c,2c,3c,\dots$ divide the real line into adjacent intervals of length $c$. Since $c<M(b)-L(b)$, at least one of these numbers, say $m\cdot c$, lies in the interior of the interval $(L(b),M(b))$, that is, $L(b)<m\cdot c<M(b)$. Hence
$$
m\cdot c=m\cdot L\!\left(a^{1/n}\right)=L\!\left(a^{m/n}\right)=M\!\left(a^{m/n}\right).
$$
Then
$$
L(b)<L\!\left(a^{m/n}\right)=M\!\left(a^{m/n}\right)<M(b).
$$
Since $L(x)$ is increasing, the first inequality implies $b<a^{m/n}$. On the other hand, since $M$ is also increasing, the second inequality implies $a^{m/n}<b$. This contradiction shows that $b$ does not exist: we must have $M(x)=L(x)$ for all $x>0$.

The general case reduces to the particular case above. Given arbitrary logarithmic functions $L$ and $M$, consider the numbers $L(x_0)>0$ and $M(x_0)>0$ for some $x_0>1$. Let $c=\dfrac{M(x_0)}{L(x_0)}>0$. Consider the logarithmic function $N:\mathbb{R}^+\to\mathbb{R}$ defined by $N(x)=c\cdot L(x)$. Since $N(x_0)=c\cdot L(x_0)=\dfrac{M(x_0)}{L(x_0)}\cdot L(x_0)=M(x_0)$, it follows from what was proved above that $N(x)=M(x)$ for all $x>0$, that is, $M(x)=c\cdot L(x)$ for all $x>0$, as we wished to prove. ◻

**Theorem 4.2**. *Every logarithmic function is surjective, that is, given any real number $c$, there is always a (unique) positive real number $x$ such that $L(x)=c$.*

To verify the validity of the theorem above, we will use the following lemma.

**Lemma 4.1**. *Let $L:\mathbb{R}^+\to\mathbb{R}$ be a logarithmic function. Given any two real numbers $u<v$, there is $x>0$ such that $u<L(x)<v$.*

*Proof.* Fix a natural number $n$ greater than $\dfrac{L(2)}{v-u}$. Thus,
$$
n>\frac{L(2)}{v-u}\ \Rightarrow\ \frac{L(2)}{n}<v-u.
$$
Setting $c=\dfrac{L(2)}{n}$, the integer multiples
$$
m\cdot c=m\cdot\frac{L(2)}{n}=L\!\left(2^{m/n}\right),\quad m\in\mathbb{Z},
$$
split the real line $(\mathbb{R}^+)$ into adjacent intervals whose length $c=\dfrac{L(2)}{n}$ is less than the length $v-u$ of the interval $I=(u,v)$. Therefore, at least one of these multiples $m\cdot c=L\!\left(2^{m/n}\right)$ falls inside the interval $I=(u,v)$. Setting $x=2^{m/n}$, we have $u<L(x)<v$. ◻

Before proving the Theorem, recall that every real number $\alpha$ admits a decimal representation
$$
\alpha=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n\ldots=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2}+\cdots+\frac{\alpha_n}{10^n}+\cdots,
$$
where the integer part $\alpha_0$ is any integer and the decimal digits $\alpha_n$, $n\ge1$, can take the values $0,1,\dots,9$. For every $n\ge0$, we write
$$
\bar\alpha_n=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2}+\cdots+\frac{\alpha_n}{10^n}.
$$
We have $\bar\alpha_n\le\alpha$ and $\alpha-\bar\alpha_n<\dfrac1{10^n}$ for all $n\ge0$.

If a real number $x$ is less than $\alpha$, then there must be some $n\ge0$ such that $x<\bar\alpha_n$. Indeed, $x<\alpha$ means that $\alpha-x$ is a positive real number. Take $n$ so large that $\dfrac1{10^n}<\alpha-x$. Then
$$
\alpha-\bar\alpha_n<\frac1{10^n}<\alpha-x,
$$
so $\alpha-\bar\alpha_n<\alpha-x$. It follows that $x<\bar\alpha_n$.

*Proof of Theorem [4](#4-2-logarithms).* Given an arbitrary real number $b$, we must obtain a positive real number $\alpha$ such that $L(\alpha)=b$. We will obtain $\alpha$ by determining each of the digits in its decimal representation. To determine the integer part $\alpha_0$, recall that $L$ is an unbounded increasing function, so there must be integers $k$ such that $L(k)>b$. Let $\alpha_0+1$ be the smallest integer such that $L(\alpha_0+1)>b$. Then $L(\alpha_0)\le b<L(\alpha_0+1)$.

Next, consider the numbers
$$
\alpha_0,\ \alpha_0+\frac1{10},\ \alpha_0+\frac2{10},\ \dots,\ \alpha_0+\frac9{10},\ \alpha_0+1.
$$
Since $L(\alpha_0)\le b<L(\alpha_0+1)$, there must be two consecutive elements $\bar\alpha_1$ and $\bar\alpha_1+\frac1{10}$ in this sequence such that $L(\bar\alpha_1)\le b<L\!\left(\bar\alpha_1+\frac1{10}\right)$; that is, there must be an integer $\alpha_1$, $0\le\alpha_1\le9$, such that, setting
$$
\bar\alpha_1=\alpha_0+\frac{\alpha_1}{10},
$$
we have $L(\bar\alpha_1)\le b<L\!\left(\bar\alpha_1+\frac1{10}\right)$.

Similarly, considering the numbers
$$
\bar\alpha_1,\ \bar\alpha_1+\frac1{10^2},\ \bar\alpha_1+\frac2{10^2},\ \dots,\ \bar\alpha_1+\frac9{10^2},\ \bar\alpha_1+\frac1{10},
$$
we see that there is $\alpha_2$, $0\le\alpha_2\le9$, such that, setting
$$
\bar\alpha_2=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2},
$$
we have $L(\bar\alpha_2)\le b<L\!\left(\bar\alpha_2+\frac1{10^2}\right)$.

Continuing in the same way, we find the decimal representation of a real number
$$
\alpha=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n\ldots=\alpha_0+\frac{\alpha_1}{10}+\frac{\alpha_2}{10^2}+\cdots+\frac{\alpha_n}{10^n}+\cdots
$$
such that, setting $\bar\alpha_n=\alpha_0,\alpha_1\alpha_2\ldots\alpha_n$, we have
$$
L(\bar\alpha_n)\le b<L\!\left(\bar\alpha_n+\frac1{10^n}\right)
$$
for all $n\ge0$.

We claim that $L(\alpha)=b$. Indeed, if we had $L(\alpha)<b$, we would use Lemma [4](#4-2-logarithms) to obtain $x>0$ such that $L(\alpha)<L(x)<b$. Since $L$ is increasing, this would imply $\alpha<x$. Then, taking $n$ so large that $x-\alpha>\dfrac1{10^n}$, we would have $\alpha+\dfrac1{10^n}<x$, so
$$
\bar\alpha_n+\frac1{10^n}\le\alpha+\frac1{10^n}<x.
$$
Since $L$ is increasing, from $x>\bar\alpha_n+\dfrac1{10^n}$ it would follow that
$$
L(x)>L\!\left(\bar\alpha_n+\frac1{10^n}\right)>b,
$$
which is absurd, since $x$ was chosen so that $L(x)<b$.

Similarly, we cannot have $L(\alpha)>b$. Indeed, using the Lemma again, we would obtain $x>0$ such that $b<L(x)<L(\alpha)$. Since $L$ is increasing, from $L(x)<L(\alpha)$ we would conclude that $x<\alpha$. This would imply, however, that $x<\bar\alpha_n$ for some $n$. Then $L(x)<L(\bar\alpha_n)\le b$, contradicting the fact that $x$ was chosen to satisfy $b<L(x)$. ◻

**Corollary 4.1**. *Every logarithmic function $L:\mathbb{R}^+\to\mathbb{R}$ is a one-to-one correspondence (bijection) between $\mathbb{R}^+$ and $\mathbb{R}$.*

## 4.3 Exponentials

**Definition 4.2** (Exponential). A bijection $E:\mathbb{R}\to\mathbb{R}^+$ is called an *exponential function*, denoted by $E(x)=a^x$, when its inverse $L:\mathbb{R}^+\to\mathbb{R}$ is a logarithmic function, that is,
$$
L(x)=y=\log_ax\ \Leftrightarrow\ a^y=x.
$$
Let $a$ be a positive real number different from $1$. The bijection $E:\mathbb{R}\to\mathbb{R}^+$, with $E(x)=a^x$, is called the *exponential function with base $a$*.

For all $x,y\in\mathbb{R}$, the exponential function has the following properties:

**Property 4.9**. *$E(x+y)=E(x)\cdot E(y)$.*

*Indeed, $E(x+y)=a^{x+y}=a^x\cdot a^y=E(x)\cdot E(y)$.*

**Property 4.10**. *If $E(x_0)=0$ for some $x_0\in\mathbb{R}$, then $E$ is identically zero.*

*Indeed, if there is some $x_0\in\mathbb{R}$ such that $E(x_0)=0$, then for every $x\in\mathbb{R}$ we have
$$
E(x)=E\big(x_0+(x-x_0)\big)=E(x_0)\cdot E(x-x_0)=0\cdot E(x-x_0)=0,
$$
so $E$ is identically zero. Moreover, the function is always positive, $E(x)>0$ for all $x\in\mathbb{R}$, since
$$
E(x)=E\!\left(\frac x2+\frac x2\right)=E\!\left(\frac x2\right)\cdot E\!\left(\frac x2\right)=\left[E\!\left(\frac x2\right)\right]^2>0.
$$
*

**Property 4.11**. *$E(1)=a$.*

*Indeed, $E(1)=x\Leftrightarrow\log_ax=1\Leftrightarrow x=a$. Hence, $E(1)=a$.*

**Property 4.12**. *$x<y\Leftrightarrow a^x<a^y$ when $a>1$, and $x<y\Leftrightarrow a^x>a^y$ when $0<a<1$.*

*This property says that the exponential function is increasing for $a>1$ and decreasing when $0<a<1$.*

It follows that there is only one way to define the value of $E(x)=a^x$ when $x$ is irrational. Assuming $a>1$, then $a^x$ has the following property:
$$
r<x<s,\ \text{with }r,s\in\mathbb{Q}\ \Rightarrow\ a^r<a^x<a^s.
$$
There cannot be two different real numbers, say $\alpha<\beta$, with the property above. If such $\alpha$ and $\beta$ existed, we would have
$$
r<x<s,\ r,s\in\mathbb{Q}\ \Rightarrow\ a^r<\alpha<\beta<a^s
$$
and then the interval $[\alpha,\beta]$ would contain no power of $a$ with a rational exponent, which is absurd.

Therefore, when $x$ is irrational, $a^x$ is the only real number whose lower approximations are the powers $a^r$, $r<x$, and whose upper approximations are the powers $a^s$, $x<s$.

**Property 4.13**. *The function $E:\mathbb{R}\to\mathbb{R}^{+*}$, $E(x)=a^x$, $a\neq1$, is unbounded above.*

*If $a>1$, then $a^x$ grows without bound for $x>0$, that is, $\displaystyle\lim_{x\to\infty}a^x=+\infty$. And if $0<a<1$, $a^x$ becomes arbitrarily large for $x<0$, that is, $\displaystyle\lim_{x\to-\infty}a^x=+\infty$.*

**Property 4.14**. *The exponential function is continuous.*

*This means that, given $x_0\in\mathbb{R}$, the difference $|a^x-a^{x_0}|$ can be made as small as desired, provided $x$ is taken sufficiently close to $x_0$, that is, $\displaystyle\lim_{x\to x_0}a^x=a^{x_0}$.*

*Suppose $a>1$ and $h=x-x_0>0$. Given an arbitrary $\varepsilon>0$, we will show that, by taking $h$ small, we have $a^h<1+\varepsilon$. Let $n\in\mathbb{N}$ be such that $n>\dfrac{a-1}{\varepsilon}$; then $n\varepsilon>a-1$, so $a<1+n\varepsilon$.*

**Bernoulli’s Inequality*[^1]: if $n\in\mathbb{N}$ and $x\ge-1$, then $(1+x)^n\ge1+nx$. By this inequality, we have $(1+\varepsilon)^n>1+n\varepsilon$, so $a<(1+\varepsilon)^n$ and $\dfrac1{a^n}<1+\varepsilon$ (taking $h=\frac1n$).*

*Now, with $x_0\in\mathbb{R}$ fixed and $h=x-x_0$, we have
$$
a^x-a^{x_0}=a^{x_0+h}-a^{x_0}=a^{x_0}(a^h-1).
$$
As $x$ approaches $x_0$, $h$ tends to zero, $a^h$ tends to $1$, and $a^h-1$ tends to zero, so $\displaystyle\lim_{x\to x_0}(a^x-a^{x_0})=0$, that is, $\displaystyle\lim_{x\to x_0}a^x=a^{x_0}$.*

**Property 4.15**. *The function $E:\mathbb{R}\to\mathbb{R}^{+*}$, $E(x)=a^x$, $a\neq1$, is surjective.*

*This statement means that for every real number $b>0$ there is some $x\in\mathbb{R}$ such that $a^x=b$.*

*Assuming $a>1$ and $n\in\mathbb{N}$, we choose a power $a^{r_n}$, with $r_n$, in the interval $\left(b-\frac1n,b+\frac1n\right)$ so that $\left|b-a^{r_n}\right|<\dfrac1n$. Therefore, $\displaystyle\lim a^{r_n}=b$. Thus, we choose the exponents $r_n$ successively, such that
$$
a^{r_1}<a^{r_2}<\cdots<a^{r_n}<\cdots<b.
$$
Thus, $(r_n)$ is an increasing sequence bounded above by $s$. Hence, the $r_n$ are lower approximations of a real number $x$ such that $\displaystyle\lim r_n=x$. Since the exponential function is continuous, we then have
$$
a^x=\lim a^{r_n}=b,
$$
as we wished to prove.*

We see, therefore, that for every positive real number $a$ different from $1$, the exponential function $E:\mathbb{R}\to\mathbb{R}^+$, given by $E(x)=a^x$, is a one-to-one correspondence between $\mathbb{R}$ and $\mathbb{R}^+$, increasing if $a>1$ and decreasing if $0<a<1$, with the property of turning sums into products, that is, $E(x+y)=E(x)\cdot E(y)$.

[^1]: *This inequality is proved in Theorem [5](book:chapter-05#compound-capitalization-compound-interest).*
