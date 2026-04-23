import os
from app import file_reader
from app import downloader as dl

DOWNLOAD_FOLDER = "downloads"
LINK_FILE = "data/links.txt"


def main():
    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

    links = file_reader.read_links(LINK_FILE)

    downloader = dl.Y2MateDownloader(DOWNLOAD_FOLDER)

    for link in links:
        downloader.download_audio(link)

    downloader.close()


if __name__ == "__main__":
    main()