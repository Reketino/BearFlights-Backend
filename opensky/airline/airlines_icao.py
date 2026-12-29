#Callsign of airline companies defined
AIRLINES_BY_REGION: dict[str, dict[str, str]] = {

     "Australia": {
        "ASY": "Royal Australian Air Force",
    },

     "Canada": {
        "ACA": "Air Canada",
        "CGS": "Air-JPL",
        "CJT": "Cargojet Airways",
        "MBK": "Chrono Jet Inc.",
    },

     "Europe": {
        "EIN": "Aer Lingus",
        "AFR": "Air France",
        "BTI": "airBaltic",
        "BNJ": "ASL Group",
        "AAN": "Atmospherica Aviation",
        "BNO": "Babcock Scandinavian Airambulance",
        "BBB": "Blackbird Air Charter",
        "BAW": "British Airways",
        "CFG": "Condor Flugdienst",
        "EZY": "easyJet",
        "EJU": "easyjet Europe",
        "ENT": "Enter Air",
        "SVW": "Global Jet Luxembourg",
        "TCI": "IC Holding",
        "KLM": "KLM Royal Dutch Airlines",
        "DLH": "Lufthansa",
        "NJE": "NetJets Europe",
        "RYR": "Ryanair",
        "SKV": "Skyside Aviation",
        "SRN": "Sprint Air",
        "SWR": "Swiss International Air Lines",
        "TOM": "TUI Airways",
        "THY": "Turkish Airlines",
        "VJT": "VistaJet",
        "QGA": "Windrose Air Jetcharter",
        "WZZ": "Wizz Air",
        "WUK": "Wizz Air UK",
        "KLC": "KLM Cityhopper",
        "AJO": "Av8Jet",
        "EXS": "Jet2",
        "JON": "Jonair",
        "AXY": "AirX Charter",
        "BTX": "Volkswagen Airservice",
        "AEE": "Aegean Airlines",
        "CAZ": "Cat Aviation",
        "MMD": "Air Alsie",
        "HZS": "Aviation Horizons Ltd.",
        "UNI": "UNIcair",
        "HBN": "Hibernian Airlines",
        "JFA": "Jetfly Aviation",
        "GCK": "Glock Aviation",
        "MCK": "aeroways",
        "DHK": "DHL Air UK",
        "LOT": "LOT Polish Airlines",
    },

     "Middle East": {
        "AIC": "Air India",
        "STT": "Alpha Star",
        "ELY": "El Al Israel Airlines",
        "UAE": "Emirates",
        "ETD": "Etihad Airways",
        "MFX": "My Freighter Airlines",
        "PIA": "Pakistan International Airlines",
        "QTR": "Qatar Airways",
        "RJA": "Royal Jordanian",
        "MSR": "EgyptAir",
        "IAW": "Iraqi Airways",
    },

     "Military / State": {
        "SVF": "Swedish Armed Forces",
        "RRR": "UK Royal Air Force",
        "RCH": "United States Air Force Air Mobility Command",
        "RFR": "Royal Air Force"
    },

     "Nordic": {
        "LED": "Blom Geomatics",
        "CFL": "Bromma Air Maintenance",
        "FIN": "Finnair",
        "FNA": "Flugfelag Nordurlands",
        "ICE": "Icelandair",
        "NOZ": "Norwegian Air Shuttle",
        "NSZ": "Norwegian Air Sweden",
        "SAS": "Scandinavian Airlines",
        "ABF": "Scanwings",
        "VKG": "Sunclass Airlines",
        "WIF": "Widerøe",
        "FXT": "FlexFlight",
        "WF3": "Widerøe",
    },
     
     "Other": {
         "DAE": "DHL Aero Expreso",
     },

     "The United States of America": {
        "DAL": "Delta Air Lines, Inc",
        "FJO": "FlexJet",
        "UAL": "United Airlines",
        "CNV": "US Navy Air Logistics Office",
    },

}


ICAO_AIRLINES: dict[str, str] = {
    code: name
    for group in AIRLINES_BY_REGION.values()
    for code, name in group.items()
}
