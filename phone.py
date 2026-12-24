"""Coaching phone formats shared by the HTML form and submission endpoint."""

LOCAL = r"[0-9]{3}[ \-]?[0-9]{4}"
AREA = r"(?:\([0-9]{3}\)|[0-9]{3})"
NORTH_AMERICAN = rf"(?:(?:\+?1[ \-]?)?{AREA}[ \-]?)?{LOCAL}"
# Count international digits separately from their grouping and punctuation.
INTERNATIONAL = (r"\+(?=(?:[^0-9]*[0-9]){7,15} *$)"
                 r"[2-9][0-9]*(?:[ \-][0-9]+|[ \-]?\([0-9]+\)[0-9]*)*")
PHONE_PATTERN = rf" *(?:(?:{NORTH_AMERICAN}|{INTERNATIONAL}) *)?"
PHONE_HINT = "Enter a phone number like (417) 555-0123. For international numbers, include + and the country code."
