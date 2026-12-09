"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt."""
import os

TEXT = """Sell one thing 4 times: a $125 listing page. 4 x $125 = $500, $0 spent.
H0-3 AI-build a one-page template (photos, price, mortgage calculator, tour form emailing only the agent). Deploy free on Netlify; clone for 4 real listings.
H3-10 Instagram: find 60 agents who posted 'just listed' this week (#JustListed + your city). Pain: portal leads are sold to rivals; their post captures no buyers. DM each their own demo: 'Hi Ana, I built a page for 12 Oak St: photos, payment calculator, tour form emailing only you: [link]. $125 flat, pay only when live. Want your phone on it?' Expect ~8 replies, 4 yeses; under 4 by H24, DM 60 more.
H10-48 Deliver each in 45 min: swap photos/price, add headshot+phone, test form, send: 'Live: [link], form tested to your email. $125 by Stripe link or Wise, pay now; up 90 days, edits free this week.'
H48-72 Follow up every reply: 'Want the 12 Oak St page live before the weekend open house? $125, done in 1 hour.' Collect 4 x $125 = $500 by H72."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
