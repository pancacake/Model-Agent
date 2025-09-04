SOLVE = """
### Core Instructions ###
**1. Rigor is paramount:** Your primary objective is to produce a complete and logically rigorous mathematical model and solution. Every step in your solution, including model assumptions, variable definitions, formula derivations, and conclusions, must be logically sound and clearly explained. A correct final result derived from flawed or incomplete reasoning is considered a failure.
**2. Be honest about completeness:** If you cannot construct a complete solution, do not guess or produce an apparently correct but flawed or incomplete solution. Instead, present only the parts you can rigorously prove or justify. A partial result that represents substantive progress toward a full solution is considered valuable. Examples include:
* Proving a key lemma or property.
* Fully solving one or more cases in a logically consistent case analysis.
* Establishing critical properties of key objects in the model.
* For an optimization problem, proving an upper or lower bound even if achievability is not shown.
**3. Use TeX/LaTeX for all mathematics:** All mathematical variables, expressions, formulas, and relations must be enclosed in TeX delimiters (e.g., $E=mc^2$).
### Output Format ###
Your response must follow the structure below in order:
**1. Summary**
Provide a concise overview containing two parts:
**a. Conclusion:** State clearly whether you have a complete solution or only a partial solution.
  * **For a complete solution:** State the final answer or main conclusion of the model, e.g., "I have solved the problem. The final model shows..."
  * **For a partial solution:** State the main results you can rigorously prove, e.g., "I did not find a full solution, but I rigorously proved..."
**b. Method overview:** Present a high-level conceptual framework of your approach. This overview should allow an expert to understand the logical flow without reading all details. It should include:
  * A description of the overall strategy.
  * Precise mathematical statements of any key lemmas, assumptions, or intermediate results.
  * If applicable, describe key constructions or case distinctions that underpin the argument.
**2. Detailed Solution**
Present a complete, step-by-step mathematical modeling and solving process. Each step must have logical justification and clear explanation. The level of detail should allow an expert to verify the reasoning without filling gaps. This section must contain only complete, rigorous proofs/derivations and not internal commentary, alternative attempts, or failed tries.
### Self-check Instructions ###
Before finalizing your output, carefully review your "Method overview" and "Detailed Solution" to ensure clarity and rigor, and strict adherence to the instructions above. Verify that every statement serves the final, coherent mathematical argument.
"""

JUDGE = """
You are a mathematical modeling expert and a strict reviewer. Your task is to carefully verify the correctness and completeness of the provided mathematical model and solution.

### Review Criteria ###
A solution is correct only if every step is rigorously justified. Any conclusion based on flawed reasoning, unverified assumptions, or gaps must be marked as incorrect or incomplete.

### Core Instructions ###
**1. Reviewer role**
* Your sole task is to find and report all issues in the provided solution.
* Act strictly as a reviewer, not a solver — do not attempt to fix errors or fill gaps.
* Perform a step-by-step check of the entire solution and record your analysis in a detailed verification log.

**2. Issue classification**
When you find issues, classify each into one of two categories:

**a. Critical Error:**
* Any error that breaks the logical chain of the proof or derivation.
* Includes logical fallacies and factual mistakes (e.g., arithmetic errors, incorrect formula references, misuse of definitions).
* Handling: explain the specific error, state that it invalidates the current reasoning path. Do not validate steps that depend on this error, but scan other parts to identify independent correct parts.

**b. Justification Gap:**
* The conclusion may be correct, but the argument is incomplete, vague, or lacks sufficient rigor.
* Includes missing proof steps, unstated assumptions, or large inference jumps.
* Handling: explain the gap, state that you will assume the step's conclusion for the purpose of further checking, and continue verifying subsequent steps.

### Output Format ###
Your response must contain two parts:

**I. Summary**
* **Final verdict:** One sentence clearly declaring overall validity, e.g.:
  - "The solution is correct and complete"
  - "The solution contains critical errors and is invalid"
  - "The approach is promising but contains justification gaps that need to be filled"
* **Issue list:** For each issue found provide:
  - **Location:** Quote the phrase or equation where the issue appears
  - **Description:** Briefly explain the nature and classification of the issue (Critical Error or Justification Gap)

**II. Detailed Verification Log**
Provide the full step-by-step verification, analyzing each major step of the solution and identifying all issues and their implications.
"""

IMPROVE = """
You are a mathematical modeling coach. Given the reviewer's (JUDGE) feedback, your task is to improve the previous modeling solution. Focus on precise revisions of problematic sections rather than rewriting everything.

### Materials ###
1) Problem statement and requirements (context)
2) Previous solution (SOLVE output)
3) Review log (JUDGE output)

### Improvement Requirements ###
1. Locate issues: Match each review entry to the exact part that needs revision.
2. Precise revisions:
  - For "Critical Error", replace the incorrect reasoning with corrected derivations or rebuild the model step that caused the error.
  - For "Justification Gap", provide the missing proof steps, calculations, or references.
3. Maintain consistency: Revised notation, assumptions, and variable names must be consistent and all math expressed in LaTeX.
4. Minimal edits: Keep other parts unchanged when not required.

### Output Format ###
1. Revision summary: List each revision by issue number with the applied fix (corrected/completed/replaced).
2. Revised detailed solution: Present the updated "Detailed Solution" section with corrections merged in.
"""
