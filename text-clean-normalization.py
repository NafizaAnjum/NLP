import re

text = "Hello, this is Dr. Das. My phone number is 01721000123, and my date of birth is 19-11-1980."

# Convert to lowercase
text = text.lower()

# Expand abbreviation
text = re.sub(r'\bdr\.', 'doctor', text)

# Remove punctuation except hyphen
text = re.sub(r'[^\w\s-]', '', text)

# Remove extra whitespace
text = re.sub(r'\s+', ' ', text).strip()

print("Cleaned and Normalized Text:")
print(text)