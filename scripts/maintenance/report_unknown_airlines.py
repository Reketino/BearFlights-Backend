from __future__ import annotations

import os
from collections import Counter
from typing import Any, cast

from dotenv import load_dotenv
from supabase import create_client

from opensky.airline.airlines_icao import ICAO_AIRLINES

load_dotenv()

supabase = create_client(
    os.environ["SUPABASE_URL"],
    os.environ["SUPABASE_SERVICE_ROLE_KEY"],
) 

PAGE_SIZE = 1000

def fetch_flights() -> list[dict[str,Any]]:
    """Fetch all flights using pagination."""
    
    flights: list[dict[str, Any]] = []
    start = 0
    
    while True:
        response = (
            supabase
            .table("flights")
            .select("callsign, airline")
            .range(start, start + PAGE_SIZE - 1)
            .execute()
        )
        
        batch = response.data or []
        
        flights.extend(
            cast(list[dict[str,Any]], batch)
        )
        
        if len(batch) < PAGE_SIZE:
            break
        
        start += PAGE_SIZE
    
    return flights

def is_registration_callsign(callsign: str) -> bool:
    """Identify common registration-based callsigns."""
    return(
        callsign.startswith("LN")
        or (
            callsign.startswith("N")
            and len (callsign) > 1
            and callsign[1].isdigit()
            )
        or callsign.isdigit()
    )
      
def report_unknown_airlines() -> None:
    """Report flights with missing or unknown airline mappings."""
    
    flights = fetch_flights()
    
    unknown_prefixes: Counter[str] = Counter()
    
    empty_callsigns = 0
    registration_callsigns = 0
    missing_airline = 0
    
    for flight_data in flights:
        flight = cast(dict[str, Any], flight_data)
        
        airline = flight.get("airline")
        if isinstance(airline, str) and airline.strip():
            continue
        
        missing_airline += 1
        callsign = flight.get("callsign")
        
        if not isinstance(callsign, str) or not callsign.strip():
            empty_callsigns += 1
            continue
        
        callsign = callsign.strip().upper()
        
        if is_registration_callsign(callsign):
            registration_callsigns += 1
            continue
        
        if len(callsign) < 3:
            unknown_prefixes[callsign] += 1
            continue
        
        prefix = callsign[:3]
        
        if prefix not in ICAO_AIRLINES:
            unknown_prefixes[prefix] += 1
    
    print("\n=== Unknown Airline Report ===")
    print(f"Total flights checked: {len(flights)}")
    print(f"Flights missing airline: {missing_airline}")
    print(f"Flights with empty callsign: {empty_callsigns}")
    print(f"Registration-based callsigns: {registration_callsigns}")
    
    print("\nUnknown callsign prefixes:")
    
    if not unknown_prefixes:
        print("No unknown prefixes found.")
        return
            
    for prefix, count in unknown_prefixes.most_common():
        print (f" {prefix}: {count} flights")
    
        
if __name__ == "__main__":
    report_unknown_airlines()
        
        
        
    
