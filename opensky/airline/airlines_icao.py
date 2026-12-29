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
        "AEE": "Aegean Airlines",
        "EIN": "Aer Lingus",
        "MCK": "aeroways",
        "MMD": "Air Alsie",
        "AFR": "Air France",
        "BTI": "airBaltic",
        "AXY": "AirX Charter",
        "BNJ": "ASL Group",
        "AAN": "Atmospherica Aviation",
        "AJO": "Av8Jet",
        "HZS": "Aviation Horizons Ltd.",
        "BNO": "Babcock Scandinavian Airambulance",
        "BBB": "Blackbird Air Charter",
        "BAW": "British Airways",
        "CAZ": "Cat Aviation",
        "CFG": "Condor Flugdienst",
        "DHK": "DHL Air UK",
        "EZY": "easyJet",
        "EJU": "easyjet Europe",
        "ENT": "Enter Air",
        "SVW": "Global Jet Luxembourg",
        "GCK": "Glock Aviation",
        "HBN": "Hibernian Airlines",
        "TCI": "IC Holding",
        "EXS": "Jet2",
        "JFA": "Jetfly Aviation",
        "JON": "Jonair",
        "KLC": "KLM Cityhopper",
        "KLM": "KLM Royal Dutch Airlines",
        "LOT": "LOT Polish Airlines",
        "DLH": "Lufthansa",
        "NJE": "NetJets Europe",
        "RYR": "Ryanair",
        "SKV": "Skyside Aviation",
        "SRN": "Sprint Air",
        "SWR": "Swiss International Air Lines",
        "TOM": "TUI Airways",
        "THY": "Turkish Airlines",
        "UNI": "UNIcair",
        "VJT": "VistaJet",
        "BTX": "Volkswagen Airservice",
        "QGA": "Windrose Air Jetcharter",
        "WZZ": "Wizz Air",
        "WUK": "Wizz Air UK",
    },

     "Middle East": {
        "AIC": "Air India",
        "STT": "Alpha Star",
        "MSR": "EgyptAir",
        "ELY": "El Al Israel Airlines",
        "UAE": "Emirates",
        "ETD": "Etihad Airways",
        "IAW": "Iraqi Airways",
        "MFX": "My Freighter Airlines",
        "PIA": "Pakistan International Airlines",
        "QTR": "Qatar Airways",
        "RJA": "Royal Jordanian",
    },

     "Military / State": {
        "RFR": "Royal Air Force",
        "SVF": "Swedish Armed Forces",
        "RRR": "UK Royal Air Force",
        "RCH": "United States Air Force Air Mobility Command",
    },

     "Nordic": {
        "LED": "Blom Geomatics",
        "CFL": "Bromma Air Maintenance",
        "FIN": "Finnair",
        "FXT": "FlexFlight",
        "FNA": "Flugfelag Nordurlands",
        "ICE": "Icelandair",
        "NOZ": "Norwegian Air Shuttle",
        "NSZ": "Norwegian Air Sweden",
        "SAS": "Scandinavian Airlines",
        "ABF": "Scanwings",
        "VKG": "Sunclass Airlines",
        "WIF": "Widerøe",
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
