import feedparser, time, os, sqlite3
try:
    import psycopg2
except:
    psycopg2 = None
FEEDS = ['https://techcrunch.com/feed/','https://thenextweb.com/feed/']
DB_URL = os.environ.get('DATABASE_URL','sqlite:///./ta_demo.db')
USE_POSTGRES = DB_URL.startswith('postgres')

def insert_sqlite(title, link, summary):
    con = sqlite3.connect('ta_demo.db')
    cur = con.cursor()
    cur.execute("""INSERT INTO job_postings (source, source_id, title, job_text) VALUES (?, ?, ?, ?)""", ('rss', link, title, summary))
    con.commit()
    con.close()

def insert_postgres(title, link, summary):
    conn = psycopg2.connect(DB_URL)
    cur = conn.cursor()
    cur.execute("""INSERT INTO job_postings (source, source_id, title, job_text) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING""", ('rss', link, title, summary))
    conn.commit()
    cur.close(); conn.close()

while True:
    for url in FEEDS:
        try:
            d = feedparser.parse(url)
            for e in d.entries[:5]:
                title = e.get('title','')[:300]
                link = e.get('link','')[:1000]
                summary = e.get('summary','')[:4000]
                if USE_POSTGRES and psycopg2:
                    try:
                        insert_postgres(title, link, summary)
                    except Exception as ex:
                        print('Postgres insert failed:',ex)
                        insert_sqlite(title, link, summary)
                else:
                    insert_sqlite(title, link, summary)
        except Exception as e:
            print('Feed error', url, e)
    time.sleep(300)
