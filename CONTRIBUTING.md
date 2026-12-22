# Contributing to Telugu Code Lab

Thank you for helping Telugu-speaking students learn Python and SQL! Every exercise you contribute is reviewed for originality, clarity, bilingual quality, and automated test coverage.

## తెలుగు సారాంశం (Quick Telugu Summary)

1. `docs/issue-backlog.md` లేదా GitHub **Issues** లో ఇంకా ఎవరూ తీసుకోని `good first issue` ను ఎంచుకొని కామెంట్ చేయండి.
2. ఈ రిపోజిటరీని **Fork** చేసి, మీ కంప్యూటర్‌లో **Clone** చేసి, కొత్త **branch** సృష్టించండి.
3. `templates/exercise/python/` లేదా `templates/exercise/sql/` ఫోల్డర్‌ను `exercises/<track>/<slug>/` లోకి కాపీ చేయండి.
4. మీ స్వంత ఒరిజినల్ ప్రశ్నను **ఇంగ్లీష్ + తెలుగులో**, స్టార్టర్ ఫైల్, సొల్యూషన్ మరియు టెస్టులతో నింపండి (కల్పిత డేటా మాత్రమే!).
5. మీ కంప్యూటర్‌లో `ruff`, `validate_exercises.py`, `pytest` రన్ చేసి అన్నీ పాస్ అయ్యేలా చూడండి.
6. Pull Request (PR) ఓపెన్ చేసి, AI వాడితే నిజాయితీగా డిస్‌క్లోజ్ చేయండి మరియు రివ్యూ కామెంట్లకు స్పందించండి.

## Step-by-Step Guide (First-Time Contributors)

### 1. Claim an issue
Open the **Issues** tab, pick an unclaimed `good first issue`, and comment that you'd like to work on it. Wait for the maintainer to assign it to you. **One open exercise PR per contributor at a time.**

### 2. Fork & clone the repository
Click **Fork** on GitHub, then clone **your fork**:

```bash
git clone https://github.com/<your-username>/telugu-code-lab.git
cd telugu-code-lab
git checkout -b add-<your-slug>
```

### 3. Copy the exercise template
- For Python:
  ```bash
  cp -r templates/exercise/python exercises/python/<your-slug>
  ```
- For SQL:
  ```bash
  cp -r templates/exercise/sql exercises/sql/<your-slug>
  ```

### 4. Fill in all required files
- `metadata.json`: all required fields (`slug`, `title_en`, `title_te`, `track`, `difficulty`, `concepts`, `author_github`, at least 2 `hints_en`, at least 2 `hints_te`, `common_mistake_en`, `common_mistake_te`). For SQL, also include `order_matters` and `expected_result`.
- `problem.en.md` and `problem.te.md`: simple, clear English and proper Telugu script. Remove any `TODO_REPLACE` marker! If you are unsure about a Telugu word or phrasing, note it in your PR so a native speaker can review it.
- `starter.py` / `starter.sql`: clear `# TODO` or `-- TODO` comment and function/query signature.
- `solution.py` / `solution.sql`: clean, readable reference solution that you wrote and understand.
- `test_solution.py` (Python) or `schema.sql` + `expected_result` (SQL): cover normal cases and **at least 2 edge cases**.

### 5. Check your work locally
Install dev tools once:

```bash
python3 -m pip install -r requirements-dev.txt
```

Run all three CI checks:

```bash
ruff check src tests tools exercises
python3 tools/validate_exercises.py
pytest -v
```

### 6. Commit, push, and open a PR
```bash
git add exercises/<track>/<your-slug>
git commit -m "Add <track> exercise: <your-slug>"
git push origin add-<your-slug>
```

Open a Pull Request against `main` using the PR template. Fill in every checklist item, write a short explanation of your solution in your own words, and complete the **AI Assistance Disclosure** section honestly.

## Rules & Honesty Policy

- **Original work only.** Never copy problems, wording, or datasets from LeetCode, HackerRank, courses, or other repos.
- **Fictional data only.** Never include real phone numbers, emails, Aadhaar/PAN numbers, or credentials.
- **AI disclosure.** AI assistance is allowed **only if** you personally understand every line of code, test it locally, verify the Telugu wording, can explain it during review, and disclose how you used AI in the PR template.
- **One person, one account.** No alt accounts, no bot PRs, and no name-only / typo-only / whitespace PRs.
- **Keep it welcoming.** Follow our [Code of Conduct](CODE_OF_CONDUCT.md).
