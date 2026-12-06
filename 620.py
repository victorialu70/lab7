def wrap_in_tag(tag, text):
    return f"<{tag}>{text}</{tag}>"


tag, text = input().split(maxsplit=1)
print(wrap_in_tag(tag, text))
