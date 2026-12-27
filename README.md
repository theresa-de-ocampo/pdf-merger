# PDF Merger

A simple Python utility for merging PDF files locally. Originally created for Windows to avoid uploading sensitive documents to third-party online PDF merging services. While macOS provides native PDF merging through Finder's Quick Actions, this utility offers a cross-platform alternative.

## Getting Started

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Place your PDF files inside the `assets/` directory.

3. Run the script:

   ```bash
   python merge_pdfs.py
   ```

The files are merged in alphabetical order and saved to `output/merged.pdf`.

## Custom Input and Output

You can also specify your own input directory and output file:

```bash
python merge_pdfs.py --input ./documents --output ./output/combined.pdf
```
