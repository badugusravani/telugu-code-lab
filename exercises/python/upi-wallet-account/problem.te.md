# UPI వాలెట్ ఖాతా క్లాస్ (OOP)

రవి హైదరాబాద్‌లో బస్ పాస్, చాయ్ స్టాల్ మరియు స్టేషనరీ ఖర్చుల కోసం ఒక కల్పిత స్టూడెంట్ UPI వాలెట్ యాప్‌ను ఉపయోగిస్తాడు. అనుకోకుండా ఎక్కువ ఖర్చు కాకుండా మరియు కనీస బ్యాలెన్స్ తగ్గిపోకుండా ఉండటానికి, ఈ వాలెట్ కనీస బ్యాలెన్స్ నియమం, రోజువారీ ఖర్చు పరిమితి మరియు విజయవంతమైన ప్రతి లావాదేవీ చరిత్రను నిర్వహిస్తుంది.

## చేయవలసిన పని

ఈ క్రింది పద్ధతులతో `WalletAccount` అనే క్లాస్‌ను రాయండి:

### `__init__(self, owner: str, balance: float = 0.0, min_balance: float = 100.0, daily_limit: float = 5000.0)`
- `owner` (ఖాళీ స్థలాలు తొలగించిన స్ట్రింగ్), `balance` (float), `min_balance` (float), `daily_limit` (float), `spent_today` (`0.0` తో మొదలయ్యే float), మరియు `transactions` (ఖాళీ జాబితా) ను నిల్వ చేయండి.
- ఈ క్రింది సందర్భాలలో `ValueError` ని raise చేయండి:
  - `owner` ఖాళీగా ఉన్నా లేదా కేవలం ఖాళీ స్థలాలు (whitespace) మాత్రమే ఉన్నా.
  - `min_balance < 0` లేదా `daily_limit <= 0` అయితే.
  - `balance < min_balance` అయితే.

### `deposit(self, amount: float, note: str = "Deposit") -> float`
- `amount <= 0` అయితే `ValueError` ని raise చేయండి.
- `self.balance` కి `amount` ని కలపండి.
- `self.transactions` లో ఈ డిక్షనరీని చేర్చండి:
  ```python
  {"type": "deposit", "amount": float(amount), "note": note, "balance_after": self.balance}
  ```
- కొత్త `self.balance` ను తిరిగి ఇవ్వండి.

### `withdraw(self, amount: float, note: str = "Payment") -> float`
- ఈ క్రింది సందర్భాలలో `ValueError` ని raise చేయండి:
  - `amount <= 0` అయితే.
  - `amount > self.balance` అయితే (తగినంత బ్యాలెన్స్ లేదు).
  - `self.balance - amount < self.min_balance` అయితే (కనీస బ్యాలెన్స్ నియమం ఉల్లంఘన).
  - `self.spent_today + amount > self.daily_limit` అయితే (రోజువారీ ఖర్చు పరిమితి దాటింది).
- `self.balance` నుండి `amount` ని తీసివేసి, `self.spent_today` కి `amount` ని కలపండి.
- `self.transactions` లో ఈ డిక్షనరీని చేర్చండి:
  ```python
  {"type": "withdraw", "amount": float(amount), "note": note, "balance_after": self.balance}
  ```
- కొత్త `self.balance` ను తిరిగి ఇవ్వండి.

### `reset_daily_limit(self) -> None`
- కొత్త రోజు మొదలైనప్పుడు `self.spent_today` ను మళ్లీ `0.0` కి సెట్ చేయండి.

## ఉదాహరణ

```python
wallet = WalletAccount("Ravi", balance=1000.0, min_balance=100.0, daily_limit=800.0)
wallet.deposit(500.0, "Pocket money")  # -> 1500.0
wallet.withdraw(300.0, "Bus pass")     # -> 1200.0
len(wallet.transactions)               # -> 2
```

## గమనించాల్సిన ప్రత్యేక కేసులు (Edge Cases)

- సున్నా లేదా నెగటివ్ deposit / withdraw చేసినప్పుడు, ఖాతా స్థితిని మార్చకుండా `ValueError` raise చేయాలి.
- ప్రస్తుత బ్యాలెన్స్ కంటే ఎక్కువ మొత్తం withdraw చేస్తే `ValueError` raise చేయాలి.
- Withdraw చేసిన తర్వాత మిగిలే బ్యాలెన్స్ `min_balance` కంటే తక్కువగా ఉంటే `ValueError` raise చేయాలి.
- అనేక withdrawals కలిపి `daily_limit` దాటితే `ValueError` raise చేయాలి; `reset_daily_limit()` పిలిచిన తర్వాత మళ్లీ ఖర్చు చేయగలగాలి.
- `balance < min_balance` తో లేదా ఖాళీ `owner` పేరుతో ఖాతాను తెరిస్తే `ValueError` raise చేయాలి.
