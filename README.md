# 🔐 Python Password Generator

Generate cryptographically secure passwords from the command line. Uses `secrets` module (CSPRNG).

**Zero dependencies — pure Python stdlib.**

## Usage

```bash
# Default: 16 chars, all character types
python password_generator.py

# Custom length
python password_generator.py --length 24

# Multiple passwords
python password_generator.py --count 10

# No special characters
python password_generator.py --no-symbols --length 20
```

## Output

```
  kR7#mP2&nX9!qL4$  [Excellent]
  Hj3@wF8*bN5!yT2%  [Excellent]
```

## Security

- Uses Python's `secrets` module (cryptographically secure)
- Fisher-Yates shuffle (not `random.shuffle`)
- Guarantees at least one char from each category
- No external dependencies = no supply chain risk

## As a Library

```python
from password_generator import generate_password, check_strength

pw = generate_password(length=20, use_symbols=False)
print(f"{pw} — {check_strength(pw)}")
```

## Related

- [python-email-validator](https://github.com/spinov001-art/python-email-validator) — Validate email addresses
- [awesome-python-automation-2026](https://github.com/spinov001-art/awesome-python-automation-2026) — Automation tools

## License

MIT
