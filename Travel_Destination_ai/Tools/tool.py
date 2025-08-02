@function_tool
def get_flights(destination: str, date: str) -> str:
    """Returns mock flight options for given destination and date."""
    return f"Flights to {destination} on {date}: AirXYZ - $400, SkyJet - $350, FlyHigh - $300"

@function_tool
def suggest_hotels(destination: str) -> str:
    """Returns mock hotel recommendations for a given destination."""
    return f"Hotels in {destination}: Grand Palace ($120/night), Cozy Inn ($80/night), LuxeStay ($200/night)"
