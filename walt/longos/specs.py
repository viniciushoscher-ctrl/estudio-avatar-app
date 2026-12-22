"""Gera walt/longos/L02..L09.json (vídeos longos 61–68) a partir do esboço automático + textos do Walt.
python3 walt/longos/specs.py"""
import json, re, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
ORD = ["one", "two", "three", "four", "five"]
FIM = "[w: NOVA] [end] Talk soon. I'm Walt. Take good care of yourself."
GUIA = "[w: NOVA] Every step from today is in my printable workbook, with a box to tick. The link is at the top of the description."
V = {
 "L02": dict(num=61, partes=[50, 22, 34, 47, 39], thumb="p02 (thumbs-parasita), original 6TkqMVeVVa0",
  titulo="13 iPhone Settings You Should Change Now! (Seniors Edition)",
  nomes=["13 settings to change now", "7 things your iPhone does for free", "5 Messages tricks I wish I'd known", "A day with my iPhone, 7 AM to 9 PM", "FaceTime with the family, the new way"],
  plano=["[w: NOVA] This is the complete guide, about half an hour. After the thirteen settings, there are four bonus parts.",
         "[w: NOVA] Things your iPhone does for free. Messages tricks. A whole day with my phone. And FaceTime with the grandkids. The chapters are in the description."],
  ponte=["[w: NOVA] Part two saves you money. Seven things people pay for, that your iPhone already does for free.",
         "[w: NOVA] Part three is about Messages. Five things I wish somebody had told me on my very first day.",
         "[w: NOVA] Part four is a whole day with me and my phone. From the alarm clock in the morning to bedtime.",
         "[w: NOVA] And the last part is my favorite. Seeing the grandkids' faces, without anybody fighting with the phone."],
  final=["[w: NOVA] That's everything. Thirteen settings, free tools, Messages tricks, a day with your phone, and FaceTime. You did the whole thing.",
         GUIA, "[w: NOVA] Tell me below. Which one will you use first? I read every comment.", FIM],
  desc="The 13 iPhone settings to change now, made for eyes and hands over 60, plus four bonus parts: 7 things your iPhone does for free, 5 Messages tricks, a whole day with the iPhone, and FaceTime with the family. Slowly, one screen at a time."),
 "L03": dict(num=62, partes=[51, 25, 21, 35], thumb="p03 (thumbs-parasita), original rExDQd6hsMU",
  titulo="iPhone Users Over 60: Turn This OFF Immediately! (your phone is listening)",
  nomes=["Your phone is listening", "Take your address book back from the apps", "A tracker is following you: your first 5 minutes", "Make your iPhone answer scam calls first"],
  plano=["[w: NOVA] This is the complete guide. After the listening, three more parts. The apps that copied your address book.",
         "[w: NOVA] What to do if your phone says a tracker is following you. And how to make your iPhone answer scam calls for you."],
  ponte=["[w: NOVA] Part two. The apps that listen are only half of it. Some apps quietly copied your whole address book.",
         "[w: NOVA] Part three is about a message nobody wants to see. Something is moving with you. Here's exactly what to do.",
         "[w: NOVA] And the last part. Scam calls. Let your iPhone pick up first, so you never have to."],
  final=["[w: NOVA] That's the whole guide. Your microphone, your address book, trackers, and scam calls. Your phone just got a lot more loyal to you.",
         GUIA, "[w: NOVA] Tell me below. How many apps had your microphone? I read every comment.", FIM],
  desc="Turn off the iPhone settings that let your phone and your apps listen, then take your address book back from the apps that copied it, learn the first 5 minutes when your iPhone says a tracker is moving with you, and make your iPhone answer scam calls first. For iPhone users over 60."),
 "L04": dict(num=63, partes=[52, 42, 36, 32, 33], thumb="p04 (thumbs-parasita), original jdQWWmJ4Bms",
  titulo="iOS 27 Settings You NEED To Turn Off NOW! (Seniors Edition)",
  nomes=["iOS 27 settings to turn off", "One week with Apple Intelligence", "10 iPhone tricks in 10 minutes", "Silence your iPhone at night, still get family calls", "Typing made easy, in 5 levels"],
  plano=["[w: NOVA] This is the complete guide to the new software. After the six settings, I'll show you what's actually worth keeping.",
         "[w: NOVA] A week with Apple Intelligence. Ten quick tricks. A quiet night that still lets family through. And easier typing. Chapters are in the description."],
  ponte=["[w: NOVA] Part two. I ignored Apple Intelligence for a whole year. Then I tried it for one week. Here's my honest diary.",
         "[w: NOVA] Part three is fast. Ten tricks in ten minutes. And number seven saves every recipe.",
         "[w: NOVA] Part four is for your nights. A quiet phone that still rings when family really needs you.",
         "[w: NOVA] And the last part. Typing on that little glass keyboard, from hunt and peck to easy, in five levels."],
  final=["[w: NOVA] That's everything. The new settings, Apple Intelligence, ten tricks, quiet nights, and easier typing. Your phone has the new software, your way.",
         GUIA, "[w: NOVA] Tell me below. What surprised you most after the update? I read every comment.", FIM],
  desc="The iOS 27 settings to turn off now, then what's worth keeping: one week with Apple Intelligence, 10 iPhone tricks in 10 minutes, silencing your iPhone at night while family calls still ring, and typing made easy in 5 levels. For iPhone users over 60."),
 "L06": dict(num=65, partes=[53, 20, 46, 40, 45], thumb="p05 (thumbs-parasita), original dGgvg4XEYrw",
  titulo="iPhone 17 - First 13 Things To Do! (Seniors Edition)",
  nomes=["First 13 things to do", "Your passwords may have leaked", "Lock the setting thieves use", "My 10-minute Sunday routine", "Paying with your iPhone: is it safe?"],
  plano=["[w: NOVA] This is the complete guide for a new iPhone. After the thirteen, four more parts to keep it safe for years.",
         "[w: NOVA] Leaked passwords. The setting thieves use first. A ten-minute Sunday routine. And paying with your phone. Chapters are in the description."],
  ponte=["[w: NOVA] Part two. One of your passwords has probably leaked somewhere. Your iPhone already keeps the list.",
         "[w: NOVA] Part three takes two minutes. It's the setting a thief uses to hide your stolen iPhone. Let's lock it.",
         "[w: NOVA] Part four is my Sunday routine. Ten minutes, with a cup of coffee, and the phone stays in good shape.",
         "[w: NOVA] And the last part. Paying at the store with your iPhone. Is it safer than your card? Let's see what the store sees."],
  final=["[w: NOVA] That's everything for your new iPhone. Thirteen first steps, your passwords, the thief lock, a Sunday routine, and safe paying.",
         GUIA, "[w: NOVA] Tell me below. Which one did the grandkids forget? I read every comment.", FIM],
  desc="The first 13 things to do on a new iPhone 17, then four parts to keep it safe for years: leaked passwords, the setting thieves use to hide a stolen iPhone, a 10-minute Sunday routine, and paying with your iPhone at the store. For iPhone users over 60."),
 "L07": dict(num=66, partes=[54, 24, 44, 38, 43], thumb="p06 (thumbs-parasita), original DdsLZmUsAVA",
  titulo="15 Signs Someone Is TRACKING Your iPhone & How To Stop It (Seniors Edition)",
  nomes=["15 signs someone is tracking you", "Your iPhone as a hearing helper", "My iPhone health report card", "Slow, frozen iPhone? 5 fixes", "A road trip with no signal"],
  plano=["[w: NOVA] And once your phone is clean, we'll give it a full checkup. Hearing, health, speed, and getting around without signal.",
         "[w: NOVA] It's the complete guide, about half an hour. The chapters are in the description."],
  ponte=["[w: NOVA] Part two of the checkup. Before you buy a hearing aid, see what your iPhone can already do for your ears.",
         "[w: NOVA] Part three. My iPhone gave me a report card on my health. I got a D. Here's how I fixed it.",
         "[w: NOVA] Part four is for a slow, frozen phone. Don't buy a new one until you try these five fixes.",
         "[w: NOVA] And the last part is a story. Two and a half hours, no signal, a town I'd never seen. My iPhone got me there."],
  final=["[w: NOVA] That's the whole checkup. No trackers, better hearing, your health, a faster phone, and maps that work anywhere.",
         GUIA, "[w: NOVA] Tell me below. Did you find anything on your phone? I read every comment.", FIM],
  desc="15 signs someone is tracking your iPhone and how to stop each one, then a full iPhone checkup: hearing help built into your iPhone, the Health app report card, 5 fixes for a slow or frozen iPhone, and maps that work with no signal. For iPhone users over 60."),
 "L08": dict(num=67, partes=[55, 19, 27, 37], thumb="p07 (thumbs-parasita), original -0C9rt84MdM",
  titulo="Your iPhone Is Tracking You And Listening - TURN THIS OFF (Seniors Edition)",
  nomes=["Tracking and listening: 6 settings", "Who can see where you are right now", "The charging mistake aging your iPhone", "A tour of your Photos app"],
  plano=["[w: NOVA] This is the complete guide. After the six settings, three more parts. Who can see where you are right now.",
         "[w: NOVA] The bedtime charging mistake that ages your phone. And a tour of your Photos app, room by room. Chapters are in the description."],
  ponte=["[w: NOVA] Part two. Three questions to ask your iPhone, to see who can find you right now.",
         "[w: NOVA] Part three. There's a bedtime charging mistake that's quietly aging your iPhone. Let's fix it tonight.",
         "[w: NOVA] And the last part. A friend of mine thought she lost every birthday photo. Her iPhone had them all along."],
  final=["[w: NOVA] That's everything. Tracking, listening, who can see you, a healthier battery, and your photos, safe and easy to find.",
         GUIA, "[w: NOVA] Tell me below. Which app surprised you most? I read every comment.", FIM],
  desc="Turn off the iPhone settings that track you and listen, ask your iPhone who can see where you are right now, stop the bedtime charging mistake that ages your battery, and take a tour of the Photos app. For iPhone users over 60."),
 "L09": dict(num=68, partes=[18, 17, 13, 23], thumb="sem original (não é parasita): fazer no estilo das parasitas",
  titulo="If You Fell Right Now, Would Your iPhone Get You Help in Time?",
  nomes=["If you fell right now", "Spot the fake bank website", "What your iPhone really costs each month", "Knock twice on the back of your iPhone"],
  plano=["[w: NOVA] This is the complete guide, about half an hour. After the fall, three more parts. Spotting a fake bank website.",
         "[w: NOVA] Adding up what your iPhone really costs you each month. And a hidden button on the back of your phone. Chapters are in the description."],
  ponte=["[w: NOVA] Part two is a game. Real or fake. Four bank websites, and only some of them are real.",
         "[w: NOVA] In part three, grab a pen. We're adding up what your iPhone really costs you, every single month.",
         "[w: NOVA] And the last part. Knock twice on the back of your iPhone, and watch what happens."],
  final=["[w: NOVA] That's everything. Help when you fall, fake websites, your real monthly cost, and a secret button. You did the whole thing.",
         GUIA, "[w: NOVA] Tell me below. Did you set up the fall settings today? I read every comment.", FIM],
  desc="Get your iPhone ready to call for help if you fall, then spot a fake bank website before it gets your password, add up what your iPhone really costs each month, and use the hidden Back Tap button. For iPhone users over 60."),
}
for nome, c in V.items():
    e = json.loads(subprocess.run([sys.executable, str(R / "walt/longos/esboco.py"), str(c["num"]), c["titulo"], *map(str, c["partes"])],
                                  capture_output=True, text=True, check=True).stdout)
    L0 = [l for l in (R / f"walt/video{c['partes'][0]}/roteiro.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    k = 0
    while L0[k].startswith("[w:"): k += 1
    p0 = e["partes"][0]; p0["cortar"] = [n for n in p0["cortar"] if n > k]
    p0["trocar"] = {str(k): [L0[k - 1]] + c["plano"]}
    for i, p in enumerate(e["partes"]):
        p.pop("antes", None)                 # a ponte no fim da parte anterior já abre esta ("Part two ...")
        if i < len(e["partes"]) - 1: p["depois"] = [c["ponte"][i]]
    e.update(abertura=[], final=c["final"], nomes_partes=c["nomes"], cap0=c["nomes"][0], thumb=c["thumb"], descricao=c["desc"])
    rev = e.pop("_revisar")
    (R / f"walt/longos/{nome}.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
    print(nome, c["num"], "revisar:", len(rev))
