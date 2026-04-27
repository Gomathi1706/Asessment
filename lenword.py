def lenof_lastword(s):
    words=s.strip().split()
    return len(words[-1])

print((lenof_lastword("Hello World"))