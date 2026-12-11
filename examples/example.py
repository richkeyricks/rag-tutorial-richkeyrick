def cite(chunks):
    return "\n".join(f"[{i+1}] {c}" for i,c in enumerate(chunks))
print(cite(["LUFS target -14"]))
