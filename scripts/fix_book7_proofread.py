import pathlib, re
book = pathlib.Path('novels/the-unsinking-book-7')
def sub(p, old, new):
    t = p.read_text(encoding='utf-8')
    assert t.count(old) == 1, (p.name, old, t.count(old))
    p.write_text(t.replace(old, new), encoding='utf-8')
def ch(n, old, new):
    sub(book / f'chapters/chapter_{n:02d}.md', old, new)
ch(6, "He considered the foot of the frame where his knee was.", "He considered his knee.")
ch(6, "It was the sort of cheerfulness that goes", "It was the cheerfulness that goes")
ch(7, "with a sort of lid of flags on top", "with a lid of flags on top")
ch(9, "since before the frost", "since midwinter")
ch(18, "who was being dragged on her blanket by Tobin and objecting", "who was being carried on her blanket between Tobin and Ferrow and objecting")
ch(20, "Since he is so particular,", "Since he is so fussy,")
ch(22, "It's four crusts' worth of difference to her whether you've written it or not.", "It makes no difference to anybody whether you meant it.")
ch(28, "at a kind of hopping gallop", "at a hopping gallop")
ch(31, "He had no chisel; he had laid it down at the pillar and left it lying. But", "He had no chisel of his own. But")
ch(31, "he had said no blades, and he would not drag", "he would not drag")
ch(33, "I had wiped the other off with my sleeve.", "It had turned out to be Tobin's, and I had wiped it off with my sleeve.")
ch(34, "# Chapter 34: To Your Face", "# Chapter 34: All of Them")
ch(36, "\"It's been one since yesterday,\"", "\"It's been one since the ledge,\"")
spell = {'colour':'color','honour':'honor','neighbour':'neighbor','favour':'favor','levelled':'leveled','travelled':'traveled','traveller':'traveler','travelling':'traveling','swivelled':'swiveled','plough':'plow','itemise':'itemize','towards':'toward'}
pat = re.compile(r'\b(' + '|'.join(spell) + r')(?=(s|ed|ing)?\b)', re.I)
def us(m):
    w = spell[m.group(1).lower()]
    return w.capitalize() if m.group(1)[0].isupper() else w
for p in sorted((book / 'chapters').glob('chapter_*.md')):
    p.write_text(pat.sub(us, p.read_text(encoding='utf-8')), encoding='utf-8')
notes = {
 6:'FIXED: "the foot of the frame" (no frame there); "sort of".', 7:'FIXED: "sort of".', 9:'FIXED: the biscuits were at midwinter, so not "before the frost".',
 18:'FIXED: two bearers carry the blanket, as at the end of ch.17.', 20:'FIXED: banned "particular".', 22:'FIXED: Emrys named four crusts before the pack was opened.',
 28:'FIXED: "kind of".', 31:'FIXED: the chisel left at the pillar was Tobin\'s, not Ferrow\'s own; the no-blades term had ended at the Floor.',
 33:'FIXED: "the other" read as the jar mark; the mark wiped off was Tobin\'s.', 34:'FIXED: title repeated ch.29; now "All of Them".',
 36:'FIXED: the knock went to one on the ledge, not yesterday.'}
log = "\n## Ch.6 to 36 (independent read in order, 2026-12-28 IST, chat session, Claude Sonnet 5.6)\n\n"
for n in range(6, 37):
    log += f"ch.{n:02d} READ [VERIFIED]. {notes.get(n, 'No change.')}\n"
log += ("\nWhole book: American spelling as in Books 1 to 6 (colour, honour, neighbour, favour, towards and the like) in all chapters; "
        "grey and mum kept as the series has them. This replaces the earlier note that British spellings were left.\n"
        "Checked and left: \"sort of\" or \"kind of\" where it means a type; \"some\" and \"something\" where they are plain usage; "
        "ch.07, 08, 26, 27 and 40 are under 2,300 words and over 2,000, not padded.\n")
with (book / 'PROOFREAD_LOG.md').open('a', encoding='utf-8') as f:
    f.write(log)
sub(book / 'HANDOFF.md', "NEXT: independent proofread of ch.6 to 36, in order. ch.26, 27 and 40 are under the 2300 floor.",
    "Ch.1 to 36 DONE 2026-12-28: all 40 chapters are now read and stamped. NEXT: manuscript, only when Zia asks. ch.7, 8, 26, 27 and 40 are under the 2300 floor.")
sub(pathlib.Path('novels/the-unsinking-series/PROOFREAD_STATUS.md'), "then manuscript readiness (chat session, Claude Sonnet 5.6, on Zia's order).",
    "then manuscript readiness (chat session, Claude Sonnet 5.6, on Zia's order). CLOSED 2026-12-28: ch.6 to 36 read and stamped; manuscript not built, on Zia's word.")
