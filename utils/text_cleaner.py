# # def clean_text(text):
# #     if not text:
# #         return text

# #     replacements = [
# #         ("**", ""),
# #         ("###", ""),
# #         ("##", ""),
# #         ("*", ""),
# #         ("---", "")
# #     ]

# #     for old, new in replacements:
# #         text = text.replace(old, new)

# #     return text.strip()
# import re

# def clean_text(text):
#     if not text:
#         return text

#     # Remove markdown bold/italic
#     text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
#     text = re.sub(r"\*(.*?)\*", r"\1", text)

#     # Remove bullet points
#     text = re.sub(r"^\s*[-•]\s*", "", text, flags=re.MULTILINE)

#     return text.strip()
def clean_text(text):
    if not text:
        return text

    replacements = [
        ("```json", ""),   # remove json code fence
        ("```", ""),       # remove code fence
        ("**", ""),
        ("###", ""),
        ("##", ""),
        ("*", ""),
        ("---", "")
    ]

    for old, new in replacements:
        text = text.replace(old, new)

    return text.strip()
