from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

monitored_urls = []
digest_email = None


def scrape_and_store_all():
    from scraper import scrape_url
    from vectorstore import add_to_store

    print(f"[Scheduler] Auto-scraping {len(monitored_urls)} URLs...")

    for url in monitored_urls:
        content = scrape_url(url)
        if content:
            add_to_store(url, content)

    print("[Scheduler] Auto-scrape complete.")

    if digest_email:
        from agent import get_insights
        from emailer import send_digest
        summary = get_insights(
            "Summarize the key information, updates, and insights from all competitor websites."
        )
        send_digest(digest_email, summary)
        print(f"[Scheduler] Digest sent to {digest_email}")


def add_url_to_monitor(url: str):
    if url not in monitored_urls:
        monitored_urls.append(url)


def set_digest_email(email: str):
    global digest_email
    digest_email = email


def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        scrape_and_store_all,
        trigger=IntervalTrigger(hours=24),
        id="daily_scrape",
        replace_existing=True
    )
    scheduler.start()
    print("[Scheduler] Running — will auto-scrape every 24 hours.")