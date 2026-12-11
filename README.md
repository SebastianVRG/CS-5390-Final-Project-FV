# Adaptive AI Personas: Preferences and Perceived Humanity

[![Python](https://img.shields.io/badge/Python-3.9+-yellow?logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-local%20LLM-black)](https://ollama.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

By Sebastian Vargas and Denisse Saucedo

---

## Summary

Command-line chat program with multiple independent AI personalities
(Professional, Life Tutor, Listener, Companion), running locally with Ollama.
The user chooses which agent answers. The project explores which personality
styles make people more willing to accept an AI and perceive it as human-like.
No internet, API key, or cost is needed after the one-time model download.

---

## Paper and contribution

Based on: Jiang et al., "PersonaLLM: Investigating the Ability of Large
Language Models to Express Personality Traits" (Findings of NAACL, 2024).

The paper assigns personality traits to LLMs through prompting and tests
whether the models consistently express them, and whether people can perceive
those traits in the output.  

Our spin: instead of measuring whether a personality is expressed, we ask
which prompted personalities lead users to accept and humanize the AI more.

## Repository structure

```
repo-name/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── code/       # main.py (chat loop), prompts.py (personality prompts)
├── Poster/  # poster.pdf 
├── report/ # report.pdf
├── data/ # CSV of the survey
├── results/ # Sample output of code
```

---

## Implementation details

- Model: llama3.2 (3B) through Ollama (paper used OpenAI GPT models)
- Library: ollama (Python)
- Design: one system prompt per agent, separate message history per agent,
  manual agent selection
- Data: none; personalities are defined in code/prompts.py
- Changes from the paper: smaller local model, prompt-based personalities
  designed around acceptance rather than Big Five traits
- Limitations: small models follow long prompts loosely.

---
## Commands
- `/list`: show agents
- `/use <name>`: switch agent (e.g. `/use professional`)
- `/reset`: clear current agent's memory
- `/quit`: exit

## How to reproduce

Requirements: Python 3.9+, about 2 GB disk, 8 GB RAM recommended, no GPU.

1. Install Ollama: https://ollama.com
2. Download the model: `ollama pull llama3.2`
3. Create and activate a virtual environment:
   - Windows: `python -m venv .venv` then `.venv\Scripts\Activate.ps1`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `python code/main.py`

Example session:

```
Agents: professional, tutor, listener, companion
Commands: /use <name>, /list, /reset, /quit
[none] > /use educator     
Switched to educator
[educator] > Tell me how to code a basic hello world in java

educator: I'd love to help you with that.

Imagine you're at a small café, and you want to order a simple coffee. You walk up to the counter, 
and the barista greets you with a smile. You say, "Hello, I'd like a simple coffee, please." 
The barista nods and starts brewing your coffee. You wait for a bit, and then you receive a perfectly 
brewed cup of coffee.

Now, let's apply this scenario to coding a "Hello World" in Java.

**Step 1: Open your "coffee shop" (Java IDE)**

To write code in Java, you need an Integrated Development Environment (IDE) like Eclipse, NetBeans, 
or IntelliJ IDEA. Think of it as your "coffee shop" where you can write, run, and test your code.

**Step 2: Create a new project**

Open your IDE, and create a new project by clicking on "File" > "New" > "Java Project" (or similar options). 
This will create a new folder for your project.

**Step 3: Write the "Hello World" code**

In the main file (usually named `Main.java`), type the following code:
```java
public class HelloWorld {
  public static void main(String[] args) {
    System.out.println("Hello, World!");
  }
}


Think of this code like ordering your coffee: you're telling the IDE (the barista) what you want to do. In this case, you want to print "Hello, World!" on the screen.

**Step 4: Run the code**

Now, it's time to run your code! In your IDE, go to "Run" > "Run Main" (or similar options). This will compile and execute your code, and you should see the message "Hello, World!" on the screen.

Congratulations! You've just coded a basic "Hello World" in Java!

How was that? Did I make it easy to understand? Do you have any questions or would you like to learn more about Java?
```



---

## Results & Analysis

 ### All questions summary:

1) **Which model do you prefer?** Across 34 total responses (20 answered only this question and 14 answered all questions), The Professional received 14 votes (8 incomplete + 6 complete), The listener received 12 (8 incomplete + 4 complete), The companion received 7 (3 incomplete + 4 complete), and The Life Tutor received 1 (1 incomplete + 0 complete). 
2) **How often do you interact with AI assistants?** Across 15 responses, 5 interact Daily, 4 a few times a week, 3 rarely, 2 a few times a month, and 1 never.
3) **What is the most important quality you look for in an AI assistant?** Across 15 responses, 10 prioritized fast and accurate answers, 3 clear communication, 1 friendly personality, and 1 emotional understanding.
4) **Would you prefer having access to all four personalities instead of using one generic AI assistant?** Across 15 responses, 10 answered Yes, 4 answered Not Sure, and 1 answered No. 
5) **Do you think changing an AI's personality can improve the overall user experience?** Across 15 responses, 10 answered Yes, 3 answered No, and 2 answered Maybe. 
6) **What matters most when interacting with an AI?** Across 15 responses, 6 chose accuracy and reliability, 5 adaptability to my needs, 2 ease of use, and 2 personality and communication style.
7) **Are you a STEM (Science Technology Engineering and Math) student / worker?** Across 15 responses, 8 answered Yes and 7 answered No.
8) **How human did this agent feel?** Across 15 responses, 6 felt it was slightly human, 6 felt it was mostly human, 2 felt it was completely human, and 1 felt it was not human at all.

### Analysis

1) Most STEM users(8) picked The Professional(5 of 8) and Accuracy as their top priority (4 of 8).
2) The majority of Non-STEM(7) users picked Mostly human(4 of 7), in contrast to STEM users(8), for whom the 
largest share picked Slightly human(4 of 8).
3) Not human at all was picked once, by a STEM user (1 of 8) and Completely human was picked by only non-STEM 
users (2 of 7).
---

## References

- Jiang, H. et al. (2024). PersonaLLM: Investigating the Ability of Large
  Language Models to Express Personality Traits. Findings of NAACL 2024.
  https://arxiv.org/abs/2305.02547
- Ollama: https://ollama.com

---

## Acknowledgements

Developed for [CS-5390 Special Topic Computer Science, UTEP]. 
Thanks for guidance.
