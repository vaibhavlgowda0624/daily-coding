import zipfile

with zipfile.ZipFile("backup.zip", "r") as archive:
    for name in archive.namelist():
        print(name)
