import os
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, function_tool

# --------- Load Env ---------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# --------- Client & Model ---------
client = AsyncOpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=client
)

# --------- Tools ---------
@function_tool
def get_flights(destination: str, date: str) -> str:
    """Returns mock flight options for given destination and date."""
    return f"Flights to {destination} on {date}: AirXYZ - $400, SkyJet - $350, FlyHigh - $300"

@function_tool
def suggest_hotels(destination: str) -> str:
    """Returns mock hotel recommendations for a given destination."""
    return f"Hotels in {destination}: Grand Palace ($120/night), Cozy Inn ($80/night), LuxeStay ($200/night)"

# --------- Agents ---------
destination_agent = Agent(
    name="DestinationAgent",
    instructions="""
    Suggest travel destinations based on user's mood or interests.
    If user wants to book flights or hotels, hand off to BookingAgent.
    """,
    model=model
)

booking_agent = Agent(
    name="BookingAgent",
    instructions="""
    Handle mock booking tasks like flights and hotels using available tools.
    Hand off to ExploreAgent if user wants attractions or food recommendations.
    """,
    model=model,
    tools=[get_flights, suggest_hotels]
)

explore_agent = Agent(
    name="ExploreAgent",
    instructions="""
    Suggest attractions, local food, and activities for a given destination.
    """,
    model=model
)

travel_designer_agent = Agent(
    name="TravelDesignerAgent",
    instructions="""
    Plan full travel experience:
    - Use DestinationAgent for destinations
    - Use BookingAgent for bookings
    - Use ExploreAgent for local experiences
    Perform handoffs accordingly.
    """,
    model=model,
    handoffs=[destination_agent, booking_agent, explore_agent]
)

# --------- Run ---------
if __name__ == "__main__":
    query = "I want a relaxing beach vacation and help with booking flights and hotels."
    result = Runner.run_sync(travel_designer_agent, query)

    print("\n---- FINAL OUTPUT ----")
    print(result.final_output)

    steps = getattr(result, "steps", None)  # type: ignore
    if steps:
        print("\n---- AGENT USED ----")
        print(steps[-1].agent_name)
    else:
        print("\nNo steps found (SDK version may vary).")
