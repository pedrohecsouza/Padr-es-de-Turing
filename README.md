Padrões de Turing: Simulação de Reação-Difusão

Um simulador de Padrões de Turing aplicando o método de solução de EDPs com derivada centrada. Este projeto é uma simulação de **Reação-Difusão** em Python, estendendo o modelo de Haldane para um sistema de **três espécies** (Substrato, Produto e Inibidor).

Este projeto foi desenvolvido como aplicação prática dos conceitos adquiridos na disciplina **EQ220 - Métodos Numéricos Aplicados a Problemas de Engenharia Química**, ofertada pela Faculdade de Engenharia Química (FEQ/Unicamp).

O simulador demonstra a consolidação dos seguintes objetivos de aprendizagem da ementa:

* **Aplicação de Métodos Numéricos (Obj. i):** Utilização do **Método de Diferenças Finitas (MDF)** para discretização espacial de Equações Diferenciais Parciais (EDPs), conforme o tópico 7.1 do conteúdo programático.
* **Desenvolvimento de Códigos Computacionais (Obj. ii):** Implementação de algoritmos numéricos em linguagem Python, traduzindo a teoria matemática (Laplaciano discreto e Integração de Euler) em soluções de engenharia.



##  Modelo

O sistema evolui três campos escalares no tempo:
1.  **$U$ (Substrato):** 
2.  **$V$ (Produto):** 
3.  **$W$ (Inibidor):** Uma espécie produzida por $V$ que suprime a reação localmente.

### As Equações Diferenciais

$$
\frac{\partial U}{\partial t} = D_u \nabla^2 U - R + f(1 - U)
$$

$$
\frac{\partial V}{\partial t} = D_v \nabla^2 V + R - (f + k)V
$$

$$
\frac{\partial W}{\partial t} = D_w \nabla^2 W + \beta V - kW
$$

Onde o termo de reação **$R$** inclui o fator de inibição não-linear:

$$
R = U V^2 \left( \frac{1}{1 + \alpha W} \right)
$$



##  Parâmetros da Simulação

| Parâmetro | Símbolo | Valor | Descrição |
| :--- | :---: | :--- | :--- |
| **Feed Rate** | $f$ | `0.029` | Taxa de alimentação do substrato $U$. |
| **Kill Rate** | $k$ | `0.057` | Taxa de decaimento natural. |
| **Difusão U** | $D_u$ | `0.16` | Difusão rápida do substrato. |
| **Difusão V** | $D_v$ | `0.08` | Difusão média do Produto. |
| **Difusão W** | $D_w$ | `0.04` | Difusão lenta do inibidor. |
| **Força de Inibição** | $\alpha$ | `0.15` | O quão forte $W$ suprime a reação. |
| **Produção Inibidor** | $\beta$ | `0.12` | O quanto de $W$ é gerado pela presença de $V$. |
## Exemplo 
![Exemplo|50](demo.gif)

##  Como Executar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/turing-patterns-3species.git](https://github.com/seu-usuario/turing-patterns-3species.git)
   cd turing-patterns-3species