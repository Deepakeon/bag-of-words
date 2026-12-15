---
name: fast-learning
description: >-
  Evidence-based fast-learning workflow for acquiring the technical and product
  skills needed while building a new product—without getting stuck in tutorial
  hell or information overload.
---

# New Product Fast-Learning Skill

Use this workflow whenever you are creating a new product and need to rapidly learn unfamiliar technologies, frameworks, or product skills.

---

## Step 1: Scope One Problem & Prep Just-in-Time
* **Pick one concrete target:** Define the specific product slice or capability you need right now (e.g., *"ship user authentication"* or *"build a working API prototype"*), rather than trying to learn an entire stack upfront.
* **Apply "Just-in-Time" filtering:** Ignore "just-in-case" tutorials. Categorize what you encounter into:
  * **Need to know** (blocks your current build)
  * **Should know** (useful soon)
  * **Nice to know / Edge case** (defer until needed)
* **Map the domain briefly:** Spend a short, bounded prep block identifying the core sub-skills, common beginner traps, and what a minimal working version looks like.
* **Pick a schedule format:** Commit to fixed time blocks (at least 30+ minutes per session) rather than fragmented, ad-hoc dabbling.

---

## Step 2: Lower Cognitive Load with Worked Examples
* **Don't start with blank-slate trial-and-error:** Trying to solve unfamiliar architecture or coding problems from scratch overloads working memory and slows down mental model (schema) building.
* **Study 1–2 worked examples first:** Read a clean reference implementation, starter template, or minimal working example for the exact feature you are building.
* **Chunk before expanding:** Understand the core pattern in isolation before combining multiple new tools or layers at once.

---

## Step 3: Build a Real Sandbox Before You Feel Ready
* **Create a low-stakes sandbox:** Set up a real environment—a GitHub repo, staging app, landing page, or clickable prototype—where things can actually break.
* **Aim for "slightly too hard":** Choose a product task just beyond your current ability (roughly an ~85% success / ~15% failure zone) so the build itself reveals what you need to learn next.
* **Ship ugly first:** Prioritize a working end-to-end slice over premature polish or perfection.

---

## Step 4: Retrieve from Memory & Close the Feedback Loop
* **Diagnose before looking it up:** When you hit a bug, design wall, or AI-generated fix, pause and try to explain *why* it broke—and predict the fix—from memory first.
* **Don't copy-paste blindly (especially with AI):** If you accept a fix without understanding it, the same class of problem will recur. Ask what concept you missed, rewrite the explanation in your own words, or intentionally break a small piece to verify how it behaves.
* **Pair retrieval with corrective feedback:** Immediately check your mental model against error logs, tests, documentation, or user feedback so misconceptions don't stick.

---

## Step 5: Drill Weak Spots in Spaced Sessions
* **Attack what keeps breaking:** Whatever layer you avoid (e.g., deployment, auth, UI, or customer discovery) is your highest-leverage study target. Isolate that bottleneck and run focused, deliberate practice on it.
* **Interleave related tasks:** Once you know the basics of a sub-skill, mix different types of product problems (e.g., alternating backend logic, UI state, and edge-case debugging) so you learn to choose the right tool for each situation.
* **Space your iterations:** Spread practice and review across days or weeks rather than cramming in one marathon session. Revisit tricky concepts a few days later and rebuild or explain them without notes to lock in long-term retention.

---

## Quick Pre-Build Checklist
- [ ] **Current product slice:** What is the single smallest working piece I am building next?
- [ ] **Worked example:** Did I inspect 1–2 working examples before writing from scratch?
- [ ] **Sandbox:** Is this running in a real environment that gives immediate pass/fail feedback?
- [ ] **Retrieval check:** Did I try to diagnose errors from memory before searching or asking AI?
- [ ] **Bottleneck drill:** What broke most often this week, and when is my next spaced session to drill it?
