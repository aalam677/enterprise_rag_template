import os
import json
import hashlib

METADATA_FILE = "metadata/documents.json"

os.makedirs("metadata", exist_ok=True)

if not os.path.exists(METADATA_FILE):
    with open(METADATA_FILE, "w") as f:
        json.dump({}, f)


def file_hash(path):
    sha = hashlib.sha256()

    with open(path, "rb") as f:
        sha.update(f.read())

    return sha.hexdigest()


def load_metadata():

    with open(METADATA_FILE, "r") as f:
        return json.load(f)


def save_metadata(data):

    with open(METADATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def file_exists(hash_value):

    metadata = load_metadata()

    return hash_value in metadata


def register_file(hash_value, file_name):

    metadata = load_metadata()

    metadata[hash_value] = file_name

    save_metadata(metadata)