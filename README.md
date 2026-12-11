# clock-lint

A test that calls datetime.now() or time.time() will pass today and fail next week. clock-lint prints the line.

```
python clock-lint.py test_a.py
```

```
clock-lint: test_a.py:2 datetime.now
```

Exit code is 1 when a call is found outside a comment. It does not run the test. A clock passed in as an argument is not flagged.

```
python test_clock-lint.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): datetime.utcnow, and scanning a directory.
