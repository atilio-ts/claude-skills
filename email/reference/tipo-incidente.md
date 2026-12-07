# Incidente

Para informar algo que falla o se comporta mal y pedir la acción que lo corta.

## Estructura

1. Qué notamos y dónde, en una o dos oraciones. Cómo lo vimos, a lo sumo en una cláusula. Lo que no sabemos, con "parecen" y "no sabemos cómo...".
2. La causa mecánica: qué hace el sistema, cada cuánto, y por qué no se resuelve solo. Si no hay impacto en lo principal, una cláusula al final de este párrafo.
3. El impacto real, cuantificado: recursos ocupados, procesos que pueden quedar frenados y hasta cuánto. Si ya pasó, cuándo.
4. "Como primera medida, les solicitamos..." la acción concreta, a quién, y qué se logra con ella. Pasos posteriores si los hay. Oferta de llamada para guiar.
5. "Para evitar que esto se repita, ya estamos trabajando en..." con viñetas de los cambios.
6. Cierre, firma y "Datos de referencia".

## Ejemplo (ficticio)

```
Asunto: Conciliación – Archivos duplicados en la carpeta de entrada
Buenas tardes,
Durante la verificación del cierre del 12/3 notamos que en la carpeta de entrada del servicio de conciliación, el proceso que cruza los pagos del día con el banco, había cuatro archivos repetidos con otro nombre. Por su contenido, parecen copias de los archivos del 11/3, pero no sabemos cómo llegaron a esa carpeta.
Cada 15 minutos el servicio de conciliación toma los archivos de la carpeta y los descarta porque ya fueron procesados, así que no hay impacto en los saldos. El problema es que no logra moverlos al histórico porque el nombre supera el largo permitido, y el ciclo se repite todo el día.
Esto mantiene ocupado al servidor de transferencias con ejecuciones innecesarias. Además, mientras el servicio reintenta, el resto de los archivos del día pueden demorar hasta 20 minutos, porque se procesan de a uno.
Como primera medida, les solicitamos retirar los cuatro archivos de la carpeta de entrada. Con eso el ciclo se detiene sin cambios en el sistema. En caso de ser necesario, podemos coordinar una llamada para guiarlos en los pasos.
Para evitar que esto se repita, ya estamos trabajando en cambios para que el servicio:
- Solo tome archivos con el formato de nombre que genera el banco.
- Mueva al histórico archivos con nombres largos y verifique que ya no estén en la carpeta.
Quedo a disposición ante cualquier consulta. Saludos,
<Nombre>
Datos de referencia
Carpeta: /entrada/banco
Archivos:
- pagos_110325_copia1.txt
- pagos_110325_copia2.txt
```
