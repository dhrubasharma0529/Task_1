from typing import List
import re


def chunk_text_fixed(text: str, chunk_size: int = 500) -> List[str]:
    """
    Split text into fixed-size chunks 
    """
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]


def chunk_text_sentences(text: str, max_sentences: int = 5) -> List[str]:
    """
    Split text into chunks sentences
    """
    # Simple sentence split (period + space)
    sentences = re.split(r'(?<=[.!?]) +', text)
    chunks = []
    for i in range(0, len(sentences), max_sentences):
        chunk = " ".join(sentences[i:i+max_sentences])
        chunks.append(chunk)
    return chunks
