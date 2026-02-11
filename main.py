import dotenv
dotenv.load_dotenv()

from openai import OpenAI
client = OpenAI()

import asyncio
from agents import Agent, Runner, set_tracing_disabled

set_tracing_disabled(True)

# agent = Agent(
#     name="Assistant",
#     instructions="Reply very concisely.",
# )
# # Quick Test
# result = asyncio.run(Runner.run(agent, "Tell me why it is important to evaluate AI agents."))
# print(result.final_output)


# define state
from state import TravelState, MemoryNote
from agent import instructions
from helpers import MemoryHooks
from tools import save_memory_note, TrimmingSession

user_state = TravelState(
    profile={
        "global_customer_id": "crm_12345",
        "name": "John Doe",
        "age": "31",
        "home_city": "San Francisco",
        "currency" : "USD",
        "passport_expiry_date": "2029-06-12",
        "loyalty_status": {"airline": "United Gold", "hotel": "Marriott Titanium"},
        "loyalty_ids": {"marriott": "MR998877", "hilton": "HH445566", "hyatt": "HY112233"},
        "seat_preference": "aisle",
        "tone": "concise and friendly",
        "active_visas": ["Schengen", "US"],
        "insurance_coverage_profile": {
            "car_rental": "primary_cdw_included",
            "travel_medical": "covered",
        },
    },
    global_memory={
        "notes": [
            MemoryNote(
                text="For trips shorter than a week, user generally prefers not to check bags.",
                last_update_date="2025-04-05",
                keywords=["baggage", "short_trip"],
            ).__dict__,
            MemoryNote(
                text="User usually prefers aisle seats.",
                last_update_date="2024-06-25",
                keywords=["seat_preference"],
            ).__dict__,
            MemoryNote(
                text="User generally likes central, walkable city-center neighborhoods.",
                last_update_date="2024-02-11",
                keywords=["neighborhood"],
            ).__dict__,
            MemoryNote(
                text="User generally likes to compare options side-by-side",
                last_update_date="2023-02-17",
                keywords=["pricing"],
            ).__dict__,
            MemoryNote(
                text="User prefers high floors",
                last_update_date="2023-02-11",
                keywords=["room"],
            ).__dict__,
        ]
    },
    trip_history={
        "trips": [
            {
                # Core trip details
                "from_city": "Istanbul",
                "from_country": "Turkey",
                "to_city": "Paris",
                "to_country": "France",
                "check_in_date": "2025-05-01",
                "check_out_date": "2025-05-03",
                "trip_purpose": "leisure",  # leisure | business | family | etc.
                "party_size": 1,

                # Flight details
                "flight": {
                    "airline": "United",
                    "airline_status_at_booking": "United Gold",
                    "cabin_class": "economy_plus",
                    "seat_selected": "aisle",
                    "seat_location": "front",          # front | middle | back
                    "layovers": 1,
                    "baggage": {"checked_bags": 0, "carry_ons": 1},
                    "special_requests": ["vegetarian_meal"],  # optional
                },

                # Hotel details
                "hotel": {
                    "brand": "Hilton",
                    "property_name": "Hilton Paris Opera",
                    "neighborhood": "city_center",
                    "bed_type": "king",
                    "smoking": "non_smoking",
                    "high_floor": True,
                    "early_check_in": False,
                    "late_check_out": True,
                },
            }
        ]
    },
)

# define session
session = TrimmingSession("my_session", user_state,  max_turns=20)

travel_concierge_agent = Agent(
    name="Travel Concierge",
    model="gpt-4o",
    instructions=instructions,
    hooks=MemoryHooks(client),
    tools=[save_memory_note],
)


r1 = asyncio.run(Runner.run(
    travel_concierge_agent,
    input="Book me a flight to Paris next month.",
    session=session,
    context=user_state,
))

print(r1.final_output)

'''
To find the best flight options to Paris next month, could you please let me know:\n\n- Your intended departure date and return date?\n- Are you flying from San Francisco?\n- Do you need any specific layover preferences or restrictions?\n\nThese details will help me tailor the options for you!
'''

r2 = asyncio.run(Runner.run(
    travel_concierge_agent,
    input="Do you know my preferences?",
    session=session,
    context=user_state,
))

print(r2.final_output)

'''
Yes, I have your preferences noted:\n\n- **Seat Preference**: Aisle\n- **Baggage Habit**: Prefer not to check bags for trips shorter than a week\n- **Airline Loyalty**: United Gold status\n- **Departure**: Assuming from San Francisco unless specified otherwise\n\nIf there’s anything else to adjust or confirm, please let me know, especially regarding the dates or any layover needs.
'''

r3 = asyncio.run(Runner.run(
    travel_concierge_agent,
    input="Remember that I am vegetarian.",
    session=session,
    context=user_state,
))

print(r3.final_output)

'''
New session memory added:
 Prefers vegetarian meals on flights.

Got it! You prefer vegetarian meals on flights.\n\nNow, could you please specify your intended departure and return dates for the trip to Paris?
'''

print(user_state.session_memory)

'''
{'notes': [{'text': 'Prefers vegetarian meals on flights.', 'last_update_date': '2026-02-11T', 'keywords': ['dietary', 'flight']}]}}
'''

r4 = asyncio.run(Runner.run(
    travel_concierge_agent,
    input="This time, I like to have a window seat. I really want to sleep",
    session=session,
    context=user_state,
))

print(r4.final_output)

''' 
New session memory added:
 This trip only: prefers a window seat to sleep.

Understood! For this trip to Paris, you prefer a window seat to sleep.\n\nCould you provide your departure and return dates?
'''

print(user_state.session_memory)

'''
{'notes': [{'text': 'Prefers vegetarian meals on flights.', 'last_update_date': '2026-02-11T', 'keywords': ['dietary', 'flight']}, {'text': 'This trip only: prefers a window seat to sleep.', 'last_update_date': '2026-02-11T', 'keywords': ['seat', 'flight']}]}
'''

print(user_state.global_memory)

'''
{'notes': [{'text': 'For trips shorter than a week, user generally prefers not to check bags.', 'last_update_date': '2025-04-05', 'keywords': ['baggage', 'short_trip']}, {'text': 'User usually prefers aisle seats.', 'last_update_date': '2024-06-25', 'keywords': ['seat_preference']}, {'text': 'User generally likes central, walkable city-center neighborhoods.', 'last_update_date': '2024-02-11', 'keywords': ['neighborhood']}, {'text': 'User generally likes to compare options side-by-side', 'last_update_date': '2023-02-17', 'keywords': ['pricing']}, {'text': 'User prefers high floors', 'last_update_date': '2023-02-11', 'keywords': ['room']}]}
'''

from helpers.memory_consolidate import consolidate_memory
consolidate_memory(user_state, client)

print(user_state.global_memory)

'''
{'notes': [{'text': 'For trips shorter than a week, user generally prefers not to check bags.', 'last_update_date': '2025-04-05', 'keywords': ['baggage', 'short_trip']}, {'text': 'User usually prefers aisle seats.', 'last_update_date': '2024-06-25', 'keywords': ['seat_preference']}, {'text': 'User generally likes central, walkable city-center neighborhoods.', 'last_update_date': '2024-02-11', 'keywords': ['neighborhood']}, {'text': 'User generally likes to compare options side-by-side', 'last_update_date': '2023-02-17', 'keywords': ['pricing']}, {'text': 'User prefers high floors', 'last_update_date': '2023-02-11', 'keywords': ['room']}, {'text': 'Prefers vegetarian meals on flights.', 'last_update_date': '2026-02-11', 'keywords': ['dietary', 'flight']}, {'text': 'This trip only: prefers a window seat to sleep.', 'last_update_date': '2026-02-11T', 'keywords': ['seat', 'flight']}]}
'''

