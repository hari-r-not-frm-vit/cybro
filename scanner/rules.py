import re

I = re.I
R = lambda p: re.compile(p, I | re.S)

# (flag, regex, weight, why)
RULES = [
 ("Urgency", R(r"\b(urgent|immediately|last chance|today only|within \d+ ?(hours?|hrs?|mins?|minutes?))\b"), 10,
  "Scammers rush you so you don't think."),
 ("Account threat", R(r"(account|card|sim|upi|wallet).{0,30}(block(ed)?|suspend(ed)?|deactivat\w+|freez\w+)"), 15,
  "Threatens to block something to scare you."),
 ("Fake KYC", R(r"\bkyc\b.{0,40}(update|expire\w*|pending|verify|incomplete)|update.{0,20}\bkyc\b"), 20,
  "Banks do not ask for KYC updates through links or SMS."),
 ("UPI collect / PIN", R(r"(collect request|approve (the )?request|(enter|share|send).{0,15}upi pin)"), 30,
  "You never enter a UPI PIN to RECEIVE money."),
 ("Asks for OTP/PIN/CVV", R(r"\b(share|send|tell|enter|give)\b.{0,25}\b(otp|pin|cvv|password)\b"), 25,
  "Nobody legitimate asks for your OTP, PIN, CVV or password."),
 ("Fake challan", R(r"(e-?challan|traffic (fine|challan)|challan.{0,20}(pay|pending|unpaid))"), 20,
  "Fake traffic fine. Check only on the official parivahan site, typed manually."),
 ("Job / task scam", R(r"(part[- ]time job|work from home|earn.{0,25}(daily|per day)|task.{0,20}(commission|earn)|telegram.{0,20}(group|task)|like.{0,15}(youtube|video).{0,20}(earn|pay))"), 20,
  "Easy money for simple tasks is a common scam."),
 ("Digital arrest", R(r"(digital arrest|(cbi|narcotics|customs|police).{0,60}(arrest|parcel|warrant|case)|stay on (the )?(video )?call)"), 70,
  "No agency arrests people over video call. This is a scam."),
 ("Remote-access app", R(r"\b(anydesk|teamviewer|quicksupport|rustdesk|airdroid)\b"), 30,
  "Installing these lets scammers see and control your phone."),
 ("Payment request", R(r"((send|transfer|pay|deposit).{0,30}(₹|rs\.?|inr)\s?\d+|processing fee|registration fee|security deposit)"), 15,
  "Asks you to pay money first."),
 ("Prize / lottery", R(r"(you have won|lottery|lucky draw|claim your (reward|prize|cashback))"), 20,
  "You cannot win a contest you never entered."),
 ("Click / verify", R(r"((click|tap|open).{0,20}(link|below)|verify (your )?(account|identity|details))"), 10,
  "Pushes you to a link to 'verify'."),
 ("Unsolicited job offer", R(r"(shortlisted|job briefing|selected for (a |the )?(job|role|position)|(\$|usd ?)\d+ ?(/|per|an) ?(hour|hr|day)|\d+ ?(usd|dollars?) ?(/|per|an) ?(hour|hr|day)|choose your own hours|flexible hours|no experience (needed|required)|are you interested)"), 25,
  "Unexpected offers with high pay for easy remote work are a common job-scam opening."),
 ("Hidden-link button", R(r"\b(view|open|read|access|download|review) (the |your )?(message|document|file|invoice|attachment|voicemail|shared file)\b"), 15,
  "Buttons like 'View message' hide the real link. Check where it goes before clicking."),
 ("Fake reply subject", R(r"\b(important|urgent|action required|attention)\b\s*[\(\[:-]*\s*(re|fwd?)\s*:"), 15,
  "A fake 'Re:' makes a message look like part of an earlier conversation."),
]