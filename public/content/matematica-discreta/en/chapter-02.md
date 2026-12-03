# Fundamentals of Ratio, Proportion, and Percentage

## 2.1 Historical Background

Historical accounts indicate that percentage calculations emerged around the 1st century BCE, in the city of Rome. During this period, the Roman emperor decreed numerous taxes to be levied according to the goods traded. One of the taxes created by the Roman rulers was called *centesima rerum venalium*, and it required merchants to pay one hundredth on the sale of goods at the market. At that time, the slave trade was intense, and a tax of $1/25$ (one twenty-fifth) was charged on those sales. The calculations did not use the percent symbol; they were carried out simply, using fractions with denominator one hundred. For example, to levy a tax of $6/100$ on a sale, they charged six hundredths of the price of the product, that is, they divided the price into one hundred equal parts and took six of them, which is essentially what is done today without calculators.

So as not to dwell on this too long, we merely note that the “false position” technique, known in several ancient cultures, is an application of proportionality. We will, however, turn our attention to two aspects of Greek mathematics concerning the theory of ratios and proportions. The first aspect we wish to comment on is that the concept of “function”, which was developed only from the 18th century onward, is not found in it. In the absence of that concept, proportionality was the primary tool for setting up equations. This is a feature of mathematics — especially applied mathematics — that would persist through the Middle Ages and the Renaissance. The second aspect is the fact that the notion of ratio is present in the very Greek concept of number (*arithmós*), since a number was conceived as a collection of units. This has several consequences. Since, for example, the unit has no parts, it cannot be divided, and so the concept of a fraction makes no sense. Thus, in theoretical mathematics, ratios played the role of fractions and, in practical mathematics, the concept of ratio was made concrete through measurement systems, because in that context there is apparently no problem with the existence of submultiples or with the choice of smaller units.

## 2.2 Ratio

**Definition 2.1** (Ratio). Let $a$ and $b$ be quantities, with $b\neq 0$, such that the quotient $\dfrac{a}{b}$ represents a relation of $a$ to $b$, which we call a *ratio*.

**Example 2.1**. Average speed is generally a quantity obtained as the ratio between a distance traveled and the time spent traveling it:
$$
\text{Average speed}=\frac{\text{distance traveled}}{\text{travel time}}.
$$
Suppose a car traveled $150$ km in $2$ hours. The average speed of the car on this trip is calculated from the ratio:
$$
V_m=\frac{150}{2}=75\ \text{km/h}.
$$
This means that in $1$ hour the car traveled $75$ km.

**Example 2.2**. Scale is the comparison between a length observed in a drawing (a map, for example) and the corresponding actual length, both in the same unit of measurement:
$$
\text{Scale}=\frac{\text{drawing length}}{\text{actual length}}.
$$
On a map, a length of $5$ m is represented by $2{,}5$ cm. What scale was used to make this map?

Since $5\text{ m}=500\text{ cm}$,
$$
\text{Scale}=\frac{2{,}5}{500}=\frac{1}{200},
$$
or a scale of $1:200$, as is more common in drawings and maps. This means that each $1$ cm measured on the drawing equals $200$ cm in actual size.

## 2.3 Proportion

**Definition 2.2**. Consider the sequences
$$
(x_1,x_2,\dots,x_n)\quad\text{and}\quad(y_1,y_2,\dots,y_n).
$$
Saying that the numbers $y_1,y_2,\dots,y_n$ are *proportional* to the numbers $x_1,x_2,\dots,x_n$ is equivalent to stating that there is a number $k$ (the *constant of proportionality*) such that $y_1=kx_1,\ y_2=kx_2,\ y_3=kx_3,\ \dots,\ y_n=kx_n.$

**Property 2.1**. *Let $x\propto y$ be a proportionality. If $x_1\propto y_1,\ x_2\propto y_2,\ \dots,\ x_n\propto y_n$, then $x_1+x_2+\dots+x_n\propto y_1+y_2+\dots+y_n.$*

Indeed, given $y_1=kx_1,\ y_2=kx_2,\ \dots,\ y_n=kx_n$, it follows that $y_1+y_2+\dots+y_n=k(x_1+x_2+\dots+x_n).$

In other words, if
$$
\frac{y_1}{x_1}=\frac{y_2}{x_2}=\frac{y_3}{x_3}=\cdots=\frac{y_n}{x_n}
$$
then
$$
\frac{y_1+y_2+\cdots+y_n}{x_1+x_2+\cdots+x_n}=\frac{y_1}{x_1}=\frac{y_2}{x_2}=\cdots=\frac{y_n}{x_n}.
$$

**Example 2.3**. A Brazilian tourist feels ill during a trip to New York. While examining the tourist at a local hospital, the nurse says that the patient’s current temperature is $101$, but that there is no need to worry, since it has already dropped by $5$. After the initial scare, the tourist realized that the temperature had been measured on the Fahrenheit scale. Given that $0^\circ\text{C}=32^\circ\text{F}$ and $100^\circ\text{C}=212^\circ\text{F}$, what was the tourist’s previous temperature, and what is the current one, in degrees Celsius?

*Solution.* Previous: $101+5=106^\circ\text{F}$.
$$
\frac{x-0}{100-0}=\frac{106-32}{212-32}\ \Rightarrow\ x=\frac{74}{180}\cdot 100\approx 41{,}1^\circ\text{C}.
$$
Current: $101^\circ\text{F}$.
$$
\frac{x-0}{100-0}=\frac{101-32}{212-32}\ \Rightarrow\ x=\frac{69}{180}\cdot100\approx 38{,}3^\circ\text{C}.
$$

**Example 2.4**. In passenger rail transport, Asia and Europe have the most advanced rail networks with the fastest vehicles. Japan pioneered the bullet train with the Shinkansen 0 Series, put into service in 1964. Considered a symbol of Japan’s postwar rebirth, the model remained in operation for 40 years without recording any accidents. Since then, this technology has been gaining ground, and today it is one of the most sophisticated means of transportation and a source of pride for many countries around the world.

**China** — The CRH380 train, in its different versions, can reach speeds of up to 450 km/h on its four routes through cities such as Beijing, Shanghai, Nanjing, and Guangzhou.

**Germany** — The InterCity Express line (ICE3) runs between Frankfurt and Cologne, in the Rhine Valley, and between Munich and Nuremberg, in Bavaria, with nine lines reaching speeds of up to 320 km/h.

The CRH380 train, moving at an average speed of $410$ km/h, covers a certain route in $3$ hours. How long would the ICE3 train take to cover the same route at an average speed of $300$ km/h?

*Solution.* Since $V_m=\dfrac{S}{T}$: for the CRH380 train, $410=\dfrac{S_1}{3}$; for the ICE3 train, $300=\dfrac{S_2}{T}$; and since $S_1=S_2$, then
$$
300\cdot T=410\cdot 3\ \Rightarrow\ T=\frac{1230}{300}.
$$
That is, $T=4{,}1$ h, or $T=4$ h $6$ min.

## 2.4 Percentage

Notice, in store flyers and in the media (newspapers, radio, the internet, etc.), how often the symbol % (percent) appears. It is a widely used form of expression.

**Definition 2.3** (Percentage). It indicates the percentage that $a$ represents of $b$, and we denote it by $x\%$ ($x$ percent). Thus, $a=b\cdot x$ indicates that the percentage measure of $a$ relative to $b$ is $x\%$.

Historically, the expression *per cento* appears in the main arithmetic works of 15th-century Italian authors. The symbol % arose as an abbreviation of the word *cento* used in commercial transactions.

**Example 2.5**. To indicate a rate of $10$ percent, we write $10\%$, which means that out of every $100$ units of something we take $10$ units. For example, $10\%$ of $90$ can be computed as the product of $10\%$ and $90$, that is:
$$
10\%\cdot 90=\frac{10}{100}\cdot 90=\frac{900}{100}=9.
$$
Simple cases such as this one can be solved “in your head” (mental arithmetic). Imagine that the $90$ above is actually the bill for a family dinner, to which we will add the waiter’s service charge of $10\%$ on the total consumption. We just divide the bill by $10$, obtaining $9$, or rather $9{,}00$ reais, and add this result to the total consumed: $R\textdollar{}\,9{,}00+R\textdollar{}\,90{,}00=R\textdollar{}\,99{,}00$.

In general, to indicate a rate of $M$ percent we write $M\%$, and to calculate $M\%$ of a number $N$ we compute the product:
$$
\text{Product}=M\%\cdot N=\left(\frac{M}{100}\right)\cdot N.
$$

**Example 2.6**. A *smartphone* is sold in at most three equal monthly installments, for a total of $R\textdollar{}\,1050{,}00$. If bought with an upfront cash payment, the store sells it for $R\textdollar{}\,924{,}00$. How can we calculate the percentage discount on the *smartphone* for a cash purchase?

*Solution.* Dividing $\dfrac{924{,}00}{1050{,}00}$ gives $0{,}88$, or $\dfrac{88}{100}=88\%$; that is, the cash price carries a $12\%$ discount.

**Example 2.7**. The price of a product was raised by $12\%$, increasing to $R\textdollar{}\,94{,}08$. What was the price of the product before the increase?

*Solution.* Let $p$ be the price before the increase. Then:
$$
\begin{aligned}
p+12\%\cdot p&=94{,}08\\
p+\frac{12}{100}\cdot p&=94{,}08\\
p+0{,}12\cdot p&=94{,}08\\
1{,}12\cdot p&=94{,}08\\
p&=\frac{94{,}08}{1{,}12}=84.
\end{aligned}
$$
Therefore, the price of the product before the increase was $R\textdollar{}\,84{,}00$.

### 2.4.1 Percentage Change or Growth Rate

**Definition 2.4**. Consider a quantity that takes the value $V_0$ at date $0$ and the value $V_t$ at a future date $t$. We call the *percentage change* of this quantity between dates $0$ and $t$, denoted by $j$, the number given by
$$

j=\frac{V_t-V_0}{V_0},\tag{2.1}
$$
that is, the percentage change, or growth rate, is the ratio of the increase in the quantity to its initial value.

**Example 2.8**. The price of a product was raised by $12\%$, increasing to $R\textdollar{}\,94{,}08$. What was the price of the product before the increase?

*Solution.* Let $V_0$ be the price before and $V_t$ the price after the increase. We have $j=12\%=\dfrac{12}{100}=0{,}12$ and $V_t=94{,}08$. Then
$$
\begin{aligned}
0{,}12&=\frac{94{,}08-V_0}{V_0}\\
0{,}12\cdot V_0&=94{,}08-V_0\\
0{,}12\cdot V_0+V_0&=94{,}08\\
1{,}12\cdot V_0&=94{,}08\\
V_0&=\frac{94{,}08}{1{,}12}=84.
\end{aligned}
$$
Therefore, the price of the product before the increase was $R\textdollar{}\,84{,}00$.
