# -*- coding: utf-8 -*-
"""
Títol: Asistent virtual per a la LAN Party
Descripció: Aquest programa simula un chatbot d'atenció per resoldre dubtes 
             freqüents sobre horaris, connexió i normes de l'esdeveniment.
Llenguatge: Python 3
Tractament: Formal (vostè)
"""

# Base de dades de coneixement: paraules clau associades a respostes formals
BASE_DADES_RESPOSTES = {
    "horari": (
        "L'esdeveniment s'iniciarà el proper divendres a les 09:00 hores "
        "i finalitzarà de manera oficial el diumenge a les 18:00 hores."
    ),
    "connexió": (
        "Cada participant disposa d'un port Ethernet gigabit assignat a la seva taula. "
        "És obligatori que porti el seu propi cable de xarxa RJ45."
    ),
    "wifi": (
        "La xarxa Wi-Fi del centre estarà reservada exclusivament per a dispositius mòbils. "
        "Per al rendiment òptim dels equips de joc, s'exigeix l'ús de connexió per cable."
    ),
    "inscripció": (
        "La confirmació de la inscripció es realitza mitjançant el formulari oficial "
        "habilitat a la plataforma web de l'institut abans del dijous previ."
    ),
    "alimentació": (
        "Disposarà d'una zona habilitada amb màquines expenedores i servei de cafeteria "
        "durant les 24 hores del dia al llarg de tot el cap de setmana."
    ),
    "normativa": (
        "Es recorda a tots els assistents que està prohibit el consum de begudes alcohòliques "
        "i qualsevol comportament incívic dins de les instal·lacions del centre."
    )
}

def mostrar_ajuda_disponible():
    """Mostra les temàtiques sobre les quals el bot pot respondre."""
    print("\n[Categories de consulta disponibles]:")
    print("- Horaris de l'esdeveniment ('horari')")
    print("- Connexió a la xarxa i cablejat ('connexió' o 'wifi')")
    print("- Procés d'inscripció ('inscripció')")
    print("- Serveis d'alimentació ('alimentació')")
    print("- Normativa interna ('normativa')\n")

def executar_chatbot():
    """Funció principal que gestiona el flux de conversa amb l'usuari."""
    print("=" * 60)
    print("  Servei d'Atenció Virtual - LAN Party de l'Institut")
    print("=" * 60)
    print("Bon dia. Sóc l'assistent virtual de l'esdeveniment.")
    print("En què li puc ajudar? (Escrigui 'sortir' per finalitzar la consulta)\n")
    
    mostrar_ajuda_disponible()

    while True:
        # Recollir l'entrada de l'usuari, passant-la a minúscules per facilitar la cerca
        entrada_usuari = input("Vostè: ").strip().lower()
        
        # Condició de sortida del programa
        if entrada_usuari in ["sortir", "adéu", "finalitzar", "gràcies"]:
            print("\nBot: Moltes gràcies per utilitzar el nostre servei. Que tingui una excel·lent jornada.")
            break
            
        # Cerca de coincidències a la base de dades
        resposta_trobada = False
        for paraula_clau, missatge in BASE_DADES_RESPOSTES.items():
            if paraula_clau in entrada_usuari:
                print(f"\nBot: {missatge}\n")
                resposta_trobada = True
                break
                
        # Gestió de consultes no reconegudes
        if not resposta_trobada:
            print(
                "\nBot: Disculpi, no he compresos exactament la seva consulta. "
                "Li recomano preguntar sobre horaris, connexió, wifi, inscripció, alimentació o normativa.\n"
            )

if __name__ == "__main__":
    executar_chatbot()
