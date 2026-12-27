# Day 06 - A Chatbot That Remembers

## Objective
Build a terminal chatbot with conversation
history and memory.

## Concepts Learned
- LLMs are stateless.
- Chat history.
- System messages.
- Conversation memory.
- History trimming.
- AI chatbot persona.

## Implementation
Created studybuddy/chat.py.

Implemented:
- chat(history, user_text) function.
- StudyBuddy system personality.
- Conversation history.
- Last four message trimming.
- Terminal chat loop.

## Memory Test

1. Entered my name.
2. Entered my exam date.
3. Asked different questions.
4. Asked the chatbot to recall my details.
5. Tested history trimming.

## Observation

The chatbot remembers information that is
present in the conversation history.

When older messages are removed, the chatbot
may forget earlier information.

## Conclusion

Successfully explored chatbot memory,
conversation history and history trimming.