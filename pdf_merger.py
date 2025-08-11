from PyPDF2 import PdfMerger
import os
import sys

def merge_pdfs(pdf_paths, output_path):
    merger = PdfMerger()
    added = 0

    for path in pdf_paths:
        path = path.strip()
        if not path:
            continue
        if not os.path.exists(path):
            print(f"Skipping (not found): {path}")
            continue
        try:
            merger.append(path)
            added += 1
        except Exception as e:
            print(f"Error adding '{path}': {e}")

    if added == 0:
        print("No valid PDFs were added. No output written.")
        return False

    try:
        merger.write(output_path)
        merger.close()
        print(f"Successfully merged {added} file(s) into '{output_path}'")
        return True
    except Exception as e:
        print(f"Error writing output file: {e}")
        return False


def main():
    print("=== PDF Merger ===")
    mode = input("Choose mode: (1) Enter files manually, (2) Merge all PDFs in a folder [1/2]: ").strip()
    pdfs = []

    if mode == '2':
        folder = input("Folder path (enter '.' for current folder): ").strip() or '.'
        if not os.path.isdir(folder):
            print("Folder not found. Exiting.")
            sys.exit(1)
        for fname in sorted(os.listdir(folder)):
            if fname.lower().endswith('.pdf'):
                pdfs.append(os.path.join(folder, fname))
        print(f"Found {len(pdfs)} PDF(s) in folder.")

    else:
        try:
            n = int(input("How many PDFs to merge? "))
        except ValueError:
            print("Invalid number. Exiting.")
            sys.exit(1)
        for i in range(n):
            p = input(f"Path to PDF #{i+1}: ").strip()
            if not p.lower().endswith('.pdf'):
                p += '.pdf'
            pdfs.append(p)

    if not pdfs:
        print("No PDF files provided. Exiting.")
        return

    output = input("Output filename (default: merged.pdf): ").strip() or 'merged.pdf'
    if not output.lower().endswith('.pdf'):
        output += '.pdf'

    merge_pdfs(pdfs, output)


if __name__ == '__main__':
    main()
