# 🤖 Assistent Virtual Interactiu - LAN Party Castellbisbal (SMX)

Chatbot de línia de comandes desenvolupat en **Python 3** per a l'atenció oficial als assistents de la **LAN Party Castellbisbal**, organitzada per l'alumnat de **1r de SMX**.

---

## 🎯 Per a què serveix aquest projecte?

Aquest assistent virtual serveix per **automatitzar i agilitzar l'atenció als participants** abans i durant l'esdeveniment. Concretament, compleix tres objectius principals:

* **Resoldre dubtes freqüents a l'instant:** Evita que l'equip organitzador hagi de respondre repetidament les mateixes preguntes sobre preus, places, normes o horaris.
* **Guiar els assistents de manera personalitzada:** Gràcies al seu sistema interactiu de preguntes, ajuda els jugadors a conèixer el funcionament específic dels tornejos i els requisits per al dia de l'acreditació.
* **Aplicar coneixements pràctics de SMX:** Serveix com a projecte real de programació modular, gestió d'errors i control de versions per al cicle formatiu.

---

## 📋 Què hem fet en aquest projecte?

Hem desenvolupat un assistent virtual interactiu que atén els participants en **català formal (tractament de «vostè»)**, resolent dubtes reals extrets del lloc web oficial de l'esdeveniment i guiant la conversa mitjançant preguntes de seguiment.

### Funcionalitats principals (Versió 2.0.0)
* **Informació oficial completa:** Incorpora les dades reals de la LAN Party Castellbisbal (80 places totals, cost d'entrada de 5 €, xarxa local d'1 Gbps i les 8 normes oficials).
* **Calendari i horaris detallats:** Informa sobre les dates oficials de l'esdeveniment (**del divendres 9 d'abril de 2027 a les 17:00 h al diumenge 11 d'abril de 2027 a les 17:00 h**) i la programació d'activitats.
* **Catàleg de tornejos:** Detalla el format, els horaris i les places de *Rocket League* (2vs2), *Fortnite* (Duos) i *Valorant* (5vs5).
* **Interactivitat real:** El bot demana el nom a l'inici per personalitzar el tracte i formula preguntes específiques segons el tema consultat (`tornejos`, `inscripcio` i `horari`) per ampliar la informació.
* **Control d'errors i normalització:** Filtra accents automàticament, evita entrades buides i captura interrupcions brusques (`Ctrl + C`).

---

## 🧩 Estructura Modular del Codi

El fitxer principal (`chatbot_lanparty_castellbisbal.py`) està dividit en cinc funcions amb responsabilitats ben diferenciades:

1. `carregar_base_de_dades()`: Emmagatzema el diccionari amb les sis categories oficials (`general`, `inscripcio`, `horari`, `tornejos`, `xarxa` i `normativa`).
2. `mostrar_menu_temes()`: Mostra per pantalla el llistat de temes disponibles per consultar.
3. `gestionar_interaccio_extra(clau_detectada)`: Executa preguntes interactives personalitzades segons la consulta realitzada per l'usuari.
4. `processar_consulta(entrada_usuari, base_dades)`: Normalitza el text (eliminant majúscules i accents), cerca coincidències i gestiona consultes no reconegudes.
5. `executar_chatbot()`: Gestiona l'arrencada personalitzada, el bucle principal de conversa, la comanda `ajuda` i el control d'excepcions.

---

## ⚙️ Requisits i Execució

Per executar el programa en un sistema **Linux** només cal tenir instal·lat **Python 3** (no requereix cap llibreria externa):

1. Cloneu el repositori o accediu a la carpeta del projecte des de la terminal:
   ```bash
   cd Chatbot_Lanparty2026-27
