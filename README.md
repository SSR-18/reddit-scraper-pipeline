\# Reddit Web Scraping Data Pipeline



A high-performance Python-based ETL (Extract, Transform, Load) data pipeline designed to scrape trending thread metrics from Reddit without requiring a formal API token. The script targets lightweight server layouts, parses raw DOM elements, handles edge-case data cleansing, and exports structured tables directly into CSV formats.



\## 🚀 Features

\* \*\*Bypasses API Restrictions:\*\* Leverages custom User-Agent headers to fetch raw layouts reliably.

\* \*\*Optimized Parsing:\*\* Uses `BeautifulSoup` coupled with the ultra-fast `lxml` parser to extract forum objects.

\* \*\*Data Transformation:\*\* Cleanses edge-case text anomalies (like dynamic score indicators) into clean data structures.

\* \*\*Automated Data Export:\*\* Persists extracted dataset tables automatically to structured `.csv` files.



\## 🛠️ Tech Stack \& Dependencies

\* \*\*Language:\*\* Python 3.x

\* \*\*Libraries:\*\* Requests, BeautifulSoup4, LXML



\## 📦 Installation \& Setup



1\. \*\*Clone the repository:\*\*

&#x20;  

&#x20;  git clone https://github.com/SSR-18/reddit-scraper-pipeline.git


&#x20;  cd reddit-scraper-pipeline



```



2\. \*\*Install dependencies:\*\*



pip install -r requirements.txt



```





3\. \*\*Execution:\*\*



python scraper.py



```







\## 📊 Sample Output Data



Once executed, the pipeline creates a `{subreddit\_name}\_trends.csv` layout matching this exact dataset blueprint:



| Rank | Title | Score | Comments |

| --- | --- | --- | --- |

| 1 | Ask Anything Monday - Weekly Thread | 0 | 0 |

| 2 | Explain Decorators. | 56 | 30 |

| 3 | How do I scrape Reddit?? | 0 | 5 |



```



```

