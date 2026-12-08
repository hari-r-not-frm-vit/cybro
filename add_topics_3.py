import json
from pathlib import Path

# id, category, title, what, signs, do, lucide icon, emoji
T = [
 ("twofa", "Devices and accounts", "Two-step verification",
  "A second check, such as an app code or fingerprint, on top of your password, so a stolen password alone is not enough.",
  "Accounts that need only a password, or a caller asking you to read out a login code.",
  "Turn it on for email, banking and social apps. Prefer an authenticator app over SMS. Never share a code with anyone.",
  "smartphone-nfc", "🔐"),
 ("updates", "Devices and accounts", "Software updates",
  "Updates close security holes that attackers already know about. Putting them off leaves the door open.",
  "An update waiting for weeks, or a phone or laptop that no longer receives updates.",
  "Turn on automatic updates for the system and apps. Replace devices that are no longer supported. Update only from settings or official stores, never from a pop-up link.",
  "refresh-cw", "🔄"),
 ("backup", "Devices and accounts", "Backups",
  "A second copy of your photos, documents and chats, so ransomware, theft or a broken phone does not wipe everything out.",
  "Your only copy of important files sits on one phone or laptop.",
  "Keep 3 copies on 2 kinds of storage, with 1 off-site or offline. Turn on cloud backup and test a restore now and then. Unplug the backup drive when finished.",
  "database-backup", "💾"),
 ("pwmanager", "Devices and accounts", "Password managers",
  "An app that makes and stores a different strong password for every account behind one master password.",
  "The same password on many sites, passwords kept in notes or chats, easy patterns like name plus birth year.",
  "Use a reputable manager with a long master passphrase and two-step verification. Change any password you have reused.",
  "vault", "🗝️"),
 ("permissions", "Devices and accounts", "App permissions",
  "Apps ask for contacts, camera, location or SMS. Bad apps use that access to spy, harass or steal OTPs.",
  "A torch or game app asking for contacts or SMS, a loan app asking for your gallery.",
  "Allow only what the app needs, choose while using the app, review permissions every few months and delete apps you no longer use.",
  "toggle-right", "🎛️"),
 ("simswap", "Devices and accounts", "SIM swap fraud",
  "A criminal gets a duplicate SIM in your name, then receives your OTPs and takes over bank and messaging accounts.",
  "Your phone suddenly loses signal, you get SIM-change messages you did not ask for, or OTPs you did not request.",
  "From another phone, call your mobile operator and then your bank right away. Never share SIM details or operator codes. Report on 1930.",
  "card-sim", "📶"),
 ("juicejack", "Attacks", "Juice jacking",
  "Public charging points or borrowed cables can be rigged to copy data or install malware when you plug in.",
  "Free charging kiosks at stations and airports, unknown cables, a prompt asking to trust the device or allow data transfer.",
  "Carry your own charger and use a normal socket, or a power-only cable. If a data or trust prompt appears, say no.",
  "plug-zap", "🔌"),
 ("fakeapk", "Attacks", "Fake apps and APK files",
  "Apps sent by link or chat, posing as a bank, challan, delivery or government service, that read your SMS and take over your phone.",
  "A file ending in .apk, a request to allow installs from unknown sources, a message about a challan, KYC or parcel.",
  "Install apps only from the Play Store or App Store. Never open APK files sent in chats. If you did, uninstall it, switch on flight mode, call your bank and report on 1930.",
  "package-x", "📦"),
 ("fakesite", "Attacks", "Fake websites",
  "Copies of real shopping, bank or government sites that steal logins and card details.",
  "A web address with a small misspelling, prices that are too good, payment only by UPI to a personal account.",
  "Type the address yourself or use the official app and never log in from a message link. A padlock alone does not prove a site is genuine. Report fake sites at cybercrime.gov.in.",
  "globe", "🌐"),
 ("stalkerware", "Attacks", "Spyware and stalkerware",
  "Hidden apps that secretly track your location, messages and calls, often installed by someone who has access to your phone.",
  "Fast battery drain, unusual data use, an unknown app with admin rights, someone who knows things they should not.",
  "Check your app list and device-admin settings and keep the phone updated. If you feel unsafe, use another device to reach a trusted person or police on 112 before removing anything. Reset the phone as a last resort.",
  "scan-eye", "👁️"),
 ("socialprivacy", "Privacy and law", "Social media privacy",
  "Public posts, photos and location tags let scammers and stalkers build a picture of you and your family.",
  "A public profile, location on every photo, birthday and workplace visible, requests from strangers.",
  "Set accounts to private, turn off location tagging, remove unknown followers and think before posting travel or children's photos.",
  "eye-off", "🙈"),
 ("breach", "Privacy and law", "Data breaches",
  "A company's customer data is stolen or leaked, exposing emails, phone numbers and passwords that are later used in targeted scams.",
  "A breach notice from a company, scam calls that quote your real details, unexpected login alerts.",
  "Change the password on that site and anywhere you reused it, turn on two-step verification, watch your statements and check your email at haveibeenpwned.com.",
  "database-zap", "🗄️"),
]

topics = [dict(id=i, cat=c, icon=e, title=t, what=w, signs=s, do=d) for i, c, t, w, s, d, l, e in T]
Path("data").mkdir(exist_ok=True)
Path("data/topics_3.json").write_text(json.dumps(topics, ensure_ascii=False, indent=1), encoding="utf-8")

marker = "# --- topics_3 icons ---"
p = Path("frontend/icons.py")
s = p.read_text(encoding="utf-8")
if marker not in s:
    p.write_text(s + "\n" + marker + "\nBY_ID.update(" + json.dumps({r[0]: r[6] for r in T}) + ")\n", encoding="utf-8")
print(len(topics), "topics written, icons mapped")
