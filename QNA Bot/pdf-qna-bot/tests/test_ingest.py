import unittest
from src.ingestion.pdf_loader import load_pdf
from src.ingestion.text_splitter import split_text

class TestPDFIngestion(unittest.TestCase):

    def test_load_pdf(self):
        pdf_path = 'path/to/sample.pdf'
        text = load_pdf(pdf_path)
        self.assertIsInstance(text, str)
        self.assertGreater(len(text), 0)

    def test_split_text(self):
        text = "This is a sample text that needs to be split into chunks."
        chunks = split_text(text, chunk_size=10)
        self.assertIsInstance(chunks, list)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(isinstance(chunk, str) for chunk in chunks))

if __name__ == '__main__':
    unittest.main()