import os
import re
import json
import fitz
from pathlib import Path  # Thêm thư viện này

RAW_DATA_DIR = "../../data/raw"
OUTPUT_FILE = "data_extracted.json"

def generate_document_id(filename):
	'''
	'''

	name_without_ext = os.path.splitext(filename)[0]

	doc_id = re.sub(r'[^a-zA-Z0-9]+', '_', name_without_ext).lower()

	return doc_id.strip('_')

def extract_pdf_data(directory):
	extracted_data = []

	# Check whether folder exist
	if not os.path.exists(directory):
		print(f"'{directory}' folder is not exits. Please recheck it")
		return extracted_data

	# 
	for filename in os.listdir(directory):
		if filename.lower().endswith('.pdf'):
			file_path = os.path.join(directory, filename)
			doc_id = generate_document_id(filename)

			try:
				doc = fitz.open(file_path)

				for page_num in range(len(doc)):
					page = doc[page_num]
					text = page.get_text() # Extract text in current page

					# Normalize sentence in docs
					clean_text = " ".join(text.split())

					# Create schema correctly
					page_data = {
						"document_id": doc_id,
						"file_name": filename,
						"page": page_num + 1,
						"text": clean_text
					}

					extracted_data.append(page_data)

				# I think we should close the docs before go to other step for some reasons.
				doc.close()

			except Exception as e:
				print(f"Error while reading file {filename}: {e}")
			
	return extracted_data

if __name__ == "__main__":
	results = extract_pdf_data(RAW_DATA_DIR)

	with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
		json.dump(results, f, ensure_ascii=False, indent=4)

	print(f"\nComplete! Extracted {len(results)} page(s).")
	print(f"Result is saved at: {OUTPUT_FILE}")

