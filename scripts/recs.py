"""Recommendations built on catalog IDs."""

TOP10 = [
    ("AI-01", "Eestikeelne ja avaliku sektori jaoks tehtud tehisaru baaskursus."),
    ("AI-05", "Copilot Chat on kõigil olemas – see on otse igapäevatöö jaoks."),
    ("AI-06", "Kõige kiirem algus: lühikesed videod, eestikeelne leht."),
    ("KT-02", "RIA tasuta küberhügieeni koolitus ja test riigiasutustele; asutus liitub korraga."),
    ("KT-01", "Infoturbe head võtted tööelus, eesti keeles, 45 min."),
    ("DM-01", "Andmekirjaoskuse alus kõigile, kes andmetega kokku puutuvad."),
    ("OF-01", "M365 igapäevatöö (Outlook, Teams, SharePoint, Planner) eesti keeles."),
    ("DM-04", "Kuidas graafikuid ja numbreid õigesti lugeda – tööriistast sõltumatu."),
    ("AI-03", "Tehisaru põhjalikum mõistmine; eesti keeles, tasuta tunnistus."),
    ("DO-01", "Digioskuste enesehinnang – aitab igaühel valida õige alguskoha."),
]

GROUPS = {
    "Tavakasutajad": {
        "kellele": "Igapäevane kontoritöö, Copilot Chat, e-post, dokumendid, koosolekud.",
        "ids": ["AI-06", "AI-05", "AI-01", "OF-01", "OF-02", "KT-01", "KT-03", "DM-01", "DO-02"],
        "lisa": "Tasulise M365 Copilot litsentsiga: AI-07 (Copilot Wordis, Excelis, Teamsis).",
    },
    "Edasijõudnud spetsialistid": {
        "kellele": "Protsesside omanikud, projektijuhid, juhid, TI/MÕ eestvedajad osakondades.",
        "ids": ["AI-02", "AI-08", "AI-09", "AU-01", "AU-02", "DM-05", "KT-06", "AI-10"],
        "lisa": "Juhtidele eraldi: AI-02 sarjast „Kasutuselevõtt ja juurutamine avalikus sektoris“ ning KT-06.",
    },
    "Andmeanalüütikud": {
        "kellele": "Seire-, aruandlus- ja statistikaandmetega töötajad, Tableau kasutajad.",
        "ids": ["OF-03", "TB-01", "TB-02", "TB-03", "PR-02", "AN-01", "AN-02", "PR-06", "DM-03", "DM-06"],
        "lisa": "Järgmine samm: PR-05 (SQL süvitsi), AN-03 (masinõpe), PR-09 (Git).",
    },
    "Arendajad": {
        "kellele": "Koodi kirjutajad, andmetorude ja infosüsteemide arendajad, GitLabi kasutajad.",
        "ids": ["PR-08", "PR-10", "AU-04", "AI-13", "AI-16", "PI-03", "PI-04", "KT-07", "KT-08"],
        "lisa": "Süvenemiseks: AI-14 (agendid), AI-15 (CS50 AI), PI-01 (pilve alused).",
    },
}

PATH = [
    ("1. Start", "u 1 h", "Kõik",
     "Tee digioskuste test ja vaata Copiloti videod.", ["DO-01", "AI-06"]),
    ("2. Alused", "u 8–10 h", "Kõik, esimese 2 kuu jooksul",
     "Tehisaru ja Copilot Chati alused, infoturve, andmekirjaoskus.", ["AI-05", "AI-01", "KT-01", "KT-02", "DM-01"]),
    ("3. Igapäevatöö tõhusamaks", "u 10–15 h", "Tavakasutajad",
     "M365 tööriistad, Excel, turvaline tehisaru kasutus, esimene automaatika.", ["OF-01", "OF-02", "AI-02", "DM-04", "AU-01"]),
    ("4. Edasijõudnu", "u 20–40 h", "Edasijõudnud spetsialistid",
     "Agendid, Power Query, Tableau, Power Automate, tehisaru põhjalikumalt.", ["AI-08", "OF-03", "TB-02", "AU-02", "AI-03"]),
    ("5a. Spetsialist: analüütik", "40–80 h", "Andmeanalüütikud",
     "Python → andmeanalüüs → SQL → andmelood Tableaus.", ["PR-02", "AN-01", "AN-02", "PR-06", "TB-03"]),
    ("5b. Spetsialist: arendaja", "40–80 h", "Arendajad",
     "Töövahendid → Git ja CI/CD → LLM-rakendused → konteinerid ja Linux.", ["PR-08", "PR-10", "AU-04", "AI-13", "PI-04"]),
]

NOTES = [
    ("Kontrollitud", "Kõik lingid avati ja tasuta staatus kontrolliti __CHECKED__. Kataloog vajab ülevaatust kord kvartalis – eriti Microsofti lehed, mille pealkirjad ja aadressid muutuvad sageli."),
    ("Maht", "Maht on võetud kursuse lehelt. „Hinnang“ tähendab, et lehel mahtu polnud. Digiriigi Akadeemia kursuste mahud on hinnangulised (u 45 min kursus), sest üksikute kursuste lehti ei saanud avada ilma sisselogimiseta."),
    ("Digiriigi Akadeemia", "Tasuta ja avatud kõigile, sisenemine TARA-ga (ID-kaart, Mobiil-ID, Smart-ID). Enne avaldamist tasub ühe kontoga sisse logida ja mahud üle vaadata."),
    ("Kübertest", "Töötaja ise ei registreeru. Infoturbe või IT vastutaja esitab RIA-le asutuse taotluse (kybertest@ria.ee)."),
    ("Copilot", "Märkuses on öeldud, kas piisab tasuta Copilot Chatist või on vaja tasulist M365 Copilot litsentsi."),
    ("Kontod ja andmekaitse", "Mitu välist keskkonda nõuab kontot (Trailhead, Kaggle, Cisco, Skilljar, Hugging Face, AWS). Soovitus: kokku leppida, kas kasutatakse tööaadressi, ja mitte laadida neisse tööandmeid ega isikuandmeid. ELi platvormid (EU Login, Europass) on andmekaitse mõttes kõige lihtsamad."),
    ("Tableau Public", "Kõik Tableau Publicusse laetu on avalik. Kasuta ainult avaandmeid."),
    ("GitHub Copilot", "Tasuta Copilot Free on mõeldud isiklikule kontole. Enne kasutust kokku leppida organisatsiooni reeglid ja koodi konfidentsiaalsus."),
    ("Välja jäetud", "Google AI Essentials (tasuline); Microsofti AI-900 õpitee (kaotatud 30.06.2026, asendus AI-12); Microsofti Exceli ja Wordi videokoolitused (kaotatud, asendus OF-02 ja OF-03); TÜ „Programmeerimise alused“ (hinna info vastuoluline); TalTechi ja TLÜ VÕTI kursused (tasuta, kuid eelistatud sihtrühm on muu kui avaliku sektori spetsialistid); Helsingi Ülikooli „Data Analysis with Python“ (uut väljaannet pole)."),
    ("Lisaallikad koolitajale", "Microsoft Copilot Chat Success Kit (adoption.microsoft.com) – materjalid sisekoolituse korraldamiseks. EL AI Office’i AI-kirjaoskuse repositoorium (digital-strategy.ec.europa.eu) – AI Acti artikli 4 nõuded ja teiste organisatsioonide näited."),
]
