import zipfile

with zipfile.ZipFile("backup.zip", "w") as archive:
    archive.write("sample.txt")

print("Backup created")
