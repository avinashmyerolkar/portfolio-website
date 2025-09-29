import os

CONTACT_EMAIL = os.getenv("PORTFOLIO_CONTACT_EMAIL", "avinashmyerolkar@gmail.com")
GITHUB_URL = os.getenv("PORTFOLIO_GITHUB", "https://github.com/avinashmyerolkar")
LINKEDIN_URL = os.getenv("PORTFOLIO_LINKEDIN", "https://www.linkedin.com/in/avinashmyerolkar/")
SITE_URL = os.getenv("PORTFOLIO_SITE", "https://your-portfolio-domain")

SETTINGS = {
    "page_title": "Avinash Yerolkar — Data Science & AI Portfolio",
    "contact_email": CONTACT_EMAIL,
}

SOCIALS = {
    "GitHub": GITHUB_URL,
    "LinkedIn": LINKEDIN_URL,
    "Website": SITE_URL,
}
