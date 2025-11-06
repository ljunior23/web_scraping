import requests
from bs4 import BeautifulSoup

# Step 1: Get Wikipedia Article with proper headers
def get_wikipedia_page(topic):
    """Fetch Wikipedia page content with proper User-Agent"""
    url = f"https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}"
    headers = {
        'User-Agent': 'Wikipedia Scraper Bot/1.0 (Educational Purpose)'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.text
        else:
            print(f"Failed to retrieve data. Status code: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching page: {e}")
        return None

# Step 2: Extract Article Title with error handling
def get_article_title(soup):
    """Extract the main article title"""
    h1_tag = soup.find('h1', class_='firstHeading')
    if not h1_tag:
        h1_tag = soup.find('h1')
    
    if h1_tag:
        return h1_tag.text.strip()
    return "Title not found"

# Step 3: Extract Article Summary (first meaningful paragraph)
def get_article_summary(soup):
    """Extract the first substantial paragraph from article content"""
    # Focus on main content area
    content = soup.find('div', class_='mw-parser-output')
    if not content:
        content = soup
    
    paragraphs = content.find_all('p')
    for para in paragraphs:
        text = para.text.strip()
        # Skip short paragraphs, coordinates, and empty ones
        if len(text) > 100 and not text.startswith('Coordinates:'):
            return text
    
    return "No summary found"

# Step 4: Extract headings from main content only
def get_headings(soup):
    """Extract headings from main article content, excluding edit links"""
    headings = []
    
    # Focus on main content area
    content = soup.find('div', class_='mw-parser-output')
    if not content:
        content = soup
    
    for heading in content.find_all(['h2', 'h3', 'h4']):
        # Get the headline span to avoid edit links
        headline = heading.find('span', class_='mw-headline')
        if headline:
            text = headline.text.strip()
        else:
            text = heading.text.strip()
        
        # Remove [edit] and other brackets
        text = text.replace('[edit]', '').strip()
        
        # Skip navigation headings
        if text and text not in ['Contents', 'Navigation menu', 'References', 'External links']:
            headings.append(text)
    
    return headings

# Step 5: Extract Related links efficiently
def get_related_links(soup, limit=5):
    """Extract wiki links from main content area"""
    links = []
    seen = set()
    
    # Focus on main content area
    content = soup.find('div', class_='mw-parser-output')
    if not content:
        content = soup
    
    for a_tag in content.find_all('a', href=True):
        if len(links) >= limit:
            break
        
        href = a_tag['href']
        # Only internal wiki links, exclude special pages
        if href.startswith('/wiki/') and ':' not in href:
            full_url = f"https://en.wikipedia.org{href}"
            if full_url not in seen:
                seen.add(full_url)
                links.append(full_url)
    
    return links

# Step 6: Main Program with comprehensive error handling
def main():
    """Main function to run the Wikipedia scraper"""
    try:
        topic = input("Enter a topic to search Wikipedia: ").strip()
        
        if not topic:
            print("Error: Please enter a valid topic")
            return
        
        print(f"\nFetching information about '{topic}'...\n")
        
        page_content = get_wikipedia_page(topic)
        
        if not page_content:
            print("Could not retrieve the Wikipedia page. Please check the topic and try again.")
            return
        
        # Parse the HTML
        soup = BeautifulSoup(page_content, 'html.parser')
        
        # Extract all information
        title = get_article_title(soup)
        summary = get_article_summary(soup)
        headings = get_headings(soup)
        related_links = get_related_links(soup, limit=5)
        
        # Display results
        print("=" * 60)
        print("WIKIPEDIA ARTICLE DETAILS")
        print("=" * 60)
        
        print(f"\nTitle: {title}")
        
        print(f"\nSummary:")
        print(f"{summary[:500]}..." if len(summary) > 500 else summary)
        
        if headings:
            print(f"\nMain Headings ({len(headings)} found):")
            for i, heading in enumerate(headings[:10], 1):  # Show first 10
                print(f"   {i}. {heading}")
            if len(headings) > 10:
                print(f"   ... and {len(headings) - 10} more")
        else:
            print("\nNo headings found")
        
        if related_links:
            print(f"\nRelated Links:")
            for i, link in enumerate(related_links, 1):
                # Extract article name from URL
                article_name = link.split('/wiki/')[-1].replace('_', ' ')
                print(f"   {i}. {article_name}")
                print(f"      {link}")
        else:
            print("\nNo related links found")
        
        print("\n" + "=" * 60)
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please try again with a different topic.")

# Run Program
if __name__ == "__main__":
    main()