# CSS Color Token Inspector

Extract CSS hexadecimal colors and `rgb`/`rgba`/`hsl`/`hsla` functional tokens. Reports each occurrence's line and column plus frequency counts. CSS comments and quoted strings are ignored. This is a lexical inventory; it does not validate whether a token's color value is in range.

```powershell
python css_color_token_inspector.py styles.css
```

Requires Python 3.10+; standard library only. Run tests with `python -m unittest discover -s tests -v`.
