from utils import FdaScraper
from config import api_config
def main():
    scraper = FdaScraper(api_config['alpha_vantage'])

    scraper.file_pipeline('/home/simeon/Projects/fda_predictor/data/fda_data.csv')

if __name__ == "__main__":
    main()

