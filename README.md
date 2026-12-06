# dead-link-checker

## The problem
A document or README links to pages that moved or disappeared, and you only find out when a reader clicks one.

## What it does
Extracts every link from a Markdown file, checks each one, and reports the dead links with their line numbers. It checks several links in parallel and prints a final count.

## Requirements
- Python 3.8+
- Standard library only
- Internet access

## Usage
```bash
python3 dead-link-checker.py <markdown-file>
```

## Example
```bash
python3 dead-link-checker.py README.md
```

## Example output
```
Checking 3 link(s) ...
  line 12: [404] https://example.com/old-page

1 dead link(s) out of 3.
```

## License
MIT
