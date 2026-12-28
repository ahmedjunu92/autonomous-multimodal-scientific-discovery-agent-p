from pathlib import Path
def read_pdf(path,output_dir="outputs/extracted_figures"):
    try: import pymupdf as fitz
    except ImportError as e: raise RuntimeError("Install PDF support with: pip install PyMuPDF") from e
    path=Path(path)
    if not path.exists():raise FileNotFoundError(path)
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True); doc=fitz.open(path); texts=[]; images=[]; seen=set()
    for pn,page in enumerate(doc,1):
        texts.append(page.get_text("text"))
        for imn,info in enumerate(page.get_images(full=True),1):
            if info[0] in seen:continue
            seen.add(info[0]); img=doc.extract_image(info[0]); dest=out/f"{path.stem}_page{pn}_image{imn}.{img['ext']}"; dest.write_bytes(img["image"]); images.append(str(dest))
    doc.close()
    return {"path":str(path),"text":"\n".join(texts),"images":images}
