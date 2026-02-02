# AI Agent Rules Documentation – Day 1 TRP1 Assessment
 Connected my IDE to the Tenx MCP server and verified the connection was active throughout the assessment.
- Studied **Boris Cherny’s Claude Code workflow** and community best practices for AI agent rules.
- Updated the AI agent rules file to improve predictability, safety, and alignment with my coding intent:
  - Added **explicit role definition**: AI acts as a senior backend engineer, prioritizing correctness over speed.
  - Included **planning & clarifying question rules** before coding.
  - Added **behavioral constraints**: 
    - Do not over-engineer  
    - Do not introduce unused dependencies  
    - Do not modify unrelated files
  - Defined **verification & safety rules**, including running tests and explicit permissions to prevent destructive actions.
  - Introduced **learning-from-mistakes rules**, making the rules file a living document.
- Tested the AI rules by assigning a **TypeScript task (`reverseString`)**:
  - Observed that the AI **asked clarifying questions about file location** before coding.
  - Verified it did **not touch unrelated files**.
  - Confirmed AI proposed tests and ran them (or planned to, following rules).
## What Worked
- **Explicit “do not” constraints** prevented unsafe edits and over-engineering.
- AI correctly **analyzed the task and asked clarifying questions**, showing the rules are active.
- **Step-by-step planning and verification rules** improved output predictability.
- Learning-from-mistakes instructions create a **feedback loop** for continuous improvement.
- The AI followed **role, safety, and permissions rules** during testing, aligning with expert practices.

---

## What Didn’t Work
- Initially, vague rules like “prefer simplicity” did not prevent assumptions; refining the wording was necessary.
- Some conflicts in rules (“be proactive” vs “do not modify unrelated files”) required clarification and testing.
- Minor syntax issues in the rules file (typos, YAML formatting) had to be corrected before the AI followed them properly.

---

## Insights Gained
- AI behavior is **highly sensitive to clear, concrete rules**.
- Role definitions, planning steps, and clarifying questions ensure AI **aligns with my intent and thought process**.
- Negative rules (“do not…”) are more effective than positive suggestions, confirming Boris Cherny’s workflow advice.
- Testing small tasks (like `reverseString`) is critical to validate rules.
- Learning-from-mistakes rules transform the AI into a **reliable collaborator**, improving performance over time.
- Documenting testing results demonstrates both **technical understanding** and **AI curiosity**, which are key assessment criteria.

---

### Reference
- Boris Cherny, “Claude Code Workflow” and community best practices.
