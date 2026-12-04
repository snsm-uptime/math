## 5. ¿Los árboles solo clasifican?

**En el notebook 410.2.** "A alto nivel, los árboles de decisión clasifican, la regresión predice un número."

**En el apunte.** Random Forest predice "la clase (o valor, en regresión)", y agrega con la media en regresión.

**Resolución en el resumen.** Los árboles también hacen regresión (`DecisionTreeRegressor`, `RandomForestRegressor`): cada hoja predice la media de sus observaciones. El tema los estudia sobre todo para clasificar, y así lo presenta el resumen.
