"""
Command-line chat program with multiple independent AI personalities.

Each personality is a separate agent with its own system prompt and its own
conversation history. The active agent is chosen manually with a command.
The language model runs locally through Ollama, so no internet connection or
API key is required once the model has been downloaded.
 
Install Ollama (one time): Download from https://ollama.com

pip install -r requirements.txt

python main.py

"""

# Ollama Python library: sends chat requests to the locally running model
import ollama

# System prompts for each personality, stored in a separate file (prompts.py)
from prompts import PROFESSIONAL, LIFE_TUTOR, LISTENER, COMPANION

# Name of the local model. Must already be downloaded with: ollama pull llama3.2
MODEL = "llama3.2"

# Maps the name typed in the /use command to the matching system prompt.
PERSONALITIES = {
    "professional": PROFESSIONAL,
    "tutor": LIFE_TUTOR,
    "listener": LISTENER,  
    "companion": COMPANION,  
}

# Independent memory per agent.
# Each history is a list of messages in the format the model expects.
# The first message of every list is the system prompt, which defines the
# personality. strip() removes extra whitespace around the triple-quoted text.
histories = {name: [{"role": "system", "content": prompt.strip()}]
             for name, prompt in PERSONALITIES.items()}

# Name of the agent currently selected (None until /use is called)
current = None

# Startup message listing available agents and commands
print("Agents:", ", ".join(PERSONALITIES))
print("Commands: /use <name>, /list, /reset, /quit")

# Main loop: runs until /quit is entered
while True:
    # Read one line of input; the prompt shows the active agent (or "none")
    text = input(f"[{current or 'none'}] > ").strip()

    # Ignore empty input and ask for input again
    if not text:
        continue

    # /quit: exit the loop and end the program
    if text == "/quit":
        break

    # /list: print the names of all available agents
    if text == "/list":
        print("Agents:", ", ".join(PERSONALITIES))
        continue

    # /use <name>: switch the active agent
    if text.startswith("/use "):
        # Everything after "/use " (5 characters) is treated as the agent name
        name = text[5:].strip()
        if name in PERSONALITIES:
            current = name
            print(f"Switched to {name}")
        else:
            print("Unknown agent. Use /list")
        continue

    # /reset: clear the memory of the active agent only
    if text == "/reset":
        if current:
            # Keep only the first message (the system prompt), dropping the rest
            histories[current] = histories[current][:1]  # keep system prompt only
            print(f"{current} memory cleared")
        continue

    # Regular messages require an agent to be selected first
    if current is None:
        print("Pick an agent first with /use <name>")
        continue

    # Add the user message to the active agent's history
    histories[current].append({"role": "user", "content": text})

    # Send the full history to the model so the agent keeps conversation context
    reply = ollama.chat(model=MODEL, messages=histories[current])

    # Extract the text of the model's response
    answer = reply["message"]["content"]

    # Store the response so later messages include it as context
    histories[current].append({"role": "assistant", "content": answer})

    # Display the response with the agent's name
    print(f"\n{current}: {answer}\n")