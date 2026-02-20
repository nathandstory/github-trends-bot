import requests
from bs4 import BeautifulSoup
from google import genai
import os
import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure the Gemini API client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set. Please set it in the .env file.")

client = genai.Client(api_key=api_key)

# We use gemini-3.1-pro-preview-customtools
model_name = 'gemini-3.1-pro-preview-customtools'

def get_trending_repos():
    print("Fetching trending repositories from GitHub...")
    url = "https://github.com/trending"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
    }
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    repos = []
    articles = soup.find_all('article', class_='Box-row')
    
    for article in articles:
        h2 = article.find('h2', class_='h3 lh-condensed')
        if not h2:
            continue
            
        a_tag = h2.find('a')
        if not a_tag:
            continue
            
        repo_path = a_tag['href']
        repo_name = repo_path.strip('/')
        repo_url = f"https://github.com{repo_path}"
        
        p_tag = article.find('p', class_='col-9 color-fg-muted my-1 pr-4')
        description = p_tag.text.strip() if p_tag else "No description provided."
        
        repos.append({
            "name": repo_name,
            "url": repo_url,
            "description": description
        })
        
    return repos

def summarize_repos(repos):
    print(f"Generating summary using {model_name}...")
    
    repo_text = "Here are today's trending repositories on GitHub:\n\n"
    for i, repo in enumerate(repos, 1):
        repo_text += f"{i}. Name: {repo['name']}\n   URL: {repo['url']}\n   Description: {repo['description']}\n\n"
        
    prompt = f"""
    You are an expert software engineer and tech analyst. I will provide you with a list of today's trending GitHub repositories.
    Please write a simple, clean markdown list of these repositories. 
    
    For each repository, provide:
    1. The name of the repository (as a link)
    2. A brief description of what it is and what it does.
    
    Do not include any extra introductory text or categorized sections, just the list.
    
    Here is the data:
    {repo_text}
    """
    
    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )
    return response.text

def main():
    try:
        repos = get_trending_repos()
        
        if not repos:
            print("No trending repositories found. GitHub's HTML structure might have changed.")
            return
            
        print(f"Found {len(repos)} repositories.")
        
        summary = summarize_repos(repos)
        
        date_str = datetime.datetime.now().strftime("%Y-%m-%d")
        filename = f"trending_repos_{date_str}.md"
        
        print(f"Writing summary to {filename}...")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(summary)
            
        print(f"Done! Saved as {filename}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
