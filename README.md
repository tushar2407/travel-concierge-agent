# Travel Concierge AI

An intelligent, context-aware travel assistant designed to help users plan and book flights, hotels, and travel insurance. This agent is built with sophisticated memory management capabilities that allow it to learn from user interactions and distinguish between long-term preferences and trip-specific needs.

## Features

- **Smart Memory System**:
  - **Global Memory**: Stores long-term preferences (e.g., "usually prefers aisle seats", "vegetarian meal").
  - **Session Memory**: Handles temporary, trip-specific details that override global defaults (e.g., "this trip I want a window seat to sleep").
  - **Memory Consolidation**: Automatically merges relevant session details into long-term memory after a trip is planned.

- **Context Management**:
  - Uses `TrimmingSession` to efficiently manage the context window, keeping the agent focused on the most relevant recent interactions while maintaining access to critical state.

- **Intelligent Tools**:
  - **Memory Hooks**: Automatically saves important user preferences during conversation.
  - **Consolidation Logic**: Uses an LLM-based process to de-duplicate and resolve conflicts in memory notes.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd travel_concierge
    ```

2.  **Install dependencies**:
    This project uses `pyproject.toml`. You can install it in editable mode:
    ```bash
    pip install -e .
    ```
    *Requires Python 3.12+*

3.  **Environment Setup**:
    Create a `.env` file in the root directory and add your OpenAI API key:
    ```env
    OPENAI_API_KEY=your_api_key_here
    ```

## Usage

To start the agent and see a demo of its capabilities, run the main script:

```bash
python main.py
# or
uv run main.py
```

The `main.py` script demonstrates a flow where the agent:
1.  Takes a user request.
2.  Recalls existing preferences.
3.  Adapts to new, conflicting trip-specific instructions.
4.  Consolidates these new insights into its long-term memory.

## Project Structure

- **`main.py`**: The entry point. Initializes the `TravelState`, sets up the `TrimmingSession`, and runs the agent loop.
- **`agent.py`**: Defines the `Travel Concierge` agent, including its specific instructions and how it constructs its prompt using current state and memory.
- **`state.py`**: Defines the data structures for the application, including `TravelState` (user profile, memories, trip history) and `MemoryNote`.
- **`memory_policy.py`**: distinct instructions that guide the agent on how to treat Global vs. Session memory and when to update them.
- **`tools/timming_session.py`**: Implements the `TrimmingSession` class, which manages the conversation history by keeping only the most relevant recent turns.
- **`helpers/memory_consolidate.py`**: The logic for the "end-of-session" process that merges temporary session notes into the permanent global memory interactively.
