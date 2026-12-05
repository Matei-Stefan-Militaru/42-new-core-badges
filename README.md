<div align="center">

<img src="badges/push_swap_bonus.svg" height="120"/>
<img src="badges/a-maze-ing_bonus.svg" height="120"/>
<img src="badges/fly-in_bonus.svg" height="120"/>
<img src="badges/call-me-maybe_bonus.svg" height="120"/>

# 42 New Core Badges

Insignias hexagonales en SVG para los proyectos del **nuevo Common Core de 42**: C, Python, redes y las piscinas.

Cada insignia tiene una versión **normal** y otra **con bonus** ⭐.

</div>

---

## 🚀 Uso

Copia la URL de la insignia que quieras en tu README:

```html
<img src="https://raw.githubusercontent.com/Matei-Stefan-Militaru/42-new-core-badges/main/badges/push_swap_bonus.svg" alt="push_swap" height="100"/>
```

o en Markdown:

```markdown
![push_swap](https://raw.githubusercontent.com/Matei-Stefan-Militaru/42-new-core-badges/main/badges/push_swap_bonus.svg)
```

Nombres de archivo: `badges/<proyecto>.svg` (normal) y `badges/<proyecto>_bonus.svg` (con bonus).

---

## 🏊 Piscinas

| Proyecto | Normal | Con bonus |
|---|:---:|:---:|
| `piscina-c` | <img src="badges/piscina-c.svg" height="90"/> | <img src="badges/piscina-c_bonus.svg" height="90"/> |
| `piscina-ciber` | <img src="badges/piscina-ciber.svg" height="90"/> | <img src="badges/piscina-ciber_bonus.svg" height="90"/> |
| `piscina-python` | <img src="badges/piscina-python.svg" height="90"/> | <img src="badges/piscina-python_bonus.svg" height="90"/> |

## 🧱 Proyectos en C

| Proyecto | Normal | Con bonus |
|---|:---:|:---:|
| `libft` | <img src="badges/libft.svg" height="90"/> | <img src="badges/libft_bonus.svg" height="90"/> |
| `reloaded` | <img src="badges/reloaded.svg" height="90"/> | <img src="badges/reloaded_bonus.svg" height="90"/> |
| `get_next_line` | <img src="badges/get_next_line.svg" height="90"/> | <img src="badges/get_next_line_bonus.svg" height="90"/> |
| `ft_printf` | <img src="badges/ft_printf.svg" height="90"/> | <img src="badges/ft_printf_bonus.svg" height="90"/> |
| `push_swap` | <img src="badges/push_swap.svg" height="90"/> | <img src="badges/push_swap_bonus.svg" height="90"/> |
| `born2beroot` | <img src="badges/born2beroot.svg" height="90"/> | <img src="badges/born2beroot_bonus.svg" height="90"/> |
| `codexion` | <img src="badges/codexion.svg" height="90"/> | <img src="badges/codexion_bonus.svg" height="90"/> |

## 🐍 Proyectos en Python

| Proyecto | Normal | Con bonus |
|---|:---:|:---:|
| `a-maze-ing` | <img src="badges/a-maze-ing.svg" height="90"/> | <img src="badges/a-maze-ing_bonus.svg" height="90"/> |
| `fly-in` | <img src="badges/fly-in.svg" height="90"/> | <img src="badges/fly-in_bonus.svg" height="90"/> |
| `call-me-maybe` | <img src="badges/call-me-maybe.svg" height="90"/> | <img src="badges/call-me-maybe_bonus.svg" height="90"/> |
| `pac-man` | <img src="badges/pac-man.svg" height="90"/> | <img src="badges/pac-man_bonus.svg" height="90"/> |

## 🌐 Redes

| Proyecto | Normal | Con bonus |
|---|:---:|:---:|
| `netpractice` | <img src="badges/netpractice.svg" height="90"/> | <img src="badges/netpractice_bonus.svg" height="90"/> |

## 📦 Módulos de la piscina de Python

| Proyecto | Normal | Con bonus |
|---|:---:|:---:|
| `python-modules` *(00–10 en una)* | <img src="badges/python-modules.svg" height="90"/> | <img src="badges/python-modules_bonus.svg" height="90"/> |
| `python-00` | <img src="badges/python-00.svg" height="90"/> | <img src="badges/python-00_bonus.svg" height="90"/> |
| `python-01` | <img src="badges/python-01.svg" height="90"/> | <img src="badges/python-01_bonus.svg" height="90"/> |
| `python-02` | <img src="badges/python-02.svg" height="90"/> | <img src="badges/python-02_bonus.svg" height="90"/> |
| `python-03` | <img src="badges/python-03.svg" height="90"/> | <img src="badges/python-03_bonus.svg" height="90"/> |
| `python-04` | <img src="badges/python-04.svg" height="90"/> | <img src="badges/python-04_bonus.svg" height="90"/> |
| `python-05` | <img src="badges/python-05.svg" height="90"/> | <img src="badges/python-05_bonus.svg" height="90"/> |
| `python-06` | <img src="badges/python-06.svg" height="90"/> | <img src="badges/python-06_bonus.svg" height="90"/> |
| `python-07` | <img src="badges/python-07.svg" height="90"/> | <img src="badges/python-07_bonus.svg" height="90"/> |
| `python-08` | <img src="badges/python-08.svg" height="90"/> | <img src="badges/python-08_bonus.svg" height="90"/> |
| `python-09` | <img src="badges/python-09.svg" height="90"/> | <img src="badges/python-09_bonus.svg" height="90"/> |
| `python-10` | <img src="badges/python-10.svg" height="90"/> | <img src="badges/python-10_bonus.svg" height="90"/> |

---

## 🛠️ Generar o añadir insignias

Todas las insignias salen de un único script en Python, sin dependencias:

```bash
python3 gen.py badges
```

Para añadir un proyecto nuevo:
1. Escribe una función `i_<proyecto>()` en `gen.py` que devuelva el SVG del icono (zona aprox. `x 55–145`, `y 55–128`).
2. Añádela a la lista `PROJECTS` con su nombre de archivo y su etiqueta.
3. Ejecuta el script y abre un PR. ¡Las contribuciones son bienvenidas!

---

## 📜 Licencia y créditos

- Diseño, iconos y código originales, bajo licencia [MIT](LICENSE): úsalas, modifícalas y compártelas libremente.
- Inspirado en la idea de [ayogun/42-project-badges](https://github.com/ayogun/42-project-badges). Este repo **no contiene ni deriva** de sus ilustraciones, que pertenecen a 42 São Paulo.
- Proyecto independiente de estudiante, sin afiliación oficial con 42.

<div align="center"><sub>Hecho con 💗💙 por <a href="https://github.com/Matei-Stefan-Militaru">smilitar</a> · 42 Barcelona</sub></div>
