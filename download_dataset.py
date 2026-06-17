import os
import tarfile
import urllib.request
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
RAW_PATH = os.path.join(DATA_DIR, 'imdb_reviews.csv')
ARCHIVE_PATH = os.path.join(DATA_DIR, 'aclImdb_v1.tar.gz')
URL = 'https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz'

os.makedirs(DATA_DIR, exist_ok=True)

if not os.path.exists(RAW_PATH):
    if not os.path.exists(ARCHIVE_PATH):
        print('Downloading IMDb dataset...')
        urllib.request.urlretrieve(URL, ARCHIVE_PATH)
    print('Extracting dataset...')
    records = []
    with tarfile.open(ARCHIVE_PATH, 'r:gz') as tar:
        for member in tar.getmembers():
            if member.isfile() and member.name.endswith('.txt') and 'aclImdb/' in member.name:
                if '/pos/' in member.name:
                    label = 1
                elif '/neg/' in member.name:
                    label = 0
                else:
                    continue
                with tar.extractfile(member) as fh:
                    text = fh.read().decode('utf-8', errors='ignore')
                records.append({'label': label, 'text': text})
    df = pd.DataFrame(records)
    df.to_csv(RAW_PATH, index=False)
    print('Saved raw dataset to', RAW_PATH)
else:
    print('Raw dataset already exists at', RAW_PATH)
