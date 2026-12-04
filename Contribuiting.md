# Guia de Contribució (CONTRIBUTING)

Moltes gràcies pel teu interès a col·laborar en el desenvolupament de l'**Assistent Virtual Oficial de la LAN Party Castellbisbal (1r de SMX)**! Aquest document estableix les normes i bones pràctiques per aportar millores al codi.

---

## 🛠️ Com configurar l'entorn local

1. Fes un **Fork** d'aquest repositori al teu compte de GitHub.
2. Clona el teu repositori en local:
   `git clone https://github.com/EL-TEU-USUARI/Chatbot_Lanparty2026-27.git`
3. Assegura't de tenir instal·lat **Python 3.8 o superior** (no es requereixen llibreries externes, només mòduls estàndard).
4. Executa el programa per comprovar que funciona correctament:
   `python nom_del_fitxer.py`

---

## 🌿 Flux de treball amb branques (Git)

Per mantenir el codi organitzat, **no facis canvis directament a la branca `main`**. Crea una branca nova descriptiva per a cada tasca:

* `feat/nom-funcionalitat` → Per afegir noves opcions o temes al xatbot (ex: `feat/nous-tornejos`).
* `fix/descripcio-error` → Per solucionar errors o fallades (ex: `fix/accents-consulta`).
* `docs/actualitzacio` → Per millorar la documentació, el `README` o el `CHANGELOG`.

---

## 💻 Estil de codi i convencions

Si modifiques el codi en Python, respecta aquestes pautes del projecte:

* **Idioma i to:** Totes les respostes del bot han d'estar escrites en **català formal** (tractant l'usuari de *vostè*), mantenint un to amable i clar.
* **Estructura modular:** Si afegeixes noves preguntes de seguiment, fes-ho dins de la funció `gestionar_interaccio_extra()`. Si afegeixes informació nova, incorpora-la al diccionari de `carregar_base_de_dades()`.
* **Neteja de codi:** Segueix l'estàndard **PEP 8** (indentació de 4 espais, noms de funcions i variables en `snake_case` i en català).
* **Documentació:** Afegeix comentaris breus o *docstrings* (`"""..."""`) explicant què fa cada nova funció.

---

## 🚀 Com enviar els teus canvis (Pull Request)

1. Assegura't que el xatbot s'executa sense errors i prova totes les rutes de conversa afectades.
2. Fes un *commit* amb un missatge clar i descriptiu:
   `git commit -m "feat: afegida informació sobre premis dels tornejos"`
3. Puja la teva branca a GitHub (`git push origin nom-de-la-branca`).
4. Obre un **Pull Request (PR)** cap a la branca `main` explicant detalladament què has canviat i per què.

---

## 🐛 Reportar errors o suggeriments

Si trobes algun error en les dades de l'esdeveniment (dates, horaris, places) o tens una idea per millorar el bot, obre un **Issue** a GitHub indicant:
* Què esperaves que passés.
* Què ha passat realment (adjunta el text de l'error si n'hi ha).
