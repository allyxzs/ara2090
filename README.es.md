# ARA 2090 · Cuaderno de Mascota Robot

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![Demostración de la base de la mascota robot ARA 2090](assets/demo.gif)

<img src="assets/logo.svg" alt="Logo ARA 2090" width="96" align="left">

**Una base de carga para mascotas robot en terapia y en casa — registra
sesiones, cambio de calma, coste de cuidado y los límites que mantienen
real el contacto real.**

ARA 2090 es un cuaderno para mascotas robot (foca, gato, perro, pájaro,
dinosaurio) en terapia, hogar, escuela y entornos de cuidado. En cada
registro anotas sesiones por semana, minutos por sesión, implicación,
estrés antes/después, minutos de mantenimiento, coste mensual, contacto
real con animal/personas mantenido, contexto de alergia, si la mascota
se cree viva y si graba datos. Devuelve nota de beneficio, coste de
cuidado, riesgo de límites, nota de idoneidad, veredicto (mantener /
ajustar / reconsiderar), alertas y notas. Todo corre en tu máquina: sin
cuenta, sin telemetría, sin red externa, cero dependencias (solo la
biblioteca estándar de Python 3).

<br clear="left">

![Página de la base de la mascota robot con registros](assets/print.png)

## Qué hace

- **Nota de beneficio (0–100)** — implicación (50 pts), ganancia de calma
  del estrés antes/después (30) y sesiones regulares hasta 7/semana (20);
  un aumento de estrés resta hasta 20.
- **Coste de cuidado (0–100)** — mantenimiento hasta 180 min/semana (40),
  coste hasta 300/mes (35) y tiempo de sesión hasta 600 min/semana (25).
- **Riesgo de límites (0–100)** — contacto real escaso por debajo de
  3 h/semana (30), creído vivo (25), graba datos (25) y sin ganancia de
  calma (20).
- **Alertas y notas** — sin ganancia de calma, sustituyendo contacto
  real, creído vivo, graba datos, mantenimiento alto, coste alto; más
  notas positivas como apto para alérgicos, fuerte ganancia de calma y
  supervisado en terapia.
- **Página trilingüe de la base** — interfaz completa en inglés (por
  defecto), portugués y español, con selector EN/PT/ES visible y
  preferencia guardada en `localStorage`. Arco de carga cian, mascota
  dormida y barras de batería; haz clic en un registro para ver barras,
  alertas y notas.

## Demo (datos ficticios, 2026-12-18)

```text
$ ./bin/ara2090 demo
ARA 2090 — Robot Pet Notebook (demo, 2026-12-18)
- P2 Allergy-Safe Cat at Home     suitability  73.3 keep        benefit 61.0 burden 21.0 limit-risk 0.0 calm +2.0
- P1 Harbor Seal at the Clinic    suitability  69.7 adjust      benefit 57.6 burden 27.8 limit-risk 0.0 calm +3.0
- P5 Always-Recording Bird        suitability  30.1 reconsider  benefit 46.0 burden 88.7 limit-risk 90.0 calm -1.0
6 entries · mean suitability 59.6 · mean calm gain +1.5 · 1240 min/week · cost 720/month · best: Allergy-Safe Cat at Home
```

![Gráfico de idoneidad frente a coste de cuidado](assets/grafico.svg)

## Cómo ejecutar

Requiere Python 3.10+. Sin instalación.

```sh
./bin/ara2090 demo                        # demo sin conexión
./bin/ara2090 demo --json                 # demo en JSON
./bin/ara2090 demo --lang es              # título de la demo en español
./bin/ara2090 notebook exemplo/pets.json  # tus registros
./bin/ara2090 grafico assets/grafico.svg  # regenerar el gráfico
./bin/ara2090 serve                       # http://127.0.0.1:20900/
./bin/ara2090 --version
make check                                # pruebas + diff del gráfico + demo + ejemplo
```

El JSON de entrada es una lista de registros o `{"entries":[...]}`; mira
`exemplo/pets.json` para campos y rangos exactos.

## API (solo local, 127.0.0.1:20900)

- `GET /api/health` → `{"ok":true,"agente":"ara2090","porta":20900}`
- `GET /api/demo` → el cuaderno de la demo en JSON
- `POST /api/notebook` con `{"entries":[...]}` → análisis completo en JSON

## Pruebas

```sh
python3 -m unittest discover -s tests -v
```

Las pruebas de i18n verifican que los diccionarios EN/PT/ES comparten
exactamente las mismas claves, que el HTML servido incrusta los tres con
selector, inglés por defecto y preferencia en `localStorage`, y que los
tres README existen y se enlazan.

## Privacidad

Local y privado por diseño: el servidor escucha solo en
`127.0.0.1:20900`, sin CDN, sin telemetría y sin llamadas de red externa;
los datos de tu cuaderno nunca salen de la máquina. Si una mascota robot
graba datos, ese comportamiento es de la mascota para auditar: este
cuaderno solo señala lo que declaraste.

## Límites honestos

Es un cuaderno sobre números que registras. No observa nada por sí mismo
y **no** hace ninguna afirmación terapéutica: no sustituye el cuidado
profesional, un animal real, la compañía humana ni las indicaciones de
seguridad del fabricante. La calma y la implicación son observaciones
subjetivas, y una buena nota de idoneidad no es evidencia de que una
mascota robot funcione para una persona: eso exige una evaluación
adecuada con el equipo de cuidado.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
