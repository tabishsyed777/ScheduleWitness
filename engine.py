"""Bitemporal retrieval over independently versioned schedule notices."""
from matching import tokens, resolve
from datetime import date

def terms(text):
    if not isinstance(text,str) or not text.strip():
        raise ValueError("Expected nonempty text")
    return set(tokens(text))

def answer(rows,query):
    day=date.fromisoformat(query["day"])
    known=date.fromisoformat(query["known"])
    wanted=terms(query["topic"])
    latest={}
    ids=set()
    for row in rows:
        ident=row["id"]
        if not isinstance(ident,str) or not ident or ident in ids:
            raise ValueError("Notice IDs must be unique nonempty strings")
        ids.add(ident)
        start,end,published=map(date.fromisoformat,[row["start"],row["end"],row["published"]])
        if end<=start: raise ValueError("Invalid effective interval")
        if not(start<=day<end and published<=known): continue
        key=(row["series"],tuple(sorted(terms(row["topic"]))))
        previous=latest.get(key,[])
        if not previous or published>previous[0][0]:
            latest[key]=[(published,row)]
        elif published==previous[0][0]:
            previous.append((published,row))
    vocabulary = {word for _, topic in latest for word in topic}
    wanted = {resolve(word, vocabulary) for word in wanted}
    hits=[row for (_,topic),versions in latest.items() if wanted and wanted<=set(topic) for _,row in versions if row.get("value") is not None]
    values=sorted({row["value"] for row in hits})
    evidence=[{k:r[k] for k in ("id","series","topic","value","published","start","end")} for r in sorted(hits,key=lambda r:r["id"])]
    status="insufficient" if not hits else "conflict" if len(values)>1 else "answered"
    return dict(status=status,answer=values[0] if status=="answered" else None,evidence=evidence)
