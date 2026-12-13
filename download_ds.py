from pathlib import Path
from urllib.request import urlretrieve
import tarfile


shakespeare_path = Path(r"datasets/shakespeare/shakepeare.txt")
tarball_path = Path("datasets/ridership.tgz")

def download_shakespeare():
    shakespeare_path.parent.mkdir(exist_ok=True)

    if not shakespeare_path.exists():
        url = f'https://homl.info/shakespeare'
        print(f'Dataset not found, starting download from {url}')
        urlretrieve(url, shakespeare_path)



    print("ShakeSpeare Dataset intialization is successfull")




def download_and_extract_ridership_data():
    if not tarball_path.is_file():
        Path("datasets").mkdir(parents=True, exist_ok=True)
        url = "https://github.com/ageron/data/raw/main/ridership.tgz"
        urlretrieve(url, tarball_path)
        with tarfile.open(tarball_path) as housing_tarball:
            housing_tarball.extractall(path="datasets", filter="data")
    print("Chicago ridership data intialized")



if __name__ == "__main__":
    download_shakespeare()
    download_and_extract_ridership_data()

