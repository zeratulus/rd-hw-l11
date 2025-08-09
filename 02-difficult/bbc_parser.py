import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import argparse
import logging

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def parse_bbc_news(keyword=None):
    logging.info('Starting BBC news parsing')
    url = 'https://www.bbc.com/'
    
    try:
        # Make request to BBC website
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all news articles
        articles = []
        
        # Parse different types of article cards
        card_types = [
            'dundee-card',
            'westminster-card',
            'manchester-article',
            'chester-card'
        ]
        
        for card_type in card_types:
            cards = soup.find_all('div', {'data-testid': card_type})
            logging.info(f'Found {len(cards)} {card_type} articles')
            
            for card in cards:
                # Find article link and headline
                link = card.find('a', {'data-testid': ['internal-link', 'external-anchor']})
                headline = card.find('h2', {'data-testid': 'card-headline'})
                
                if link and headline:
                    article = {
                        'title': headline.text.strip(),
                        'link': f"https://www.bbc.com{link['href']}" if link['href'].startswith('/') else link['href']
                    }
                    
                    # Apply keyword filter if specified
                    if keyword:
                        if keyword.lower() in article['title'].lower():
                            articles.append(article)
                    else:
                        articles.append(article)

        return articles

    except requests.RequestException as e:
        logging.error(f'Error fetching BBC news: {e}')
        return []

def save_to_json(articles):
    # Generate filename with timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'bbc_news_{timestamp}.json'
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(articles, f, indent=2, ensure_ascii=False)
        logging.info(f'Articles saved to {filename}')
    except IOError as e:
        logging.error(f'Error saving to JSON file: {e}')

def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description='BBC News Parser')
    parser.add_argument('--keyword', type=str, help='Filter articles by keyword')
    args = parser.parse_args()

    # Set up logging
    setup_logging()
    
    # Parse articles
    articles = parse_bbc_news(args.keyword)
    
    if articles:
        logging.info(f'Successfully parsed {len(articles)} articles')
        save_to_json(articles)
    else:
        logging.warning('No articles found')

if __name__ == '__main__':
    main()