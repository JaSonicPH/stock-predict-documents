import asyncio
import aiohttp
import os
from bs4 import BeautifulSoup
import re
import aiofiles

# Semaphore to limit the number of concurrent requests
semaphore = asyncio.Semaphore(20)

# Function to clean filenames by removing illegal characters
def clean_filename(text):
    text = text.replace(" ", "_")
    return re.sub(r'[\\/*?:"<>|]', "_", text)

# Function to log errors asynchronously
async def log_error(message):
    """Log errors asynchronously to a file."""
    OUTPUT_FOLDER = r"C:\Users\USER\scraped_gma"
    error_log_path = os.path.join(OUTPUT_FOLDER, "scraping_errors.txt")
    async with aiofiles.open(error_log_path, 'a', encoding="utf-8") as error_file:
        await error_file.write(message + "\n")

# Function to fetch data from a URL and parse it
async def fetch_article(url, session):
    async with semaphore:
        try:
            async with session.get(url) as response:
                OUTPUT_FOLDER = r"C:\Users\USER\scraped_gma"
                # Parse the HTML page
                html = await response.text()
                soup = BeautifulSoup(html, 'html.parser')

                # Get the title
                title_tag = soup.find('h1', class_='story_links')
                title = title_tag.get_text(strip=True) if title_tag else 'No Title'

                # Get the publication date
                date_tag = soup.find('div', class_='article-time')
                date_published = date_tag.get_text(strip=True) if date_tag else 'No Date'
                date_published = date_published[9:].replace(",", "").replace(" ", "-")

                # Get the main article text
                article_tag = soup.find('div', class_='story_main')
                if article_tag:
                    # Remove nested divs
                    for nested_div in article_tag.find_all('div'):
                        nested_div.decompose()

                    article_text = article_tag.get_text(strip=True)
                else:
                    article_text = 'No Article Content'

                # Clean the title to create a valid filename
                filename = clean_filename(f"{date_published}_{title}.txt")
                filename = os.path.join(OUTPUT_FOLDER, filename)
                # Write the content to the file
                with open(filename, 'w', encoding='utf-8') as file:
                    file.write(f"URL: {url}\n")
                    file.write(f"Date Published: {date_published}\n")
                    file.write(f"Title: {title}\n\n")
                    file.write(article_text)

                print(f"Saved: {filename}")

        except Exception as e:
            error_message = f"Error fetching {url}: {e}"
            print(error_message)
            await log_error(error_message)

# Function to read the list of URLs from the source file and start the tasks
async def process_urls(source_file):
    async with aiohttp.ClientSession() as session:
        # Read the URLs from the source file
        with open(source_file, 'r') as f:
            urls = f.readlines()

        # Strip any extraneous whitespace or newline characters
        urls = [url.strip() for url in urls]

        # Create a list of tasks to fetch and process the URLs
        tasks = [fetch_article(url, session) for url in urls]

        # Wait for all tasks to complete
        await asyncio.gather(*tasks)

# Entry point to run the script
def main():
    SOURCE = r"C:\Users\USER\scraped_gma4\extracted_urls.txt"
    asyncio.run(process_urls(SOURCE))

if __name__ == '__main__':
    main()