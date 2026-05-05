import requests
from bs4 import BeautifulSoup

def scrape_google(topic):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    all_text = ""

    
    try:
        wiki_url = f"https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}"
        res = requests.get(wiki_url, headers=headers, timeout=10)

        if res.status_code == 200:
            soup = BeautifulSoup(res.text, "lxml")

           
            for tag in soup.find_all("sup"):
                tag.decompose()

            paragraphs = soup.find_all("p")
            for p in paragraphs:
                text = p.get_text().strip()
                if len(text) > 50:
                    all_text += text + "\n"

            print(f"✅ Wikipedia scraped: {len(all_text)} characters")

    except Exception as e:
        print("Wiki Error:", e)

   
    if not all_text:
        try:
            search_url = f"https://html.duckduckgo.com/html/?q={topic.replace(' ', '+')}"
            res = requests.get(search_url, headers=headers, timeout=10)
            soup = BeautifulSoup(res.text, "lxml")

            results = soup.find_all("a", class_="result__a")
            print(f"🔍 DuckDuckGo found {len(results)} links")

            for link in results[:3]:
                url = link.get("href")
                if not url or not url.startswith("http"):
                    continue

                try:
                    page = requests.get(url, headers=headers, timeout=5)
                    page_soup = BeautifulSoup(page.text, "lxml")

                    for tag in page_soup(["script", "style", "nav", "footer"]):
                        tag.decompose()

                    paragraphs = page_soup.find_all("p")
                    for p in paragraphs:
                        text = p.get_text().strip()
                        if len(text) > 50:
                            all_text += text + "\n"

                except Exception as e:
                    print(f"Page error: {e}")
                    continue

        except Exception as e:
            print("DuckDuckGo Error:", e)

   
    if not all_text.strip():
        return "No useful content found for this topic."

    return all_text[:2000]