## Python de referencia

Fragmentos del notebook del curso. Son referencia para leer el código; no forman parte de la explicación matemática.

**[[resumen/glosario/31-distribucion-binomial|Binomial]].** Simula 1000 muestras y compara con la función de masa teórica:

```python
binomial_data = np.random.binomial(n_binomial, p_binomial, sample_size)
ks = np.arange(0, n_binomial + 1)
binom.pmf(ks, n_binomial, p_binomial)  # P(X = k) teórica
```

- `np.random.binomial(n, p, size)` genera `size` conteos de éxitos en `n` ensayos con probabilidad `p`.
- `binom.pmf(k, n, p)` de SciPy calcula $P(X = k)$, la función de masa teórica.

**Relación [[resumen/glosario/31-distribucion-binomial|binomial]]–[[resumen/glosario/33-distribucion-de-poisson|Poisson]].** Con $n$ grande y $p$ pequeño, $\operatorname{Bin}(n, p) \approx \operatorname{Poisson}(np)$:

```python
binom.pmf(ks2, n_big, p_small)       # Binomial(100, 0.04)
poisson.pmf(ks2, n_big * p_small)    # Poisson(4)
```

Ambas curvas son casi iguales. Esta aproximación explica por qué los [[resumen/glosario/09-evento|eventos]] raros se modelan con [[resumen/glosario/33-distribucion-de-poisson|Poisson]].

**[[resumen/glosario/32-distribucion-normal|Normal]].** Simula y dibuja la densidad teórica:

```python
normal_data = np.random.normal(mu_normal, sigma_normal, sample_size)
norm.pdf(xs_n, mu_normal, sigma_normal)  # densidad N(0, 1)
```

- `np.random.normal(mu, sigma, size)` genera valores con [[resumen/glosario/05-esperanza|esperanza]] `mu` y desviación `sigma`.
- `norm.pdf(x, mu, sigma)` evalúa la densidad teórica en cada `x`.

**[[resumen/glosario/33-distribucion-de-poisson|Poisson]].** Simula conteos con tasa $\lambda$:

```python
poisson_data = np.random.poisson(lambda_poisson, sample_size)
```

`np.random.poisson(lam, size)` genera conteos cuya media y [[resumen/glosario/06-varianza|varianza]] son `lam`.

**[[resumen/glosario/34-distribucion-uniforme-continua|Uniforme continua]].** Valores con densidad constante entre `a` y `b`:

```python
unif_continua_data = np.random.uniform(a_unif_c, b_unif_c, sample_size)
```

`np.random.uniform(a, b, size)` toma valores con la misma densidad en `[a, b]`.

**[[resumen/glosario/35-distribucion-uniforme-discreta|Uniforme discreta]].** Enteros entre `a` y `b`, ambos incluidos:

```python
unif_discreta_data = np.random.randint(a_unif_d, b_unif_d + 1, sample_size)
```

`randint` excluye el extremo superior, por eso se suma 1 a `b`.

**[[resumen/glosario/36-distribucion-exponencial|Exponencial]].** Tiempos de espera con tasa $\lambda$:

```python
exponencial_data = np.random.exponential(1 / lambda_exp, sample_size)
expon.pdf(xs_e, scale=1 / lambda_exp)  # densidad teórica
```

NumPy recibe la **escala**, que es $1/\lambda$, no la tasa. Por eso el código escribe `1 / lambda_exp`. `expon.pdf` usa el mismo parámetro `scale`.
