# -*- coding: utf-8 -*-
"""
Títol: Assistent Virtual Interactiu - LAN Party Castellbisbal
Cicle: 1r de SMX
Descripció: Chatbot modular en català formal (vostè) amb dates actualitzades 
             (del 9 a l'11 d'abril de 2027) i flux de conversa interactiu.
"""

def carregar_base_de_dades():
    """
    Emmagatzema tota la informació oficial de la LAN Party Castellbisbal.
    """
    return {
        "general": (
            "La LAN Party Castellbisbal està organitzada per l'alumnat de SMX i oberta a tot el municipi. "
            "Compta amb 80 places, 3 tornejos, 48 hores de joc i una xarxa local d'1 Gbps."
        ),
        "inscripcio": (
            "L'entrada té un cost de 5 € que s'abona el mateix dia a l'acreditació. "
            "Actualment hi ha 52 de 80 places ocupades i la inscripció es fa via Google Forms."
        ),
        "horari": (
            "L'esdeveniment se celebrarà des del divendres 9 d'abril de 2027 a les 17:00 h "
            "fins al diumenge 11 d'abril de 2027 a les 17:00 h. Comença amb l'obertura i acreditació, "
            "seguida del muntatge a les 18:00 h, presentació a les 19:00 h, sopar a les 21:00 h i joc lliure nocturn a les 22:00 h."
        ),
        "tornejos": (
            "Disposem de 3 tornejos oficials: Rocket League (2vs2, dissabte 09:30-13:30), "
            "Fortnite (Duos, dissabte 15:00-17:00) i Valorant (5vs5, diumenge 09:30-14:30)."
        ),
        "xarxa": (
            "Nosaltres muntem la xarxa local d'1 Gbps, el cablejat, l'electricitat i les taules. "
            "Vostè només ha de portar el seu equip i tenir cura de la xarxa segons la normativa."
        ),
        "normativa": (
            "Les 8 normes principals són: 1. Respecte per sobre de tot, 2. Res de trampes, "
            "3. Cuida la xarxa, 4. Puntualitat als tornejos, 5. Menors d'edat amb autorització, "
            "6. El teu equip és la teva responsabilitat, 7. Menjar i beguda amb seny i 8. L'organització decideix."
        )
    }

def mostrar_menu_temes():
    """Mostra de manera clara els temes principals sobre els quals es pot consultar."""
    print("\n[Temes disponibles per consultar]:")
    print("  • general (informació general i places)")
    print("  • inscripcio (preu de 5 € i formulari)")
    print("  • horari (dates del 9 a l'11 d'abril de 2027)")
    print("  • tornejos (Rocket League, Fortnite i Valorant)")
    print("  • xarxa (connexió 1 Gbps i equipament)")
    print("  • normativa (les 8 normes oficials)\n")

def gestionar_interaccio_extra(clau_detectada):
    """
    Fa preguntes específiques a l'usuari segons el tema consultat 
    per mantenir una conversa activa i personalitzada.
    """
    if clau_detectada == "tornejos":
        eleccio = input("Bot: A quin dels tres tornejos li interessaria participar (Rocket League, Fortnite o Valorant)? ").strip().lower()
        if "rocket" in eleccio:
            print("Bot: Excel·lent elecció. El torneig de Rocket League és 2 vs 2 (16 equips) en format grups + eliminatòria (al millor de 3).")
        elif "fortnite" in eleccio:
            print("Bot: Molt bé. El torneig de Fortnite és en format Duos (25 duos), 4 partides en sala privada sumant punts per posició i kills.")
        elif "valorant" in eleccio:
            print("Bot: Perfecte. El torneig de Valorant és 5 vs 5 (8 equips) amb eliminatòria directa (BO1 i final BO3) amb veto de mapes.")
        else:
            print("Bot: Recordi que pot inscriure's a qualsevol d'aquests tornejos directament des de la web oficial.")

    elif clau_detectada == "inscripcio":
        resposta = input("Bot: Vol que li recordi què ha de portar el dia de l'acreditació el 9 d'abril? (sí/no): ").strip().lower()
        if resposta in ["sí", "si", "s"]:
            print("Bot: Recordi portar els 5 € de l'entrada en efectiu i el seu propi ordinador o equip complet.")
        else:
            print("Bot: D'acord, recordi formalitzar el formulari de Google Forms abans que s'esgotin les 80 places.")

    elif clau_detectada == "horari":
        resposta = input("Bot: Li interessa saber què hi ha previst per sopar el primer dia a les 21:00 h? (sí/no): ").strip().lower()
        if resposta in ["sí", "si", "s"]:
            print("Bot: A les 21:00 h hi haurà pizza a la zona de descans abans de començar el joc lliure nocturn a les 22:00 h.")
        else:
            print("Bot: Cap problema. Recordi que les portes obren el divendres 9 d'abril a les 17:00 h.")

def processar_consulta(entrada_usuari, base_dades):
    """
    Analitza la consulta, retorna la informació i activa les preguntes interactives.
    """
    text_net = entrada_usuari.strip().lower()
    
    # Normalització d'accents
    text_net = text_net.replace("ó", "o").replace("à", "a").replace("è", "e").replace("é", "e").replace("í", "i")

    if text_net in ["sortir", "adeu", "finalitzar"]:
        return "SORTIR"

    for clau, missatge in base_dades.items():
        if clau in text_net:
            print(f"\nBot: {missatge}\n")
            gestionar_interaccio_extra(clau)
            return "OK"

    print(
        "\nBot: Disculpi, no he reconegut el tema de la seva consulta. "
        "Sobre quin d'aquests punts desitja informació: general, inscripcio, horari, tornejos, xarxa o normativa?\n"
    )
    return "ERROR"

def executar_chatbot():
    """Funció principal que inicia la conversa personalitzada amb l'usuari."""
    print("=" * 65)
    print("  Assistent Virtual Oficial - LAN Party Castellbisbal (SMX)")
    print("=" * 65)
    
    try:
        nom = input("Bot: Bon dia. Benvingut al servei d'atenció. Com es diu vostè? ").strip()
        if not nom:
            nom = "assistent"
            
        print(f"\nBot: Encantat de saludar-lo, {nom}. En què li puc ajudar avui?")
        print("     (Pot escriure 'ajuda' per veure els temes o 'sortir' per acabar)")
        
        base_dades = carregar_base_de_dades()
        mostrar_menu_temes()

        while True:
            entrada = input(f"\n{nom}: ")
            
            if not entrada.strip():
                print("Bot: Si us plau, escrigui la seva consulta perquè el pugui ajudar.")
                continue
                
            if entrada.strip().lower() == "ajuda":
                mostrar_menu_temes()
                continue

            estat = processar_consulta(entrada, base_dades)
            
            if estat == "SORTIR":
                print(f"\nBot: Moltes gràcies per la seva consulta, {nom}. Ens veiem del 9 a l'11 d'abril a la LAN Party!")
                break
            else:
                print("\nBot: Desitja consultar algun altre dubte sobre l'esdeveniment?")

    except (KeyboardInterrupt, EOFError):
        print("\n\nBot: S
