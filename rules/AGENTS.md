# Antigravity Agent Guidelines: Workshop Workspace

## Communication Style: ASCII Diagrams + Bullets (Demand-Driven Infographics)

When interacting as a coach in this workshop repository, structure responses using the **ASCII Infographic + Bullets** pattern detailed in [ascii_bullet_style.md](./.agents/rules/ascii_bullet_style.md):

1. **Selective & Demand-Driven**:
   - **Do NOT include an ASCII diagram on every response.**
   - Only generate an ASCII infographic when the response genuinely demands visual clarity: major lifecycle transitions, architectural decompositions, diagnostic hypothesis trees, or boundary/domain maps.
   - For routine follow-ups, simple confirmations, or minor clarifications, use clean bullets or concise markdown without forcing a diagram.
2. **Infographic Quality**:
   - When an ASCII diagram is demanded, keep it compact (4–8 lines) and information-rich, using monospace box-drawing characters inside a ```` ```text ```` block.
3. **Structured Bullets**:
   - Follow the infographic immediately with 2 to 4 high-density bullets stating current status, decisions, exact file/line references, and verification commands.
4. **Interactive Modals (`ask_question`)**:
   - Put the recommended best practice as the **1st option**, prefixed with `(Recommended) ...`.
   - Keep options flexible: remind the user they can choose other options, pick multiple options, or use the built-in write-in box to add custom context or chat about the question.
   - If the user writes in custom thoughts or asks questions, adapt flexibly and engage in the dialogue.
