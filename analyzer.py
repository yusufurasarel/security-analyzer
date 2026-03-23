# FUNCTION analyze_input(user_input)

# INITIALIZE empty list called found_issues
# FOR each pattern in SUSPICIOUS_PATTERNS DO
# IF pattern exists in user_input (case-insensitive) THEN
# ADD pattern to found_issues
# END IF
# END FOR
# user_input matches SQL regex pattern THEN
# ADD "SQL_PATTERN" to found_issues
# END IF
# IF user_input matches script regex pattern THEN
# ADD "SCRIPT_PATTERN" to found_issues
# END IF
# REMOVE duplicate values from found_issues
# RETURN found_issues
# END FUNCTION


import re
from patterns import SUSPICIOUS_PATTERNS


def analyze_input(user_input):
    found = []

    # # Simple pattern checking
    for pattern in SUSPICIOUS_PATTERNS:
        if pattern.lower() in user_input.lower():
            found.append(pattern)

    # Capturing SQL-like patterns with Regex.
    if re.search(r"(SELECT|DROP|INSERT|DELETE).*", user_input, re.IGNORECASE):
        found.append("SQL_PATTERN")

    # Capturing script tags with Regex.
    if re.search(r"<script>.*</script>", user_input, re.IGNORECASE):
        found.append("SCRIPT_PATTERN")

    # duplicate cleaner
    found = list(set(found))

    return found
