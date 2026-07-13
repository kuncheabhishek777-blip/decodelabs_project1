# RuleBot — Project 1: Rule-Based AI Chatbot
**DecodeLabs Industrial Training Kit | Batch 2026**

A simple rule-based chatbot built with pure Python control flow (no ML). It matches sanitized user input against a dictionary of 70+ predefined intents and returns a fitting response, with a fallback for anything it doesn't recognize.

## How to Run

```bash
python chatbot_expanded.py
```

Type a message and press Enter. Type `bye` (or any exit command below) to end the session.

## Architecture

- **Input Loop:** Runs continuously in a `while True` loop until an exit command is given.
- **Sanitization:** Input is lowercased and stripped of whitespace before matching.
- **Knowledge Base:** A dictionary of 70+ intent → response pairs (O(1) lookup, no if-elif ladder).
- **Fallback:** Unrecognized input returns a default "I do not understand" message.
- **Exit Strategy:** A set of exit commands cleanly breaks the loop.

## Commands / Recognized Phrases

### Greetings
| Command | Response summary |
|---|---|
| `hello` | Greets you back |
| `hi` | Greets you back |
| `hey` | Greets you back |
| `good morning` | Morning greeting |
| `good afternoon` | Afternoon greeting |
| `good evening` | Evening greeting |
| `whats up` | Casual response |
| `yo` | Casual greeting |

### Small Talk / Feelings
| Command | Response summary |
|---|---|
| `how are you` | Bot shares how it's doing |
| `how are you doing` | Bot shares how it's doing |
| `how is it going` | Bot shares how it's doing |
| `are you ok` | Confirms it's running fine |
| `i am fine` | Acknowledges |
| `i am good` | Acknowledges |
| `i am not good` | Sympathetic response |
| `i am sad` | Sympathetic response |
| `i am happy` | Positive acknowledgment |
| `i am tired` | Suggests rest |
| `i am bored` | Suggests trying `joke` or `fact` |

### Bot Identity
| Command | Response summary |
|---|---|
| `what is your name` | Introduces itself as RuleBot |
| `who are you` | Explains it's rule-based |
| `what are you` | Explains how it works |
| `are you a robot` | Confirms it's software |
| `are you human` | Clarifies it's not human |
| `are you real` | Clarifies it's real code |
| `are you alive` | Clarifies it's not alive |
| `who made you` | Credits DecodeLabs internship |
| `who created you` | Credits DecodeLabs internship |

### Capabilities
| Command | Response summary |
|---|---|
| `what can you do` | Lists general capability |
| `what do you do` | Explains matching logic |
| `help` | Lists example commands |
| `commands` | Lists example commands |
| `can you help me` | Offers assistance |
| `can you talk` | Confirms limited conversation ability |
| `do you understand me` | Explains exact-match limitation |
| `do you learn` | Clarifies it's not ML |
| `are you smart` | Self-deprecating honesty |
| `are you ai` | Explains it's basic rule-based AI |

### Gratitude / Politeness
| Command | Response summary |
|---|---|
| `thanks` | You're welcome |
| `thank you` | You're welcome |
| `thank you so much` | You're welcome |
| `appreciate it` | Acknowledges |
| `sorry` | Reassures no worries |
| `please` | Acknowledges politely |

### Farewells / Exit Commands ⚠️ (these end the session)
| Command | Response summary |
|---|---|
| `bye` | Says goodbye, exits |
| `goodbye` | Says goodbye, exits |
| `see you` | Says goodbye, exits |
| `see you later` | Casual goodbye |
| `exit` | Ends session |
| `quit` | Ends session |
| `good night` | Says goodnight, exits |

### Fun / Extras
| Command | Response summary |
|---|---|
| `joke` | Tells a programming joke |
| `tell me a joke` | Tells a programming joke |
| `fact` | Shares a fun fact |
| `tell me a fact` | Shares a fun fact |
| `sing a song` | Declines playfully |
| `what is ai` | Defines Artificial Intelligence |
| `what is python` | Defines Python |
| `what is a chatbot` | Defines chatbot |
| `what is machine learning` | Defines machine learning |

### Utility-Style
| Command | Response summary |
|---|---|
| `what time is it` | Explains it has no live clock |
| `what is the date` | Explains it has no live date |
| `where are you` | Explains it lives in the script |
| `what is your purpose` | States its purpose (Project 1 demo) |
| `why were you made` | Explains learning goal |

### Feedback
| Command | Response summary |
|---|---|
| `you are cool` | Thanks the user |
| `you are smart` | Thanks the user, self-deprecating |
| `you are dumb` | Honest acknowledgment |
| `i love you` | Friendly deflection |
| `good job` | Thanks the user |
| `well done` | Thanks the user |

## Notes

- All matching is **exact phrase match** after sanitization — input must match one of the phrases above exactly (case-insensitive, extra spaces trimmed).
- Anything not in the list above returns the fallback response:
  > "I do not understand. Type 'help' to see what I can respond to."
- Total intents in knowledge base: **71**
