from . import nlp_stanza # Impor dari __init__.py di folder ini
from typing import Set

def extract_entities(text_lower: str) -> Set[str]:
    """
    Implementasi Metode 5 (POS) & 6 (NER) Canggih menggunakan Stanza.
    """
    found_org_entities = set()
    if nlp_stanza:
        doc = nlp_stanza(text_lower)
        
        # Metode 5: POS Tagging (kita print saja)
        if doc.sentences:
            pos_tags = [f"{word.text}({word.upos})" for word in doc.sentences[0].words]
            print(f"Stanza POS Tags: {pos_tags}")
        
        # Metode 6: NER (Stanza)
        print(f"Stanza NER Ents: {[ent.text for ent in doc.ents]}") 
        for ent in doc.ents:
            # Kita ambil entitas Organisasi (ORG)
            if ent.type == "ORG":
                found_org_entities.add(ent.text)
    
    return found_org_entities