# Memes nachgestellt – Comic-Folgen für TikTok (Hochformat)

Bekannte Memes als überzeichneter Comic mit KI-Stimmen: Die Meme-Situation ist ab dem ersten Bild da, dann geht die Geschichte weiter, am Schluss die Ratefrage.

## Ablauf je Folge
1. `sh setup.sh` (einmal je Sitzung)
2. `cp -r episodes/01-distracted-boyfriend episodes/NN-name`, dann `lines.json`, `sound.py`, `scenes.js` für das neue Meme NEU schreiben (Vorlage, nicht nur Texte tauschen).
3. `bash build.sh NN-name tts` – spricht ein, prüft per Spracherkennung; Zeilen mit „PRUEFEN“ umformulieren und mit `tts <id>` neu.
4. `bash build.sh NN-name sound` – mischt Ton, schreibt time.json. Startzeiten `S` in sound.py so setzen, dass sich nichts überlappt.
5. `bash build.sh NN-name stills 0.5 3 6 ...` – sheet.jpg ansehen, Fehler beheben. Erst dann
6. `bash build.sh NN-name render videos/JJJJ-MM-TT-name.mp4` (etwa 1 Minute).

## Bausteine (lib/lib.js)
- `fig('ich'|'st'|'ka'|'mi', {t,x,y,s,bd,hd,m,smile,brow,bup,eye,pr,px,py,heart,lid,blush,red,vein,sweat,shrug,sq,lean,tilt,hx,hy,walk,ph,aL,aR,prop,lab,noblink})`: Füße bei y, Kopfmitte etwa y-655. bd/hd = Körper-/Kopfrichtung (-1 links, 1 rechts). prop: papers, phone, cup, pillow. Schilder über `ST.<figur>.lab=['ZEILE1','ZEILE2']`, `lab` ist die Größe (0 = aus).
- `talk(t,['id'])` = Mundöffnung, `shown(t,'id')` = Sprechblase, `bubble(zeilen,x,y,zielx,ziely,a,{fs,spiky})`, `sfx(text,x,y,drehung,a,größe,farbe)`, `burst(farbe1,farbe2,t)`, `street(cam,unscharf)`, `inC(cam,()=>...)`, `key(t,[[zeit,wert],...])`.
- Tiere/Requisiten: `at(x,y,s,cat)`, `dog`, `goose`, `boom`, `hand`, `popcorn`. Neue Figuren und Orte gern ergänzen (danach prüfen, dass alte Folgen noch laufen).
- Eigene Figuren je Folge in scenes.js als `ST.name={m:1 (Mann),skin,top,top2,leg,shoe,R,lab:[''],back(),front(),torso()}` anlegen (Beispiel 02-karsten); `sit:1` = sitzt, `dizzy:1` = Spiralaugen, `pL`/`pR` = Zeichenfunktion in linker/rechter Hand. `capbox(zeilen,x,y,a)` = Erzählkasten, `mbox(...)` = Umzugskarton.
- Stimmen (sid): 0–4 Frauen (1 hell, 3 lebhaft), 5–9 Männer (5 lebhaft, 9 tief).

## Regeln
- Bild 1080x1920, 25 bis 40 Sekunden. Wichtiges zwischen y=150 und y=1500 und nicht ganz rechts unten (TikTok-Knöpfe). Text darf nichts Wichtiges verdecken und nicht abgeschnitten sein.
- Oberste Bedingung des Nutzers: Jeder muss das Meme sofort erkennen. Also Pose, Situation und typische Sprüche ab Sekunde 0.
- Internationale Memes komplett auf Englisch mit typischen Internet-Phrasen, deutsche Memes komplett auf Deutsch.
- Schluss immer: „Which meme is this? Tell me in the comments!“ bzw. „Welches Meme ist das? Schreib es in die Kommentare!“ Den Meme-Namen weder im Video noch in Beschreibung oder Hashtags verraten.
- Nur Situation/Format nachstellen, mit eigenen Figuren. Nicht nachzeichnen: bekannte Figuren (Trickfilm, Spiele, Doge, Pepe, Grumpy Cat ...), das Originalfoto/-bild selbst, Gesichter oder Namen echter Personen, Logos. Keine Originaltöne, Lieder oder Liedtexte. Ist ein Meme nur mit so etwas erkennbar, ein anderes nehmen.
- Keine Memes über Unfälle, Krankheit, Kinder, Politik, Gewalt oder Bloßstellung echter Menschen.
- Ausnahme, vom Nutzer am 30.12.2026 ausdrücklich gewünscht: „Was ist denn mit Karsten los?“ ist erlaubt. Hintergrund (mein-mmo.de): 2007 stürzte ein echter Mann mit Diabetes wegen Unterzuckerung gegen eine Wand; er hat heute seinen Frieden mit dem Meme, fand aber schade, dass die Szene nie aufgelöst wurde. Deshalb: eigene Comicfigur ohne Ähnlichkeit, nur der Vorname, Slapstick wie im Trickfilm, kein Witz über die Krankheit, und am Ende eine freundliche Auflösung (Unterzuckerung, Traubenzucker, kurz hinsetzen, alles gut).
