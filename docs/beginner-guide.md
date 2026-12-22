# Beginner Guide: Your First Pull Request on Telugu Code Lab

Never opened a GitHub PR before? No problem! Follow these 7 simple steps — it takes about 30–60 minutes from start to finish.

1. **Pick an issue.** Go to **Issues** and find an unclaimed `good first issue`. Comment: *"Hi, I'd like to work on this exercise!"* Wait until it's assigned to you.
2. **Fork the repo.** Click the **Fork** button at the top right of the repository page. Now you have your own copy at `github.com/<your-username>/telugu-code-lab`.
3. **Clone your fork and make a branch:**
   ```bash
   git clone https://github.com/<your-username>/telugu-code-lab.git
   cd telugu-code-lab
   git checkout -b add-<slug>
   ```
4. **Copy the template:**
   - Python: `cp -r templates/exercise/python exercises/python/<slug>`
   - SQL: `cp -r templates/exercise/sql exercises/sql/<slug>`
5. **Write your own exercise** in all 6 files:
   - `metadata.json` (put your real GitHub username in `author_github`)
   - `problem.en.md` and `problem.te.md` (use fictional names/data only!)
   - `starter.py`/`starter.sql`, `solution.py`/`solution.sql`, and `test_solution.py`/`schema.sql`
   - Include at least **2 edge cases**, **2 hints**, and **1 common mistake** in both languages.
6. **Run the checks locally:**
   ```bash
   python3 -m pip install -r requirements-dev.txt
   ruff check src tests tools exercises
   python3 tools/validate_exercises.py
   pytest -v
   ```
   Fix any errors until everything says passed!
7. **Push and open your PR:**
   ```bash
   git add exercises/<track>/<slug>
   git commit -m "Add <track> exercise: <slug>"
   git push origin add-<slug>
   ```
   Go to GitHub, click **Compare & pull request**, fill in the checklist, be honest in the **AI Assistance Disclosure** box, and submit!

**Important:** Write and understand your own solution. If you get stuck, ask in the issue comments — asking questions is encouraged!
