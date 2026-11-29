import zipfile

with zipfile.ZipFile("backup.zip", "r") as archive:
    archive.extractall("extracted_files")

print("Extraction completed")
