"""Builds /guides/ for knoortools.com:  py guides-src/build.py
Edit the text here, not in guides/*.html (those are overwritten). This folder is not served (.assetsignore).
Each guide: slug, title, short card text, search description, date, body HTML.
Guides in other languages are in langs.py and go to guides/<language>/."""
import html, json, pathlib, re
from langs import UI, TR, DATE as TR_DATE

OUT = pathlib.Path(__file__).resolve().parent.parent / "guides"
SITE = "https://knoortools.com"
CONV = "https://converter.knoortools.com"
DATE = ("2026-12-26", "26 December 2026")

G = []
def guide(slug, title, card, desc, body, group):
    G.append(dict(slug=slug, title=title, card=card, desc=desc, body=body.strip(), group=group))

guide("send-large-video-on-whatsapp", "How to send a large video on WhatsApp",
"The size limits, the quality trade-off, and three ways to send it.",
"WhatsApp refuses your video or ruins the quality? Learn the size limits, how to work out the right quality, and when to send it as a document.",
f"""
<p>A phone records far more detail than a chat needs. One minute of 4K video can be over 300 MB, while WhatsApp wants a normal video message to be 100 MB or less. So the app either refuses the video or squeezes it until faces turn to blocks. You can avoid both by choosing how the video gets smaller, instead of leaving that to WhatsApp.</p>
<h2>What WhatsApp allows</h2>
<p>WhatsApp's help pages give these figures at the time of writing. They have changed before, so check <a href="https://faq.whatsapp.com/453914586839706/" rel="noopener">the official page</a> if your video is close to the edge.</p>
<table><tr><th>How you send it</th><th>Limit</th><th>What happens to the picture</th></tr>
<tr><td>Video, fast connection</td><td>100 MB</td><td>Sent at up to 720p by default</td></tr>
<tr><td>Video, slow connection</td><td>64 MB</td><td>Sent at up to 480p by default</td></tr>
<tr><td>Document</td><td>2 GB</td><td>Not changed at all</td></tr></table>
<h2>Way 1: cut it first</h2>
<p>Most long videos contain one part that matters. Removing the rest costs no quality at all, so always try this before anything else. In your phone's gallery, open the video, choose Edit, and drag the two ends of the strip. A two-minute clip cut to thirty seconds is a quarter of the size.</p>
<h2>Way 2: make it smaller yourself</h2>
<p>If you need the whole video, lower the resolution. On a phone screen, 720p still looks sharp, and 480p is fine for someone talking to the camera.</p>
<p>To see what will fit, divide the size limit by the length. Multiply the megabytes by 8, then divide by the seconds. The answer is the <b>bitrate</b> in megabits per second (Mbps), which is how much data each second may use.</p>
<table><tr><th>Length</th><th>Bitrate that fits 100 MB</th><th>Sensible resolution</th></tr>
<tr><td>2 minutes</td><td>6.7 Mbps</td><td>1080p</td></tr>
<tr><td>5 minutes</td><td>2.7 Mbps</td><td>720p</td></tr>
<tr><td>10 minutes</td><td>1.3 Mbps</td><td>480p</td></tr>
<tr><td>20 minutes</td><td>0.7 Mbps</td><td>360p, or send it another way</td></tr></table>
<p>Our free <a href="{CONV}/compress-video-for-whatsapp/">WhatsApp video compressor</a> opens with 480p already chosen. It works inside your browser, so the video is not uploaded anywhere. If the result is much smaller than it needs to be, run it again at 720p.</p>
<h2>Way 3: send it as a document</h2>
<p>Use this when quality matters, for example for a client, a printer or an editor. In the chat, tap the attachment button, choose <b>Document</b>, and pick the video from your files. WhatsApp sends the original file untouched.</p>
<p>There are two costs. The other person must download the whole file before watching, which hurts on mobile data. And the file keeps its original format, so an iPhone video in HEVC may not open on an older Android phone or a Windows PC.</p>
<h2>Which one should you use?</h2>
<ul><li><b>Family clip or a joke:</b> cut it and send it as a normal video.</li>
<li><b>Long speech or lesson:</b> 480p. The voice matters more than the picture.</li>
<li><b>Work you are being paid for:</b> document, or a link from Google Drive or OneDrive.</li></ul>
<h2>If it still fails</h2>
<p>When a small video is refused, size is not the problem. The format is. WhatsApp is happiest with MP4 files that hold H.264 video and AAC sound. MKV, AVI and WMV files need converting first; see <a href="{CONV}/whatsapp-video-not-supported/">fixing "video format not supported"</a>.</p>
""", "Video")

guide("video-formats-explained", "MP4, MKV, MOV or AVI: what the letters really mean",
"Why two MP4 files can behave differently, and which format to choose.",
"A plain explanation of video containers and codecs, why one MP4 plays and another does not, and which format to use for phones, TVs and editing.",
f"""
<p>People often say "my TV can't play MKV" or "MP4 is the good one". That is half right. The letters at the end of a file name describe only the box. What is inside the box usually decides whether the video plays.</p>
<h2>The box and what is inside</h2>
<p>A video file has at least two things in it: moving pictures and sound. Both are compressed, because raw video is enormous. The method used to compress them is called a <b>codec</b>. The file that holds the results together, with timing and sometimes subtitles, is called a <b>container</b>.</p>
<p>MP4, MKV, MOV and AVI are containers. H.264, HEVC (also called H.265), VP9 and AV1 are video codecs. AAC, MP3, AC-3 and Opus are sound codecs.</p>
<p>That is why two files that both end in .mp4 can behave differently. One may hold H.264, which almost everything plays. The other may hold HEVC, which many older devices do not. The name gives you no warning.</p>
<h2>The common containers</h2>
<table><tr><th>File</th><th>Where you meet it</th><th>Good for</th><th>Trouble</th></tr>
<tr><td>MP4</td><td>Phones, cameras, websites</td><td>Sharing with anyone</td><td>Few; check the codec inside</td></tr>
<tr><td>MOV</td><td>iPhone and Mac</td><td>Editing on Apple devices</td><td>Some Windows and Android apps</td></tr>
<tr><td>MKV</td><td>Films, screen recorders</td><td>Several languages and subtitles in one file</td><td>iPhones, some TVs, many editors</td></tr>
<tr><td>AVI</td><td>Old cameras and DVD players</td><td>Old equipment</td><td>Large files, poor support on phones</td></tr>
<tr><td>WebM</td><td>Websites, browser recordings</td><td>Playing inside a web page</td><td>Editors and some phones</td></tr></table>
<h2>The common video codecs</h2>
<ul><li><b>H.264:</b> the safe choice. Nearly every phone, TV, computer and website made in the last fifteen years plays it.</li>
<li><b>HEVC (H.265):</b> roughly the same picture in a much smaller file. New iPhones record in it by default. Older computers and TVs may show a black screen or play only the sound.</li>
<li><b>VP9 and AV1:</b> modern and efficient, used mostly on the web. Newer devices handle them well; older ones struggle.</li></ul>
<h2>Changing the box without touching the video</h2>
<p>If an MKV already holds H.264 video and AAC sound, it can be moved into an MP4 without compressing it again. This is called <b>remuxing</b>. It takes seconds and loses nothing, because the pictures are copied exactly as they are.</p>
<p>If the codec itself is the problem, the video must be <b>re-encoded</b>: every frame is unpacked and compressed again. That is slower, and a little detail is lost each time. So re-encode once, from the best copy you have, and do not convert the same file again and again.</p>
<p>In our <a href="{CONV}/">free converter</a>, this is the Fast mode switch. When it is on, the converter copies whatever already fits and re-encodes only what does not. If a file made with Fast mode still will not play, switch it off and convert again, because the codec was the problem.</p>
<h2>How to see what is inside a file</h2>
<ul><li><b>Windows:</b> VLC, a free player, shows it under Tools, Codec Information.</li>
<li><b>Mac:</b> open the file in QuickTime Player and choose Window, Show Movie Inspector.</li></ul>
<h2>The short answer</h2>
<p>To share a video, use MP4 with H.264 video and AAC sound. To keep an original, leave it exactly as the camera made it, and convert a copy.</p>
""", "Video")

guide("usb-video-not-playing-on-tv", "Why your TV won't play a video from a USB stick",
"Work out in five minutes if it's the stick, the file or the sound.",
"TV says format not supported, shows a black screen or has no sound? Check the USB stick, the video codec, the resolution and the audio in the right order.",
f"""
<p>The video plays on your laptop, you copy it to a USB stick, and the TV shows "file not supported". Or it shows the picture with no sound. The message rarely tells you the reason, but what you see on the screen usually does.</p>
<h2>Start with what you see</h2>
<table><tr><th>What happens</th><th>Most likely reason</th></tr>
<tr><td>The TV does not notice the stick</td><td>The stick's file system or the USB port</td></tr>
<tr><td>The stick opens but the file is missing from the list</td><td>The container, such as MKV or MOV</td></tr>
<tr><td>"Not supported", or a black screen with sound</td><td>The video codec or the resolution</td></tr>
<tr><td>Picture but no sound</td><td>The audio codec, often DTS</td></tr>
<tr><td>It plays but stutters</td><td>A bitrate too high for the TV or the stick</td></tr></table>
<h2>1. The stick itself</h2>
<p>USB sticks can be formatted in different ways. FAT32 is read by almost every TV, but it cannot hold a single file larger than 4 GB. If copying a long film stops with "file too large" while the stick still has space, that is why. exFAT has no such problem, and most newer TVs read it. Many TVs also read NTFS, the Windows format.</p>
<p>Formatting a stick erases everything on it, so copy your files off first. Also try the other USB port: on some TVs one port is meant only for power or service.</p>
<h2>2. The video inside</h2>
<p>A TV decodes video with a chip chosen when the TV was made. New codecs cannot always be added later with an update. A TV from 2014 may play H.264 perfectly and know nothing about HEVC, which is what many phones record today.</p>
<p>Resolution matters too. A Full HD TV often cannot open a 4K file at all, even though it seems it should simply shrink the picture. Very high frame rates, such as 120 frames per second from a phone's slow-motion mode, can fail in the same way.</p>
<h2>3. The sound</h2>
<p>Films often carry DTS or other cinema sound formats. Several TV makers have dropped DTS on some models, so the picture plays in silence. The fix is to convert the sound to AAC. The picture does not need to change.</p>
<h2>The settings that play nearly everywhere</h2>
<ul><li>Container: MP4</li><li>Video: H.264, 1920 × 1080 or smaller, 30 frames per second or fewer</li><li>Sound: AAC, stereo</li><li>File name: short, with plain letters and numbers</li></ul>
<p>Our page for <a href="{CONV}/video-not-playing-on-tv/">videos that won't play on a TV</a> makes this kind of file in your browser. Convert one short video first and test it on the TV. If it plays, do the rest. That saves you from converting twenty files with the wrong setting.</p>
<h2>Subtitles</h2>
<p>If you have subtitles in a separate .srt file, give it exactly the same name as the video and put both in the same folder: <code>holiday.mp4</code> and <code>holiday.srt</code>. If Arabic, Urdu or Hindi letters show as question marks, open the .srt file in Notepad on Windows, choose Save as, and set the encoding to UTF-8.</p>
<h2>When converting is not worth it</h2>
<p>If you watch files from a USB stick often, a small streaming stick or box may be a better answer. Its player apps handle far more formats than most built-in TV players. For one or two family videos, converting is quicker and free.</p>
""", "Video")

guide("video-file-size-calculator", "How big will my video be? The simple sum behind every file size",
"One small sum tells you the size before you record or convert.",
"Learn the easy formula for video file size, with a table of sizes per minute and worked examples for email, chat and phone storage.",
f"""
<p>Video sizes look random. A ten-minute lecture can be smaller than a twenty-second clip of a football match. There is a simple rule behind it, and once you know it you can plan storage, uploads and email attachments without trial and error.</p>
<h2>The rule</h2>
<p class="box">Size in MB = bitrate in Mbps × seconds ÷ 8</p>
<p>Bitrate is the amount of data used for each second of video. It is measured in mega<b>bits</b>, while file sizes are in mega<b>bytes</b>. One byte is eight bits, which is why you divide by 8.</p>
<p>Notice what is missing: resolution. A 4K video and a 480p video with the same bitrate and length are the same size. The 4K one would just look worse, because the same data has to cover many more pixels.</p>
<h2>Size of one minute</h2>
<table><tr><th>Bitrate</th><th>One minute</th><th>One hour</th><th>Typical use</th></tr>
<tr><td>1 Mbps</td><td>7.5 MB</td><td>450 MB</td><td>480p, a person talking</td></tr>
<tr><td>2.5 Mbps</td><td>19 MB</td><td>1.1 GB</td><td>720p for sharing</td></tr>
<tr><td>5 Mbps</td><td>38 MB</td><td>2.3 GB</td><td>1080p for sharing</td></tr>
<tr><td>16 Mbps</td><td>120 MB</td><td>7.2 GB</td><td>1080p straight from a camera</td></tr>
<tr><td>45 Mbps</td><td>338 MB</td><td>20 GB</td><td>4K straight from a camera</td></tr></table>
<p>The last column is a rough guide. Phones and cameras differ, and most change the bitrate from moment to moment.</p>
<h2>Example 1: a video for email</h2>
<p>Gmail and Outlook.com allow attachments up to 25 MB. But files grow by about a third when they travel by email, because they are turned into text on the way. So aim for 18 MB.</p>
<p>Your video is 90 seconds long. 18 × 8 ÷ 90 = 1.6 Mbps. That is comfortable for 480p and a bit thin for 720p. The <a href="{CONV}/compress-video-for-email/">email video compressor</a> starts at 360p, which leaves room to spare; you can raise it to 480p.</p>
<h2>Example 2: space for a wedding</h2>
<p>You want to film three hours in 1080p at 16 Mbps. Three hours is 10,800 seconds. 16 × 10,800 ÷ 8 = 21,600 MB, or about 22 GB. A phone with 15 GB free will stop before the end. Empty it first or bring a second phone.</p>
<h2>Example 3: how long is the upload?</h2>
<p>The same sum works for time. Your internet can send 10 Mbps and the file is 500 MB. 500 × 8 ÷ 10 = 400 seconds, nearly seven minutes. Use your <b>upload</b> speed here. On most home connections it is far lower than the download speed in the advert.</p>
<h2>Why movement makes files bigger</h2>
<p>Video compression works by storing what changed since the last picture. In a lecture, almost nothing changes. In a football match, leaves in the wind or falling confetti, everything does. For equal quality, a busy scene may need several times the bitrate of a calm one.</p>
<p>This also gives you a free way to get smaller, better-looking files: put the phone on something steady. A shaking hand changes every pixel in every frame.</p>
<h2>What to lower first</h2>
<ol><li><b>Length.</b> Cutting the parts you don't need costs no quality.</li>
<li><b>Resolution.</b> From 4K to 1080p is hard to notice on a phone.</li>
<li><b>Frame rate.</b> 60 frames per second is useful for sport. For talking, 30 is enough.</li>
<li><b>Quality setting.</b> Lower this last, because it is what people notice first.</li></ol>
""", "Video")

guide("scan-documents-with-phone", "How to scan documents with your phone so they look professional",
"Light, angle and paper tricks that matter more than the app.",
"Get clean, readable scans from a phone camera: lighting, shadows, resolution, colour or black and white, and how to check the result.",
"""
<p>When a bank, university or visa office sends a phone scan back, the cause is usually simple: a shadow, a cut-off edge, blurred small print or a file that is too large. None of these needs a better phone. They need a better thirty seconds before you press the button.</p>
<h2>Set up the paper</h2>
<ul><li><b>Flatten it.</b> Fold lines catch the light and look like dark stripes. Bend the paper gently the other way, or leave it under a heavy book for ten minutes.</li>
<li><b>Use a dark, plain surface.</b> Scanning apps find the edges of the page by contrast. White paper on a white table confuses them. A dark table, a cloth or a folder is ideal.</li>
<li><b>Take it out of the plastic.</b> Sleeves and lamination reflect light. If a card is laminated, tilt it slightly until the bright spot moves off the text.</li></ul>
<h2>Get rid of your own shadow</h2>
<p>This is the most common fault. When you lean over a page with a ceiling light behind you, your head and phone darken the middle of it.</p>
<p>Turn so that the light comes from the side, not from behind you. A window during the day is best. If you have only a ceiling lamp, stand on the other side of the table, so your shadow falls away from the paper. Avoid the flash: it leaves a bright patch in the middle and dark corners.</p>
<h2>Hold the phone right</h2>
<p>Keep the phone level with the page, directly above it, so that the paper looks like a rectangle and not like a road going into the distance. Apps can straighten a tilted page, but they do it by stretching the far end, which makes small letters there soft.</p>
<p>Don't go too close. Phones cannot focus on something very near. Stay about 30 to 40 cm away and fill most of the screen with the page. Tap on the text to focus, wait a second, then shoot.</p>
<h2>How sharp is sharp enough?</h2>
<p>Offices often ask for "300 dpi", which means 300 dots for each inch of paper. Phones don't have a dpi setting, but you can work it out. An A4 page at 300 dpi is 2480 × 3508 pixels, about 8.7 megapixels.</p>
<table><tr><th>Quality</th><th>A4 page in pixels</th><th>Good for</th></tr>
<tr><td>150 dpi</td><td>1240 × 1754</td><td>Reading on a screen</td></tr>
<tr><td>200 dpi</td><td>1654 × 2339</td><td>Most forms and applications</td></tr>
<tr><td>300 dpi</td><td>2480 × 3508</td><td>Printing again, small print, stamps</td></tr></table>
<p>Almost any phone camera can do this, as long as the page fills the picture. If the paper covers only half of the photo, you lose half of the detail.</p>
<h2>Colour, grey or black and white</h2>
<ul><li><b>Colour</b> for passports, ID cards, certificates and anything with a stamp or a blue signature. Many offices use the colour to see that it is an original.</li>
<li><b>Grey</b> for pages with photos or pencil.</li>
<li><b>Black and white</b> for plain printed text. It gives the smallest file, but it can swallow faint stamps and thin handwriting.</li></ul>
<h2>Check before you send</h2>
<ol><li>All four corners are visible.</li><li>Zoom in on the smallest text, usually at the bottom. Can you read it?</li><li>Numbers such as passport and account numbers are clear, with no glare on them.</li><li>Pages are in the right order and the right way up.</li><li>The file name says what it is: <code>passport-ahmed-khan.pdf</code>, not <code>IMG_4821.pdf</code>.</li></ol>
<h2>Keep private papers private</h2>
<p>A scan of a passport is enough for someone to misuse your name. Some free scanning apps copy your pages to their own servers, so check the privacy page before scanning an ID. When you send an ID copy for one purpose, write that purpose and the date across a blank part of the copy, if the office accepts it. Delete old ID scans from chats when they are no longer needed.</p>
<p>We are testing our own scanner, <a href="/noorscan/">NoorScan</a>. It puts both sides of an ID card on one page and keeps your scans on the phone. It is not out yet.</p>
""", "Documents")

guide("make-pdf-smaller-for-upload", "How to make a PDF small enough for an online form",
"Why scanned PDFs get so heavy, and what to change first.",
"Online form says your PDF is too large? Learn why scanned PDFs are heavy and how to get under 1 MB or 2 MB and still keep them readable.",
"""
<p>"Maximum file size: 2 MB." Your scanned degree certificate is 14 MB. Online forms for jobs, visas and universities are full of limits like this, and the usual reaction is to upload the document to the first PDF website in the search results. For a passport or a bank statement, that is worth avoiding, and it is often not needed.</p>
<h2>Why the file is so big</h2>
<p>There are two very different kinds of PDF.</p>
<ul><li><b>Text PDFs</b> come from Word, Excel or a website. They store letters as letters. A page is often less than 100 KB.</li>
<li><b>Scanned PDFs</b> are photographs in a PDF wrapper. Each page is a picture, so each page may weigh several megabytes.</li></ul>
<p>There is a quick test. Try to select a word with your mouse or finger. If you can highlight it, the page has real text. If you can't, it is a picture.</p>
<p>Making a scanned PDF smaller means making the pictures inside it smaller. The PDF itself weighs almost nothing.</p>
<h2>Best fix: make a new PDF from the original</h2>
<p>If the document began on a computer, don't print it and scan it again. Open it in Word or Google Docs and save it as a PDF directly. A scanned three-page CV of 9 MB can become a sharp PDF of a few hundred kilobytes, and a computer can read it. That matters, because many companies search CVs automatically.</p>
<h2>If it has to be a scan</h2>
<p>Change these in order, and check the size after each step:</p>
<ol><li><b>Remove pages nobody asked for.</b> Blank backs and covers count too.</li>
<li><b>Crop the table out of the picture.</b> The wood around your paper is detailed and takes a surprising amount of space.</li>
<li><b>Lower the resolution to 200 dpi.</b> A 300 dpi page has more than twice as many pixels as a 200 dpi page, and most people can't see the difference on a screen.</li>
<li><b>Use grey instead of colour</b>, if there is no stamp or coloured signature.</li>
<li><b>Use black and white</b> for plain printed text only. This is the strongest step.</li></ol>
<h2>Tools you already have</h2>
<ul><li><b>Word on Windows:</b> in Save As, choose PDF, then pick "Minimum size (publishing online)".</li>
<li><b>Mac:</b> open the PDF in Preview, choose File, Export, and pick the "Reduce File Size" filter. It is a strong setting, so check the result and keep the original.</li>
<li><b>Phone scanning apps:</b> most have a quality or size choice when you save or share. Choose the middle one first.</li></ul>
<h2>How many pages fit?</h2>
<p>These are rough sizes for one A4 page of a scan. Real pages vary with the paper and the camera.</p>
<table><tr><th>Type of page</th><th>Rough size</th><th>Pages in 2 MB</th></tr>
<tr><td>Colour, 300 dpi</td><td>1 to 2 MB</td><td>1</td></tr>
<tr><td>Colour, 200 dpi</td><td>300 to 600 KB</td><td>3 to 6</td></tr>
<tr><td>Grey, 200 dpi</td><td>200 to 400 KB</td><td>5 to 10</td></tr>
<tr><td>Black and white, 200 dpi</td><td>30 to 80 KB</td><td>25 or more</td></tr></table>
<h2>Mistakes that get forms rejected</h2>
<ul><li>Renaming a photo from <code>.jpg</code> to <code>.pdf</code>. The name changes, the file does not, and the form refuses it.</li>
<li>Leaving a password on the PDF. The office can't open it.</li>
<li>Compressing a PDF that was already compressed. The text gets blurry and the size hardly moves. Go back to the original.</li>
<li>Splitting one document over several uploads when the form accepts only one. The last file may replace the others.</li></ul>
<h2>Before you use an online compressor</h2>
<p>If you must use one, treat it like handing a copy to a stranger. That is fine for a flyer. For a passport, a contract or medical papers, use the tools on your own device.</p>
""", "Documents")

guide("print-from-android-to-network-printer", "How to print from an Android phone to an office or home printer",
"Find the printer, add it by IP address, and fix the usual problems.",
"Print from Android without a computer: check the network, add a printer by IP address, and fix a printer that can't be found or prints strange symbols.",
"""
<p>You have the file on your phone and the printer is three metres away. Android can print to most network printers without a computer, but it often fails for a dull reason: the phone and the printer are not on the same network. Check that first and you skip most of the trouble.</p>
<h2>1. Same network</h2>
<p>Look at the Wi-Fi name on your phone. Then look at the network page in the printer's own menu. They should belong to the same network. The printer may be connected by cable instead; that is fine, as long as the cable goes to the same router or office network.</p>
<p>Three things commonly get in the way:</p>
<ul><li><b>Guest Wi-Fi.</b> It is built to keep visitors away from the office's devices, including printers.</li>
<li><b>Mobile data.</b> If your phone has left the Wi-Fi, it can't see the printer.</li>
<li><b>A VPN.</b> A VPN app can send all traffic somewhere else. Turn it off while printing.</li></ul>
<h2>2. Try the simple way</h2>
<p>Open a PDF, a photo or a web page. Tap the menu or Share, then <b>Print</b>. Android opens a preview with a list of printers at the top. Wait about twenty seconds, because the search takes a moment. If yours appears, choose it, check the paper size, and print.</p>
<p>If the list stays empty, search for "Printing" in your phone's Settings and make sure a print service is switched on. Most phones include one. Printer makers such as HP, Canon, Epson and Brother also have their own in the Play Store.</p>
<h2>3. Add the printer by IP address</h2>
<p>Phones find printers by calling out over the network and waiting for an answer. Many offices block those calls between floors or departments, so the phone finds nothing even though the printer can be reached. The way round is to give the phone the exact address.</p>
<ol><li>On the printer, open Settings, Network or Reports and look for the <b>IPv4 address</b>, for example 192.168.1.45. Many printers can print a network or configuration page that shows it.</li>
<li>On the phone, go to Settings, Printing, and open the default print service.</li>
<li>Open its menu, choose <b>Add printer</b>, then <b>Add printer by IP address</b>.</li>
<li>Type the address and save.</li></ol>
<p>Names differ a little between phone brands. If the printer moves to a new address after a power cut, ask whoever looks after the router to reserve a fixed address for it.</p>
<h2>4. Common problems</h2>
<table><tr><th>What you see</th><th>What to try</th></tr>
<tr><td>Printer found, but "offline"</td><td>Wake it by touching its panel. Restart it if it stays offline.</td></tr>
<tr><td>Pages of strange symbols</td><td>The printer got a language it can't read. Stop the job and use the maker's own print service.</td></tr>
<tr><td>The job leaves the phone, but no paper</td><td>The office printer may want a PIN or a card. Look for held or stored jobs on its screen.</td></tr>
<tr><td>Edges are cut off</td><td>The document is Letter size and the paper is A4, or the other way round. Choose the right paper in the preview.</td></tr>
<tr><td>Colour comes out grey</td><td>Check the colour setting in the preview. Some offices also block colour for some users.</td></tr></table>
<h2>Print Word and Excel files as PDF</h2>
<p>An Office file can look different on a phone, because the phone may not have the same fonts. Export it as a PDF first and check it. A PDF keeps every line where it was. In Excel, set the print area and choose "fit to one page wide" before you export, or one table may spread over twelve sheets.</p>
<h2>One app for every brand</h2>
<p>If you use printers of different makes, a separate app for each one gets tiring. We are testing <a href="/noorprint/">NoorPrint</a>, an Android app that prints to network printers of any brand that accept a standard way of printing. It is not out yet, so try the steps above first.</p>
<h2>A note on privacy</h2>
<p>Paper in the tray can be read by anyone who walks past. For payslips and ID copies, stand at the printer before you tap Print, or use the printer's private or PIN printing if it has it.</p>
""", "Documents")

guide("record-clear-voice-at-home", "How to record a clear voice at home without a studio",
"The room and the distance matter more than the microphone.",
"Record clean voice-overs and podcasts at home with a phone or a cheap microphone: choosing the room, distance, levels, format and a short test.",
"""
<p>Beginners often buy a better microphone and are surprised that it sounds the same, or worse. A good microphone in a bad room records the bad room very clearly. Fix the room and the distance first. They cost nothing and make the biggest difference.</p>
<h2>Choose the room with your ears</h2>
<p>Clap once, loudly, and listen. If you hear a ring or a "tail" after the clap, your voice will sound hollow there. Bare walls, tiles and glass reflect sound. Curtains, beds, carpets and clothes swallow it.</p>
<ul><li>The best room in most homes is a bedroom. An open wardrobe full of clothes in front of you works even better.</li>
<li>The worst are the kitchen and the bathroom.</li>
<li>Don't sit in the exact middle of the room or close against a bare wall.</li></ul>
<p>Then listen for a minute in silence. Switch off the air conditioner and the fan, and close the window. You stop noticing a fridge after a while, but the microphone does not. If it is too hot to go without the air conditioner, cool the room first and record in short takes.</p>
<h2>Get close, but not in front</h2>
<p>Stay about a hand's width from the microphone, 15 to 20 cm. If you double the distance, your voice reaches the microphone much weaker while the noise of the room stays the same. This is why recordings made from across a table sound far away.</p>
<p>Don't speak straight into it. Letters such as P and B push out a puff of air that makes a thud. Place the microphone slightly to the side of your mouth, pointing at it, so the air passes by.</p>
<p>With a phone, speak towards the bottom edge, where the main microphone usually is. Take off a thick case if it covers the hole. Rest the phone on a folded towel, so that it doesn't pick up knocks from the table.</p>
<h2>Set the level</h2>
<p>If your recorder has a meter, speak at your normal loudness and look for peaks between &minus;12 and &minus;6 dB. If it touches 0, the sound is <b>clipped</b>: the tops of the waves are cut off, and it crackles. Quiet recordings can be raised later. Clipped ones can't be fully repaired. When unsure, record a little too quietly.</p>
<h2>Which format?</h2>
<table><tr><th>Format</th><th>One minute, mono</th><th>Use it for</th></tr>
<tr><td>WAV, 48 kHz, 16-bit</td><td>about 5.8 MB</td><td>Recording and editing</td></tr>
<tr><td>MP3, 128 kbps</td><td>about 1 MB</td><td>Sending the finished file</td></tr></table>
<p>Record in WAV if your app allows it, edit that, and make an MP3 only at the very end. Each time you save an MP3 again, a little quality is lost. Mono is enough for one voice, and half the size of stereo.</p>
<h2>Make a one-minute test</h2>
<p>Record one minute, put on headphones, and listen for four things: echo, hum, thuds on P and B, and rustling clothes. Fix what you hear and test again. Five minutes spent here can save you from recording an hour twice.</p>
<h2>While you record</h2>
<ul><li>Begin with ten seconds of silence. Noise removal tools use it to learn what your room sounds like.</li>
<li>When you make a mistake, don't stop. Pause, clap once, and say the sentence again from the beginning. The clap makes a tall spike that is easy to find when you edit.</li>
<li>Drink water at room temperature, and keep the glass away from the microphone.</li>
<li>Stand up if you can. You breathe better, and you sound more awake.</li></ul>
<h2>Then a light edit</h2>
<p>Cut the mistakes, remove a little noise, and even out the volume. Our Windows editor <a href="/shahvoice/">ShahVoice</a> can turn speech into text, so you delete a wrong sentence by deleting its words. For anything noisy, read <a href="/guides/remove-background-noise-from-recording">how to remove background noise</a> first.</p>
""", "Audio")

guide("remove-background-noise-from-recording", "How to remove background noise without ruining the voice",
"Which noises can be removed, which can't, and in what order to work.",
"Learn which background noises can be cleaned, why voices turn metallic, and the right order for noise removal, EQ and volume when you edit audio.",
"""
<p>Noise removal looks like magic in adverts. In practice, the result depends on what kind of noise you have. Knowing the kind tells you in advance if it is worth trying or if you should record again.</p>
<h2>Three kinds of noise</h2>
<table><tr><th>Kind</th><th>Examples</th><th>Can it be removed?</th></tr>
<tr><td>Steady</td><td>Fan, air conditioner, hiss, electric hum</td><td>Yes, usually well</td></tr>
<tr><td>Sudden</td><td>Door, cough, phone buzz, click</td><td>Between words yes; under words, partly</td></tr>
<tr><td>Changing</td><td>Traffic, music, other people talking, echo</td><td>Only partly, and with a cost</td></tr></table>
<p>Steady noise is easy because the software can learn it. It listens to a moment when nobody speaks, notes how strong each pitch is, and takes that amount away everywhere. Other voices are hard, because they are made of the same kind of sound as yours.</p>
<h2>Why voices go metallic</h2>
<p>If you take away too much, the software begins to remove parts of the voice as well. Soft sounds like S, F and H suffer first. The voice then sounds watery or robotic, as on a bad phone line.</p>
<p>Listeners forgive a little steady hiss. After a few seconds they no longer hear it. They don't forgive a robot. So aim for <b>less</b> noise, not for none.</p>
<h2>Work in this order</h2>
<ol><li><b>Keep the original.</b> Make a copy and work on that.</li>
<li><b>Cut first.</b> Remove mistakes and long silences. There is no reason to clean parts you will throw away.</li>
<li><b>Cut the low rumble.</b> A high-pass filter at about 80 Hz removes traffic rumble and knocks on the table. Most voices have little there. For a very deep voice, use 60 Hz.</li>
<li><b>Remove the noise gently.</b> If your tool needs a sample, give it one or two seconds of pure room sound, without breath. Begin at a low strength and raise it until the noise stops bothering you. Then go back a little.</li>
<li><b>Even out the volume last.</b> Making it louder lifts whatever noise is left. If you do this before cleaning, you make the job harder.</li></ol>
<h2>Listen to what was taken away</h2>
<p>Some editors can play only the part they removed. This is the best test there is. If you hear just hiss, the setting is right. If you can make out words in it, you are taking away the voice, so lower the strength.</p>
<p>If your tool doesn't have this, compare one sentence before and after, on headphones and then on a phone speaker. Many people will listen on a phone.</p>
<h2>Twice gently is better than once hard</h2>
<p>For a loud fan, two light passes often sound more natural than one strong pass. Listen after each one. If the second pass makes the voice duller, undo it.</p>
<h2>Short noises between words</h2>
<p>For a cough or a click in a pause, don't use noise removal at all. Lower the volume of just that spot. Don't cut it to complete silence, because a sudden hole in the room sound is as noticeable as the cough. Copy a piece of quiet room sound over it instead.</p>
<h2>When to record again</h2>
<ul><li>Someone else is talking over the important words.</li><li>The voice crackles because it was too loud.</li><li>There is strong echo and the text is short.</li></ul>
<p>Re-recording three minutes is quicker than an hour of repair, and it will sound better. Our guide to <a href="/guides/record-clear-voice-at-home">recording a clear voice at home</a> shows how to avoid most of this.</p>
<h2>Tools</h2>
<p>Audacity is free and works on Windows, Mac and Linux. Its Noise Reduction effect uses the sample method described above. Our own <a href="/shahvoice/">ShahVoice</a> for Windows includes noise removal in its free version.</p>
""", "Audio")

guide("split-bills-with-housemates", "How to split rent and bills fairly in a shared house",
"Three fair methods with real numbers, and rules that prevent arguments.",
"Fair ways to split rent, electricity and groceries between housemates, with worked examples for different room sizes and people who were away.",
"""
<p>Most arguments in a shared house are not about large amounts. They are about small amounts that nobody wrote down, or a rule that everyone understood differently. Agree on the method before the first bill comes, and the rest is only arithmetic.</p>
<h2>Rent: equal or by room?</h2>
<p>If the rooms are similar, split the rent equally and move on. If one person has a large room with a balcony and another has a storeroom with a window, equal is not fair.</p>
<p>A good method is to divide the rent into two halves. One half pays for the shared space, such as the kitchen, the living room and the bathroom, and everyone pays the same. The other half pays for the bedrooms, by size.</p>
<p>For example, take a rent of 3,600 with three bedrooms of 20, 15 and 10 square metres:</p>
<table><tr><th>Room</th><th>Shared half (1,800 ÷ 3)</th><th>Room half (40 per m²)</th><th>Total</th></tr>
<tr><td>20 m²</td><td>600</td><td>800</td><td><b>1,400</b></td></tr>
<tr><td>15 m²</td><td>600</td><td>600</td><td><b>1,200</b></td></tr>
<tr><td>10 m²</td><td>600</td><td>400</td><td><b>1,000</b></td></tr></table>
<p>The room half is 1,800 for 45 square metres in total, which gives 40 for each square metre. If two people share a room, they divide that room's part between them, but each pays a full share of the common half.</p>
<p>One quick test for fairness: would anyone happily swap rooms at these prices? If everyone wants the same room, it is too cheap.</p>
<h2>Electricity and water: count the days</h2>
<p>When someone travels for three weeks, paying a full share feels wrong. Count the days each person was at home.</p>
<p>Say the bill is 480 and four people live in the house. Over 30 days, Sara and Omar were home for all 30, Bilal for 20 and Ali for 10. Together that is 90 days. 480 ÷ 90 = 5.33 per day.</p>
<table><tr><th>Person</th><th>Days</th><th>Pays</th></tr>
<tr><td>Sara</td><td>30</td><td>160.00</td></tr><tr><td>Omar</td><td>30</td><td>160.00</td></tr>
<tr><td>Bilal</td><td>20</td><td>106.67</td></tr><tr><td>Ali</td><td>10</td><td>53.33</td></tr></table>
<p>Use this only for bills that depend on use. Internet costs the same whether you are home or not, so divide it equally. Agree also on a minimum absence, for example seven days, so that nobody has to count weekends.</p>
<h2>Groceries: keep them simple</h2>
<p>Split only what everyone uses: rice, oil, sugar, tea, cleaning products. Personal food stays personal. Trying to divide a carton of milk by the glass costs more in goodwill than the milk is worth. If one person doesn't eat meat, leave the meat out of the shared list instead of building a special formula.</p>
<h2>Settle up with fewer payments</h2>
<p>People often pay each other back bill by bill, and the money goes round in circles. Add everything up once a month instead.</p>
<p>Three people spent 480 in total: Ali paid 300, Bilal 120 and Omar 60. A fair share is 160 each. So Ali should get back 140, Bilal owes 40 and Omar owes 100. Two payments, both to Ali, and the month is closed. Nobody needs to look at the single receipts.</p>
<h2>House rules worth writing down</h2>
<ul><li>Which day of the month everyone settles, for example three days after payday.</li>
<li>The amount above which you ask first, for example anything over 100 for the shared house.</li>
<li>How soon a receipt must be shared. "The same day, in the group" works well.</li>
<li>Who holds the deposit, and what happens to it when someone moves out.</li>
<li>How much notice to give before leaving, so the others don't suddenly pay for an empty room.</li></ul>
<p>Put it in one message, ask everyone to reply "agreed", and pin it. It takes five minutes.</p>
<h2>Paper, spreadsheet or app</h2>
<p>A notebook on the fridge works for two people. A shared spreadsheet works if one person enjoys keeping it. With three or more people, an app saves work because everyone adds their own bills. We make a free one, <a href="/splitnest/">SplitNest</a>. It splits each bill equally between the people who shared it, shows who owes whom, and counts a payment only when the person who received it confirms it.</p>
""", "Home")

CSS = """:root{--night:#12305c;--leaf:#1558d6;--ink:#0f1a2b;--mute:#53627a;--line:#dfe5ee}
*{box-sizing:border-box}
body{margin:0;font-family:Manrope,system-ui,sans-serif;color:var(--ink);background:#fff;line-height:1.7;overflow-wrap:break-word}
a{color:var(--leaf)}
.in{max-width:780px;margin:0 auto;padding:0 max(5vw,16px)}
nav{background:var(--night)}nav .in{display:flex;align-items:center;gap:20px;height:64px}
nav a{color:#fff;text-decoration:none}nav .b{font-weight:700;font-size:18px;margin-inline-end:auto}nav .sp{opacity:.85;font-size:15px}
main{padding:40px 0 56px}
h1{font-size:clamp(28px,5vw,36px);line-height:1.2;margin:0 0 10px;text-wrap:balance}
h2{font-size:21px;line-height:1.3;margin:34px 0 8px}
p{margin:0 0 14px}
.date{color:var(--mute);margin:0 0 24px;font-size:15px}
ul,ol{padding-inline-start:22px;margin:0 0 14px}li{margin:0 0 6px}
.tw{overflow-x:auto;margin:0 0 16px}
table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.5}
th,td{text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}
th{background:#f3f6fb;font-weight:700}
code{background:#f3f6fb;padding:1px 6px;border-radius:5px;font-size:.92em}
.box{background:#f3f6fb;padding:14px 18px;border-radius:10px;font-weight:700}
.more{border-top:1px solid var(--line);margin-top:40px;padding-top:6px}
.list{list-style:none;padding:0}.list li{border-bottom:1px solid var(--line);margin:0}
.list a{display:block;padding:14px 0;text-decoration:none}.list b{display:block;font-size:17px;line-height:1.4}.list span{color:var(--mute);font-size:15px}
.list a:hover b{text-decoration:underline}
footer{border-top:1px solid var(--line);padding:26px 0;color:var(--mute);font-size:14px}
footer .in{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
footer a{color:var(--mute)}
.langs{color:var(--mute);font-size:15px;margin:24px 0 0}"""

e = html.escape

EN = dict(name="English", font="", guides="Guides", apps="Our apps", about="About", contact="Contact", privacy="Privacy", terms="Terms", other="Other languages")

def versions(slug):
    """Every language this guide (or, with "", the list of guides) exists in: [(language, path)]."""
    out = [("en", f"/guides/{slug}")]
    return out + [(c, f"/guides/{c}/{slug}") for c in UI if not slug or any(t["lang"] == c and t["slug"] == slug for t in TR)]

def lang_line(slug, lang):
    links = [f'<a href="{p}" hreflang="{c}" lang="{c}">{e(UI[c]["name"] if c in UI else "English")}</a>' for c, p in versions(slug) if c != lang]
    return f'\n<p class="langs">{e((UI.get(lang) or EN)["other"])}: {" · ".join(links)}</p>' if links else ""

def shell(path, title, desc, main, ld, pic="guides", lang="en", slug=None):
    url = SITE + path
    t = UI.get(lang) or EN
    home = "/guides/" if lang == "en" else f"/guides/{lang}/"
    vs = versions(slug) if slug is not None else []
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{p}">\n' for c, p in vs + [("x-default", vs[0][1])]) if len(vs) > 1 else ""
    css = CSS.replace("font-family:Manrope,", "font-family:Manrope," + t["font"])
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · K.Noor Tools</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{alts}<meta name="google-adsense-account" content="ca-pub-3460159052728066">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/share/{pic}.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#12305c">
<link rel="icon" href="/favicon.ico?v=2" sizes="48x48"><link rel="icon" type="image/svg+xml" href="/icon.svg?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=lang == "en")}</script>
<style>
{css}
</style>
</head>
<body>
<nav><div class="in"><a class="b" href="/">K.Noor Tools</a><a class="sp" href="{home}">{t["guides"]}</a><a class="sp" href="/#apps">{t["apps"]}</a></div></nav>
<main><div class="in">
{main}
</div></main>
<footer><div class="in"><span><b>K.Noor Tools</b> · Riyadh</span><span><a href="{home}">{t["guides"]}</a> · <a href="/about">{t["about"]}</a> · <a href="/contact">{t["contact"]}</a> · <a href="/privacy">{t["privacy"]}</a> · <a href="/terms">{t["terms"]}</a></span></div></footer>
</body>
</html>
"""

def items(gs, base="/guides/"):
    return '<ul class="list">' + "".join(
        f'<li><a href="{base}{g["slug"]}"><b>{e(g["title"])}</b><span>{e(g["card"])}</span></a></li>' for g in gs) + "</ul>"

def write(name, text):
    (OUT / name).write_text(text, encoding="utf-8", newline="\n")

def wrap_tables(body):
    return re.sub(r"<table>.*?</table>", lambda m: f'<div class="tw">{m[0]}</div>', body, flags=re.S)

def build_langs(org):
    for c, t in UI.items():
        base, gs = f"/guides/{c}/", [g for g in TR if g["lang"] == c]
        (OUT / c).mkdir(exist_ok=True)
        for g in gs:
            path = base + g["slug"]
            ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"], "inLanguage": c,
                  "datePublished": TR_DATE, "dateModified": TR_DATE, "author": org, "publisher": org, "mainEntityOfPage": SITE + path}
            write(f'{c}/{g["slug"]}.html', shell(path, g["title"], g["desc"],
                  f'<article><h1>{e(g["title"])}</h1>\n<p class="date">{e(t["by"])} · {t["date"]}</p>\n{wrap_tables(g["body"])}</article>\n'
                  f'<div class="more"><h2>{e(t["more"])}</h2>{items([x for x in gs if x is not g], base)}</div>{lang_line(g["slug"], c)}',
                  ld, f'{c}-{g["slug"]}', c, g["slug"]))
        write(f"{c}/index.html", shell(base, t["index"], t["desc"],
              f'<h1>{e(t["index"])}</h1>\n<p>{e(t["lead"])}</p>\n{items(gs, base)}\n'
              f'<p><a href="{CONV}/{c}/">{e(t["tool"])}</a><br><a href="/guides/" hreflang="en">{e(t["english"])}</a></p>{lang_line("", c)}',
              {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["index"], "inLanguage": c, "url": SITE + base, "publisher": org}, "guides", c, ""))

def build():
    OUT.mkdir(exist_ok=True)
    org = {"@type": "Organization", "name": "K.Noor Tools", "url": SITE + "/"}
    for g in G:
        body = wrap_tables(g["body"])
        more = ([x for x in G if x["group"] == g["group"] and x is not g] + [x for x in G if x["group"] != g["group"]])[:3]
        path = f'/guides/{g["slug"]}'
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
              "datePublished": DATE[0], "dateModified": DATE[0], "author": org, "publisher": org, "mainEntityOfPage": SITE + path}
        write(g["slug"] + ".html", shell(path, g["title"], g["desc"],
              f'<article><h1>{e(g["title"])}</h1>\n<p class="date">By K.Noor Tools · {DATE[1]}</p>\n{body}</article>\n'
              f'<div class="more"><h2>More guides</h2>{items(more)}</div>{lang_line(g["slug"], "en")}', ld, g["slug"], slug=g["slug"]))
    groups = list(dict.fromkeys(g["group"] for g in G))
    main = ("<h1>Guides</h1>\n<p>Clear answers to everyday problems with video, documents, sound and shared bills. "
            "Something missing? <a href=\"/contact\">Tell us</a> what you are stuck on.</p>\n"
            + "\n".join(f"<h2>{e(k)}</h2>{items([g for g in G if g['group'] == k])}" for k in groups) + lang_line("", "en"))
    desc = "Practical guides from K.Noor Tools: video formats and sizes, scanning and printing from a phone, clean voice recordings and fair bill splitting."
    write("index.html", shell("/guides/", "Guides", desc, main,
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Guides", "url": SITE + "/guides/", "publisher": org}, slug=""))
    build_langs(org)
    for g in G:
        print(len(re.sub(r"<[^>]+>", " ", g["body"]).split()), "words ", g["slug"])

    # sitemap: add or refresh the guide pages, leave the rest alone
    sm = OUT.parent / "sitemap.xml"
    t = re.sub(r"  <url><loc>[^<]*/guides/[^<]*</loc>.*?</url>\n", "", sm.read_text(encoding="utf-8"))
    rows = "".join(f"  <url><loc>{SITE}/guides/{s}</loc><lastmod>{DATE[0]}</lastmod></url>\n" for s in [""] + [g["slug"] for g in G])
    rows += "".join(f"  <url><loc>{SITE}/guides/{s}</loc><lastmod>{TR_DATE}</lastmod></url>\n" for c in UI for s in [f"{c}/"] + [f'{c}/{g["slug"]}' for g in TR if g["lang"] == c])
    sm.write_text(t.replace("</urlset>", rows + "</urlset>"), encoding="utf-8", newline="\n")

if __name__ == "__main__":
    build()
