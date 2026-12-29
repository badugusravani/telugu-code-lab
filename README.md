# Telugu Code Lab · తెలుగు కోడ్ ల్యాబ్
[![first-timers-only](https://img.shields.io/badge/first--timers--only-friendly-blue.svg?style=flat-square)](https://www.firsttimersonly.com/)

A free, MIT-licensed, auto-graded **Python + SQL practice lab** for Telugu-speaking students and freshers. Every exercise is explained in **English and తెలుగు**, uses a familiar Indian context (kirana shop, hostel mess, bus pass, cricket scorecard, canteen), and runs locally using **only the Python standard library** — no `pip install` needed to practise!

తెలుగు మాట్లాడే విద్యార్థులు మరియు ఫ్రెషర్ల కోసం ఉచిత, ఆటో-గ్రేడెడ్ **Python + SQL ప్రాక్టీస్ ల్యాబ్**. ప్రతి ఎక్సర్‌సైజ్ **ఇంగ్లీష్ మరియు తెలుగులో** వివరించబడింది. ప్రాక్టీస్ చేయడానికి ఎలాంటి అదనపు ప్యాకేజీలు ఇన్‌స్టాల్ చేయాల్సిన అవసరం లేదు.

## Quick Start (Learners)

Requires **Python 3.11+**. No third-party packages are needed to practise.

```bash
git clone https://github.com/badugusravani/telugu-code-lab.git
cd telugu-code-lab

# Run directly with PYTHONPATH=src (zero install needed!)
PYTHONPATH=src python3 -m telugu_code_lab.cli list
PYTHONPATH=src python3 -m telugu_code_lab.cli show kirana-shop-bill --te
PYTHONPATH=src python3 -m telugu_code_lab.cli hint kirana-shop-bill --te

# Copy a starter file, solve it, and check your answer:
cp exercises/python/kirana-shop-bill/starter.py my_bill.py
PYTHONPATH=src python3 -m telugu_code_lab.cli check kirana-shop-bill my_bill.py
```

For SQL exercises, copy `starter.sql`, edit your query, and run:

```bash
cp exercises/sql/canteen-orders/starter.sql my_orders.sql
PYTHONPATH=src python3 -m telugu_code_lab.cli check canteen-orders my_orders.sql
```

> **Safety note:** The Python grader runs the file you pass to `check` inside a local subprocess with a timeout. SQL queries run on a throwaway in-memory SQLite database. **Only run `check` on code you wrote or trust.**

## CLI Commands

| Command | What it does |
| --- | --- |
| `list [--track python\|sql] [--difficulty easy\|medium\|hard] [--te]` | Shows exercises and your local completion state (`[x]` / `[ ]`) |
| `show <slug> [--te]` | Displays the problem statement (English by default, `--te` for Telugu) |
| `check <slug> <file> [--timeout N]` | Grades your `.py` or `.sql` file with helpful diffs |
| `hint <slug> [--te] [--reset]` | Reveals hints one at a time, plus the common mistake at the end |

## Exercise Index

<!-- EXERCISE_INDEX_START -->
| Track | Level | Slug | Title (English / తెలుగు) | Concepts | Author |
| --- | --- | --- | --- | --- | --- |
| `python` | `easy` | `clean-student-names` | Clean Student Name List / విద్యార్థుల పేర్ల జాబితాను శుభ్రపరచడం | strings, strip, split, title, loops | @aitalkstelugu-ai |
| `python` | `easy` | `college-club-members` | College Club Membership Set Operations / కళాశాల క్లబ్ సభ్యత్వ సెట్ ఆపరేషన్లు | sets, intersection, union, difference | @neelamsanthoshkumar |
| `python` | `easy` | `hostel-mess-split` | Hostel Mess Expense Split / హాస్టల్ మెస్ ఖర్చుల విభజన | dictionaries, rounding, loops | @badugusravani |
| `python` | `easy` | `kirana-shop-bill` | Kirana Shop Bill Total with Discount / కిరాణా షాప్ బిల్లు మొత్తం మరియు డిస్కౌంట్ | functions, conditionals, arithmetic | @badugusravani |
| `python` | `medium` | `cricket-scorecard` | Cricket Scorecard Top Scorer and Strike Rate / క్రికెట్ స్కోర్‌కార్డ్ టాప్ స్కోరర్ మరియు స్ట్రైక్ రేట్ | sorting, aggregation, dictionaries | @badugusravani |
| `python` | `hard` | `upi-wallet-account` | UPI Wallet Account Class (OOP) / UPI వాలెట్ ఖాతా క్లాస్ (OOP) | oop, classes, methods, state-validation, exceptions | @manho-oman |
| `sql` | `easy` | `canteen-orders` | Canteen Orders: Total Spent per Student / క్యాంటీన్ ఆర్డర్లు: ప్రతి విద్యార్థి మొత్తం ఖర్చు | GROUP BY, SUM, ORDER BY | @badugusravani |
| `sql` | `medium` | `bus-pass-renewals` | Bus Pass Renewals Expiring This Month / ఈ నెలలో గడువు ముగిసే బస్ పాస్ రెన్యువల్స్ | JOIN, dates, filtering | @badugusravani |

*Total exercises: 8*
<!-- EXERCISE_INDEX_END -->

To regenerate this table after adding exercises:

```bash
python3 tools/build_index.py
```

## Contributing

Want to add a new bilingual Python or SQL exercise and get credited here? Read [CONTRIBUTING.md](CONTRIBUTING.md) for a step-by-step guide written for first-time open-source contributors.

## Contributors

Merged external contributors will be credited here as pull requests are reviewed and merged.

- `@badugusravani` (maintainer & seed exercises)
- `@neelamsanthoshkumar` (`college-club-members`, test-suite fix)
- `@manho-oman` (`upi-wallet-account`)
- `@aitalkstelugu-ai` (`clean-student-names`)

## License

MIT License — see [LICENSE](LICENSE).
