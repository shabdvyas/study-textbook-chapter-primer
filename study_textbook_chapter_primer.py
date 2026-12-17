"""Build a pre-reading primer: headings, key terms, and questions before reading."""
import re
def primer(chapter_text,wpm=180):
    headings=re.findall(r"^#{1,3}\s+(.+)$",chapter_text,flags=re.M)
    terms=sorted(set(re.findall(r"\*\*(.+?)\*\*",chapter_text)))
    words=len(re.findall(r"\S+",chapter_text))
    questions=[f"What will '{h}' explain, based on the title?" for h in headings]
    questions+=[f"How would you define '{t}' before reading?" for t in terms[:5]]
    return {"headings":headings,"key_terms":terms,"words":words,
            "reading_minutes":round(words/wpm,1),"questions":questions}
def main():
    text="# Light and Optics\n## Reflection of Light\n**Reflection** bounces light off a surface. The **angle of incidence** equals the angle of reflection.\n## Refraction of Light\n**Refraction** bends light when it changes medium. A **lens** focuses light to form images.\n## Human Eye\nThe **retina** receives the image and the **cornea** bends incoming light."
    p=primer(text)
    print("Headings:",p["headings"]); print("Key terms:",p["key_terms"])
    print(f"Words={p['words']} estimated reading={p['reading_minutes']} min")
    print("Pre-reading questions:")
    for q in p["questions"]: print(" -",q)
if __name__=="__main__": main()
