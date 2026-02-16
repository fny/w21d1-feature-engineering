def download_metr_la_csv():
    import urllib.request

    url = "https://zenodo.org/records/5724362/files/METR-LA.csv?download=1"
    filepath = "METR-LA.csv"

    print(f"Downloading METR-LA.csv to {filepath}...")
    urllib.request.urlretrieve(url, filepath)
    return filepath


download_metr_la_csv()
