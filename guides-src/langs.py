"""Guides in other languages, used by build.py. Not word-for-word copies: links and examples suit each language.
UI: words around the text.  TR: (language, slug, title, short card text, search description, body HTML)."""
CONV = "https://converter.knoortools.com"
DATE = "2026-12-27"

UI = {
"ja": dict(name="日本語", font='"Hiragino Sans","Yu Gothic UI","Noto Sans JP",Meiryo,', date="2026年12月27日", by="K.Noor Tools",
  guides="ガイド", apps="アプリ", more="ほかのガイド", other="ほかの言語",
  about="運営者", contact="お問い合わせ", privacy="プライバシー", terms="利用規約", free="無料ガイド",
  index="動画のガイド", lead="動画が再生できない、ファイルが大きすぎる。そんなときに役立つ、わかりやすい解説です。",
  desc="テレビで再生できない動画、動画形式の違い、ファイルサイズの計算方法をわかりやすく解説します。",
  tool="無料の動画変換ツールを使う", english="英語のガイドをすべて見る"),
"id": dict(name="Bahasa Indonesia", font="", date="27 Desember 2026", by="Oleh K.Noor Tools",
  guides="Panduan", apps="Aplikasi", more="Panduan lainnya", other="Bahasa lain",
  about="Tentang", contact="Kontak", privacy="Privasi", terms="Ketentuan", free="Panduan gratis",
  index="Panduan video", lead="Video tidak bisa diputar, atau ukurannya terlalu besar? Di sini ada penjelasan yang mudah diikuti.",
  desc="Panduan mudah tentang mengirim video besar di WhatsApp, video yang tidak bisa diputar di TV, dan perbedaan format video.",
  tool="Buka konverter video gratis", english="Lihat semua panduan dalam bahasa Inggris"),
"fr": dict(name="Français", font="", date="27 décembre 2026", by="Par K.Noor Tools",
  guides="Guides", apps="Applis", more="Autres guides", other="Autres langues",
  about="À propos", contact="Contact", privacy="Confidentialité", terms="Conditions", free="Guide gratuit",
  index="Guides vidéo", lead="Une vidéo qui refuse de s'ouvrir ou un fichier trop lourd ? Voici des explications claires, étape par étape.",
  desc="Des guides simples pour envoyer une grosse vidéo sur WhatsApp, lire une vidéo sur la télé et comprendre les formats vidéo.",
  tool="Ouvrir le convertisseur vidéo gratuit", english="Voir tous les guides en anglais"),
"hi": dict(name="हिन्दी", font='"Noto Sans Devanagari","Nirmala UI",', date="27 दिसंबर 2026", by="K.Noor Tools",
  guides="गाइड", apps="हमारे ऐप", more="और गाइड", other="दूसरी भाषाएँ",
  about="हमारे बारे में", contact="संपर्क", privacy="प्राइवेसी", terms="शर्तें", free="मुफ़्त गाइड",
  index="वीडियो गाइड", lead="वीडियो नहीं चल रहा या फ़ाइल बहुत बड़ी है? यहाँ आसान भाषा में हल मिलेगा।",
  desc="व्हाट्सऐप पर बड़ा वीडियो भेजना, टीवी पर वीडियो चलाना और वीडियो फ़ॉर्मेट का फ़र्क, आसान हिन्दी में।",
  tool="मुफ़्त वीडियो कन्वर्टर खोलें", english="सभी गाइड अंग्रेज़ी में देखें"),
}

TR = []
def tr(lang, slug, title, card, desc, body):
    TR.append(dict(lang=lang, slug=slug, title=title, card=card, desc=desc, body=body.strip().replace("{C}", f"{CONV}/{lang}")))

# ---------------------------------------------------------------- Japanese
tr("ja", "usb-video-not-playing-on-tv", "USBメモリの動画がテレビで再生できないときの原因と直し方",
"USBメモリ、動画、音声のどれが原因かを順番に確認します。",
"テレビで「再生できません」と出る、画面が黒い、音が出ない。USBメモリの形式、コーデック、解像度、音声を順番に確認して直す方法を解説します。",
"""
<p>パソコンでは見られる動画が、USBメモリでテレビにつなぐと再生できない。よくあるトラブルです。テレビのメッセージだけでは理由がわかりませんが、画面の様子を見れば、原因はかなり絞れます。</p>
<h2>まず症状を確認する</h2>
<table><tr><th>症状</th><th>考えられる原因</th></tr>
<tr><td>USBメモリが認識されない</td><td>USBメモリの形式、または差し込み口</td></tr>
<tr><td>一覧に動画が出てこない</td><td>MKVやMOVなど、ファイルの種類</td></tr>
<tr><td>「再生できません」と出る、音だけ出て画面が黒い</td><td>映像のコーデック、または解像度</td></tr>
<tr><td>映像は出るが音が出ない</td><td>音声の形式（DTSなど）</td></tr>
<tr><td>途中で止まる、カクカクする</td><td>ビットレートが高すぎる</td></tr></table>
<h2>1. USBメモリと差し込み口</h2>
<p>テレビのUSB端子には、録画用ハードディスク専用で、動画ファイルの再生には使えないものがあります。端子の横の表示か、取扱説明書を確認してください。</p>
<p><b>注意：</b>USBメモリを差したときに「登録しますか」「初期化しますか」と表示されたら、「いいえ」を選んでください。録画用として初期化すると、中のデータはすべて消えます。</p>
<p>USBメモリの形式も関係します。FAT32はほとんどのテレビで読めますが、4 GBを超えるファイルは保存できません。大きな動画にはexFATが必要ですが、古いテレビでは読めないことがあります。形式を変えると中身が消えるので、先にパソコンへコピーしておきましょう。</p>
<h2>2. 映像のコーデックと解像度</h2>
<p>同じMP4でも、中の映像の圧縮方式（コーデック）が違うことがあります。最近のスマートフォンはHEVC（H.265）で撮影することが多く、古いテレビはこれに対応していません。</p>
<p>解像度も確認してください。フルHDのテレビは、4Kの動画を縮小して表示するのではなく、まったく開けないことがよくあります。スローモーション撮影などの高いフレームレートも、再生できない原因になります。</p>
<h2>3. 音声の形式</h2>
<p>映画のファイルには、DTSなど映画館向けの音声が入っていることがあります。対応していないテレビでは、映像だけが流れて音が出ません。音声をAACに変換すれば解決します。映像を変える必要はありません。</p>
<h2>ほとんどのテレビで再生できる設定</h2>
<ul><li>ファイル形式：MP4</li><li>映像：H.264、1920 × 1080以下、30fps以下</li><li>音声：AAC、ステレオ</li><li>ファイル名：短い半角英数字</li></ul>
<p>スマートフォンで撮った動画なら<a href="{C}/hevc-to-mp4/">HEVCをMP4に変換</a>、MKVファイルなら<a href="{C}/mkv-to-mp4/">MKVをMP4に変換</a>を使ってください。どちらも無料で、動画はアップロードされず、ブラウザーの中で処理されます。4Kの動画は、解像度で1080pを選びます。</p>
<p>MKVを変換しても画面が黒いままなら、「その他のオプション」で高速モードをオフにして、もう一度変換してください。</p>
<h2>まず短い動画で試す</h2>
<p>たくさんの動画を一度に変換する前に、短いものを1本だけ変換して、テレビで確認しましょう。それが再生できたら、残りも同じ設定で変換します。設定が違っていたときに、全部やり直さずにすみます。</p>
<p>USBメモリで頻繁に動画を見るなら、テレビにつなぐストリーミング端末を使う方法もあります。再生アプリの多くは、テレビの標準機能よりもずっと多くの形式に対応しています。</p>
""")

tr("ja", "video-formats-explained", "MP4、MKV、MOV、AVIの違いとは？動画形式をやさしく解説",
"同じMP4でも再生できないことがある理由と、選び方。",
"MP4、MKV、MOV、AVIの違いと、コーデックとの関係をやさしく解説。同じMP4でも再生できるものとできないものがある理由がわかります。",
"""
<p>「MP4なら安心」「MKVは再生できない」とよく言われますが、これは半分だけ正解です。ファイル名の最後の文字が表しているのは、いわば「箱」の種類です。再生できるかどうかは、たいてい箱の中身で決まります。</p>
<h2>箱と中身</h2>
<p>動画ファイルには、映像と音声が入っています。そのままでは巨大なので、どちらも圧縮されています。圧縮の方式を<b>コーデック</b>、映像と音声をまとめる箱を<b>コンテナ</b>と呼びます。</p>
<ul><li><b>コンテナ：</b>MP4、MKV、MOV、AVI、WebM</li><li><b>映像のコーデック：</b>H.264、HEVC（H.265）、VP9、AV1</li><li><b>音声のコーデック：</b>AAC、MP3、AC-3、Opus</li></ul>
<p>同じ「.mp4」でも、中身がH.264ならほとんどの機器で再生でき、HEVCだと古い機器では再生できないことがあります。ファイル名を見ても区別はつきません。</p>
<h2>よく使われる形式の比較</h2>
<table><tr><th>形式</th><th>よく見る場所</th><th>向いている用途</th><th>注意点</th></tr>
<tr><td>MP4</td><td>スマートフォン、カメラ、ウェブ</td><td>人に送る、共有する</td><td>中のコーデックを確認</td></tr>
<tr><td>MOV</td><td>iPhone、Mac</td><td>Apple製品での編集</td><td>WindowsやAndroidの一部アプリ</td></tr>
<tr><td>MKV</td><td>映画、画面録画</td><td>複数の音声や字幕を1つにまとめる</td><td>iPhone、一部のテレビ、編集ソフト</td></tr>
<tr><td>AVI</td><td>古いカメラやDVDプレーヤー</td><td>古い機器での再生</td><td>ファイルが大きい</td></tr>
<tr><td>WebM</td><td>ウェブサイト</td><td>ウェブページでの再生</td><td>編集ソフト</td></tr></table>
<h2>H.264とHEVCはどちらがよい？</h2>
<p><b>H.264</b>は、ここ15年ほどのほぼすべての機器で再生できます。人に送るなら、これがいちばん確実です。</p>
<p><b>HEVC</b>は、同じくらいの画質でファイルがかなり小さくなります。新しいiPhoneは標準でこの形式を使います。自分の機器で保存するには便利ですが、古いパソコンやテレビでは画面が黒くなったり、音だけになったりします。</p>
<h2>画質を落とさずに形式だけ変える</h2>
<p>MKVの中身がすでにH.264とAACなら、箱だけをMP4に入れ替えられます。映像はそのままコピーされるので、画質はまったく変わらず、短い時間で終わります。</p>
<p>コーデックが原因のときは、映像を圧縮し直す必要があります（再エンコード）。時間がかかり、画質もわずかに落ちます。変換を何度も繰り返さず、元のファイルから1回だけ行うのがコツです。</p>
<p>当サイトの<a href="{C}/">無料の変換ツール</a>では、「高速モード」がこの違いにあたります。オンにすると、使える部分はそのままコピーし、必要な部分だけを変換します。できたファイルが再生できなければ、オフにしてもう一度変換してください。</p>
<h2>中身のコーデックを調べる方法</h2>
<ul><li><b>Windows：</b>無料のVLCで動画を開き、「ツール」から「コーデック情報」を選びます。</li><li><b>Mac：</b>QuickTime Playerで開き、「ウインドウ」から「ムービーインスペクタを表示」を選びます。</li></ul>
<h2>まとめ</h2>
<p>人に送るときは、H.264とAACが入ったMP4を選びましょう。元のファイルは撮影したまま保存し、変換はコピーで行うのが安全です。MKVが開けないときは<a href="{C}/mkv-to-mp4/">MKVからMP4</a>、iPhoneの動画なら<a href="{C}/mov-to-mp4/">MOVからMP4</a>が使えます。</p>
""")

tr("ja", "video-file-size-calculator", "動画のファイルサイズを計算する方法：1分で何MBになる？",
"簡単な計算式と、1分・1時間ごとの早見表。",
"動画のファイルサイズは「ビットレート×秒数÷8」で計算できます。1分・1時間あたりの早見表と、メール添付や長時間撮影の計算例を紹介します。",
"""
<p>10分の講義の動画が、20秒のスポーツ動画より小さいことがあります。不思議に見えますが、動画のサイズは簡単な計算で求められます。これを知っていれば、撮影や送信の前にサイズの見当がつきます。</p>
<h2>計算式</h2>
<p class="box">サイズ（MB）= ビットレート（Mbps）× 秒数 ÷ 8</p>
<p>ビットレートは、1秒あたりに使うデータの量です。単位が「ビット」で、ファイルサイズの単位は「バイト」なので、8で割ります。</p>
<p>式に解像度が入っていないことに注目してください。ビットレートと長さが同じなら、4Kでも480pでもサイズは同じです。ただし4Kは画素の数が多いので、同じデータ量では画質が悪くなります。</p>
<h2>1分・1時間あたりの早見表</h2>
<table><tr><th>ビットレート</th><th>1分</th><th>1時間</th><th>目安</th></tr>
<tr><td>1 Mbps</td><td>7.5 MB</td><td>450 MB</td><td>480p、人が話す動画</td></tr>
<tr><td>2.5 Mbps</td><td>19 MB</td><td>1.1 GB</td><td>720p、共有用</td></tr>
<tr><td>5 Mbps</td><td>38 MB</td><td>2.3 GB</td><td>1080p、共有用</td></tr>
<tr><td>16 Mbps</td><td>120 MB</td><td>7.2 GB</td><td>1080p、撮影したまま</td></tr>
<tr><td>45 Mbps</td><td>338 MB</td><td>20 GB</td><td>4K、撮影したまま</td></tr></table>
<p>機種や設定によって変わるので、目安として使ってください。</p>
<h2>例1:メールに添付する</h2>
<p>GmailやOutlook.comで添付できるのは25 MBまでです。ただし、送信するときにデータが約3分の1増えるため、18 MB以下を目標にします。</p>
<p>90秒の動画なら、18 × 8 ÷ 90 = 1.6 Mbps。480pなら十分ですが、720pでは少し足りません。<a href="{C}/compress-video-for-email/">メール用の動画圧縮ツール</a>を使うと、ブラウザーの中で小さくできます。</p>
<h2>例2:発表会を3時間撮影する</h2>
<p>1080p、16 Mbpsで3時間（10,800秒）撮ると、16 × 10,800 ÷ 8 = 21,600 MB、約22 GBになります。空き容量が15 GBのスマートフォンでは、途中で止まってしまいます。</p>
<h2>例3:アップロードにかかる時間</h2>
<p>同じ考え方で時間も計算できます。500 MBのファイルを10 Mbpsの回線で送ると、500 × 8 ÷ 10 = 400秒、約7分です。使うのは「下り」ではなく「上り」の速度です。</p>
<h2>動きの多い動画が大きくなる理由</h2>
<p>動画の圧縮は、前の画面から変わった部分を記録する仕組みです。講義ではほとんど何も変わりませんが、スポーツや風に揺れる木では画面全体が変わります。そのため、同じ画質でも何倍ものデータが必要になることがあります。</p>
<p>三脚などでスマートフォンを固定するだけでも、手ぶれによる変化が減り、小さくてきれいな動画になります。</p>
<h2>小さくするときの順番</h2>
<ol><li><b>長さ：</b>不要な部分を<a href="{C}/cut-video/">カット</a>します。画質は落ちません。</li><li><b>解像度：</b>4Kを1080pにしても、スマートフォンの画面ではほとんど気づきません。</li><li><b>フレームレート：</b>人が話す動画なら30fpsで十分です。</li><li><b>画質設定：</b>いちばん目立つので、最後に下げます。</li></ol>
""")

# ---------------------------------------------------------------- Indonesian
tr("id", "send-large-video-on-whatsapp", "Cara mengirim video besar di WhatsApp tanpa pecah",
"Batas ukuran, pilihan kualitas, dan tiga cara mengirimnya.",
"Video ditolak WhatsApp atau gambarnya jadi pecah? Pelajari batas ukurannya, cara memilih kualitas yang pas, dan kapan sebaiknya dikirim sebagai dokumen.",
"""
<p>Kamera HP merekam jauh lebih detail daripada yang dibutuhkan untuk chat. Satu menit video 4K bisa lebih dari 300 MB, sedangkan WhatsApp membatasi video biasa sampai 100 MB. Akibatnya video ditolak, atau dikompres sampai wajah orang terlihat kotak-kotak. Hasilnya lebih baik kalau Anda sendiri yang memilih cara mengecilkannya.</p>
<h2>Batas ukuran di WhatsApp</h2>
<p>Angka ini berasal dari halaman bantuan WhatsApp saat panduan ini ditulis. Batasnya pernah berubah, jadi cek <a href="https://faq.whatsapp.com/453914586839706/" rel="noopener">halaman resminya</a> kalau ukuran video Anda hampir sama dengan batas.</p>
<table><tr><th>Cara mengirim</th><th>Batas</th><th>Kualitas gambar</th></tr>
<tr><td>Video, internet cepat</td><td>100 MB</td><td>Biasanya sampai 720p</td></tr>
<tr><td>Video, internet lambat</td><td>64 MB</td><td>Biasanya sampai 480p</td></tr>
<tr><td>Dokumen</td><td>2 GB</td><td>Tidak diubah sama sekali</td></tr></table>
<h2>Cara 1: potong dulu</h2>
<p>Dari video yang panjang, biasanya hanya satu bagian yang penting. Memotong tidak menurunkan kualitas, jadi coba ini lebih dulu. Buka video di galeri, pilih Edit, lalu geser kedua ujungnya. Video dua menit yang dipotong jadi 30 detik ukurannya tinggal seperempat.</p>
<h2>Cara 2: kecilkan sendiri</h2>
<p>Kalau seluruh video dibutuhkan, turunkan resolusinya. Di layar HP, 720p masih tajam, dan 480p cukup untuk orang yang berbicara ke kamera.</p>
<p>Untuk tahu mana yang muat, kalikan batas ukuran (MB) dengan 8, lalu bagi dengan lama video dalam detik. Hasilnya adalah <b>bitrate</b>, yaitu jumlah data per detik.</p>
<table><tr><th>Lama video</th><th>Bitrate agar muat 100 MB</th><th>Resolusi yang cocok</th></tr>
<tr><td>2 menit</td><td>6,7 Mbps</td><td>1080p</td></tr>
<tr><td>5 menit</td><td>2,7 Mbps</td><td>720p</td></tr>
<tr><td>10 menit</td><td>1,3 Mbps</td><td>480p</td></tr>
<tr><td>20 menit</td><td>0,7 Mbps</td><td>360p, atau pakai cara lain</td></tr></table>
<p><a href="{C}/compress-video-for-whatsapp/">Kompresor video untuk WhatsApp</a> kami gratis dan langsung memilih 480p. Prosesnya berjalan di browser Anda, jadi video tidak diunggah ke mana pun dan tidak menghabiskan kuota untuk upload. Kalau hasilnya masih jauh di bawah batas, coba lagi dengan 720p.</p>
<h2>Cara 3: kirim sebagai dokumen</h2>
<p>Pakai cara ini kalau kualitas penting, misalnya untuk klien, percetakan atau editor. Di chat, ketuk tombol lampiran, pilih <b>Dokumen</b>, lalu cari videonya. WhatsApp mengirim file asli tanpa perubahan.</p>
<p>Ada dua kekurangannya. Penerima harus mengunduh seluruh file, dan ini boros kuota. Formatnya juga tetap sama, jadi video iPhone (HEVC) bisa saja tidak terbuka di HP Android lama atau laptop Windows.</p>
<h2>Pilih yang mana?</h2>
<ul><li><b>Video keluarga atau lucu-lucuan:</b> potong, lalu kirim sebagai video biasa.</li><li><b>Ceramah, pidato atau pelajaran:</b> 480p, karena suara lebih penting daripada gambar.</li><li><b>Pekerjaan untuk klien:</b> dokumen, atau bagikan tautan Google Drive.</li></ul>
<h2>Kalau video kecil tetap gagal</h2>
<p>Berarti masalahnya bukan ukuran, tetapi format. WhatsApp paling cocok dengan MP4 berisi video H.264 dan suara AAC. File MKV, AVI dan WMV perlu diubah dulu, misalnya dengan <a href="{C}/mkv-to-mp4/">MKV ke MP4</a> atau <a href="{C}/avi-to-mp4/">AVI ke MP4</a>.</p>
""")

tr("id", "usb-video-not-playing-on-tv", "Video dari flashdisk tidak bisa diputar di TV? Ini penyebab dan solusinya",
"Cari tahu apakah masalahnya di flashdisk, video atau suaranya.",
"TV menampilkan format tidak didukung, layar hitam atau tidak ada suara? Periksa flashdisk, codec, resolusi dan suara video dengan urutan yang benar.",
"""
<p>Videonya lancar di laptop. Setelah disalin ke flashdisk, TV malah menampilkan "format tidak didukung", atau gambarnya muncul tanpa suara. Pesan di TV jarang menjelaskan sebabnya, tetapi gejalanya bisa memberi petunjuk.</p>
<h2>Mulai dari gejalanya</h2>
<table><tr><th>Yang terjadi</th><th>Kemungkinan penyebab</th></tr>
<tr><td>Flashdisk tidak terbaca</td><td>Format flashdisk atau port USB</td></tr>
<tr><td>Flashdisk terbuka, tetapi video tidak ada di daftar</td><td>Jenis file, misalnya MKV atau MOV</td></tr>
<tr><td>"Tidak didukung", atau layar hitam tetapi ada suara</td><td>Codec video atau resolusi</td></tr>
<tr><td>Ada gambar, tidak ada suara</td><td>Codec suara, sering kali DTS</td></tr>
<tr><td>Video tersendat-sendat</td><td>Bitrate terlalu tinggi</td></tr></table>
<h2>1. Periksa flashdisk</h2>
<p>FAT32 dibaca oleh hampir semua TV, tetapi tidak bisa menyimpan satu file yang lebih besar dari 4 GB. Kalau penyalinan film berhenti padahal ruangnya masih ada, inilah sebabnya. exFAT tidak punya batas itu, tetapi sebagian TV lama tidak bisa membacanya.</p>
<p>Memformat flashdisk akan menghapus semua isinya, jadi salin dulu file Anda. Coba juga port USB yang lain, karena di beberapa TV ada port yang hanya untuk daya atau servis.</p>
<h2>2. Periksa videonya</h2>
<p>TV memutar video dengan chip yang dipasang saat TV dibuat. TV lama bisa lancar memutar H.264, tetapi tidak mengenal HEVC (H.265), format yang sekarang dipakai banyak HP untuk merekam.</p>
<p>Resolusi juga berpengaruh. TV Full HD sering tidak bisa membuka file 4K sama sekali. Video gerak lambat dengan 120 frame per detik juga bisa gagal.</p>
<h2>3. Periksa suaranya</h2>
<p>File film sering memakai suara DTS atau format bioskop lain yang tidak didukung semua TV. Gambarnya jalan, suaranya hilang. Solusinya adalah mengubah suara menjadi AAC. Gambarnya tidak perlu diubah.</p>
<h2>Pengaturan yang jalan di hampir semua TV</h2>
<ul><li>File: MP4</li><li>Video: H.264, paling besar 1920 × 1080, paling tinggi 30 frame per detik</li><li>Suara: AAC, stereo</li><li>Nama file: pendek, hanya huruf dan angka</li></ul>
<p>Untuk video dari HP, pakai <a href="{C}/hevc-to-mp4/">HEVC ke MP4</a>. Untuk film, pakai <a href="{C}/mkv-to-mp4/">MKV ke MP4</a>. Keduanya gratis dan bekerja di browser tanpa mengunggah video. Kalau videonya 4K, pilih resolusi 1080p.</p>
<p>Kalau film MKV yang sudah diubah masih menampilkan layar hitam, buka Opsi lainnya, matikan Mode cepat, lalu ubah sekali lagi.</p>
<p>Ubah satu video pendek dulu dan coba di TV. Kalau berhasil, baru lanjutkan yang lain. Dengan begitu Anda tidak perlu mengulang dua puluh file karena salah pengaturan.</p>
<h2>Subtitle tidak muncul?</h2>
<p>Beri nama yang sama persis pada file subtitle dan video, lalu simpan di folder yang sama: <code>film.mp4</code> dan <code>film.srt</code>. Kalau hurufnya berantakan, buka file .srt di Notepad, pilih Save as, lalu atur encoding ke UTF-8.</p>
<h2>Kalau sering menonton dari flashdisk</h2>
<p>Pertimbangkan TV box atau streaming stick kecil. Aplikasi pemutarnya mendukung jauh lebih banyak format daripada pemutar bawaan TV. Untuk satu dua video keluarga, mengubah format lebih cepat dan gratis.</p>
""")

tr("id", "video-formats-explained", "Perbedaan MP4, MKV, MOV dan AVI: mana yang sebaiknya dipakai?",
"Kenapa dua file MP4 bisa berbeda, dan format mana yang dipilih.",
"Penjelasan mudah tentang perbedaan MP4, MKV, MOV dan AVI, apa itu codec, dan kenapa satu MP4 bisa diputar sedangkan yang lain tidak.",
"""
<p>Banyak orang bilang "TV saya tidak bisa MKV" atau "pakai MP4 saja, pasti aman". Itu baru setengah benar. Huruf di akhir nama file hanya menunjukkan kotaknya. Bisa atau tidaknya video diputar biasanya ditentukan oleh isi kotak itu.</p>
<h2>Kotak dan isinya</h2>
<p>File video berisi gambar dan suara. Keduanya dikompres, karena video mentah ukurannya sangat besar. Cara mengompresnya disebut <b>codec</b>. File yang menyatukan gambar, suara dan kadang subtitle disebut <b>container</b>.</p>
<ul><li><b>Container:</b> MP4, MKV, MOV, AVI, WebM</li><li><b>Codec video:</b> H.264, HEVC (H.265), VP9, AV1</li><li><b>Codec suara:</b> AAC, MP3, AC-3, Opus</li></ul>
<p>Jadi dua file .mp4 bisa berbeda. Yang satu berisi H.264 dan bisa diputar hampir di mana saja. Yang lain berisi HEVC dan gagal di perangkat lama. Dari namanya saja tidak kelihatan.</p>
<h2>Perbandingan format</h2>
<table><tr><th>Format</th><th>Sering ditemukan di</th><th>Cocok untuk</th><th>Sering bermasalah di</th></tr>
<tr><td>MP4</td><td>HP, kamera, situs web</td><td>Dibagikan ke siapa saja</td><td>Jarang, tergantung codec</td></tr>
<tr><td>MOV</td><td>iPhone dan Mac</td><td>Mengedit di perangkat Apple</td><td>Sebagian aplikasi Windows dan Android</td></tr>
<tr><td>MKV</td><td>Film, rekaman layar</td><td>Beberapa bahasa dan subtitle dalam satu file</td><td>iPhone, sebagian TV, aplikasi edit</td></tr>
<tr><td>AVI</td><td>Kamera lama, pemutar DVD</td><td>Perangkat lama</td><td>HP, dan ukurannya besar</td></tr>
<tr><td>WebM</td><td>Situs web</td><td>Diputar di halaman web</td><td>Aplikasi edit</td></tr></table>
<h2>H.264 atau HEVC?</h2>
<p><b>H.264</b> adalah pilihan aman. Hampir semua HP, TV dan komputer dalam 15 tahun terakhir bisa memutarnya.</p>
<p><b>HEVC</b> memberi gambar yang kurang lebih sama dengan ukuran jauh lebih kecil. iPhone baru merekam dengan format ini. Bagus untuk disimpan sendiri, tetapi di komputer atau TV lama bisa muncul layar hitam atau hanya suara.</p>
<h2>Mengganti format tanpa menurunkan kualitas</h2>
<p>Kalau MKV Anda sudah berisi H.264 dan AAC, isinya bisa dipindahkan ke MP4 tanpa dikompres lagi. Prosesnya cepat dan kualitasnya sama persis.</p>
<p>Kalau codec-nya yang bermasalah, video harus dikompres ulang. Ini lebih lama dan sedikit detail akan hilang. Lakukan sekali saja dari file asli, jangan mengubah file yang sama berkali-kali.</p>
<p>Di <a href="{C}/">konverter gratis</a> kami, inilah fungsi Mode cepat. Bagian yang sudah cocok disalin apa adanya, sisanya saja yang diubah. Kalau hasilnya masih tidak bisa diputar, matikan Mode cepat dan coba lagi.</p>
<h2>Cara melihat isi file</h2>
<ul><li><b>Windows:</b> buka video di VLC (gratis), lalu pilih Tools, Codec Information.</li><li><b>Mac:</b> buka di QuickTime Player, lalu pilih Window, Show Movie Inspector.</li></ul>
<h2>Kesimpulan</h2>
<p>Untuk dibagikan, pakai MP4 dengan H.264 dan AAC. Simpan file asli apa adanya, dan ubah salinannya saja. Mulai dari <a href="{C}/mkv-to-mp4/">MKV ke MP4</a> atau <a href="{C}/mov-to-mp4/">MOV ke MP4</a>.</p>
""")

# ---------------------------------------------------------------- French
tr("fr", "send-large-video-on-whatsapp", "Comment envoyer une vidéo trop lourde sur WhatsApp",
"Les limites de taille, la qualité et trois façons de l'envoyer.",
"WhatsApp refuse votre vidéo ou abîme l'image ? Voici les limites de taille, comment choisir la bonne qualité et quand l'envoyer comme document.",
"""
<p>Un téléphone filme avec bien plus de détails qu'une discussion n'en demande. Une minute de vidéo 4K peut dépasser 300 Mo, alors que WhatsApp limite une vidéo normale à 100 Mo. Résultat : l'application refuse la vidéo, ou la compresse jusqu'à rendre les visages flous. Mieux vaut choisir vous-même comment la réduire.</p>
<h2>Les limites de WhatsApp</h2>
<p>Ces chiffres viennent de l'aide de WhatsApp au moment où nous écrivons. Ils ont déjà changé : vérifiez <a href="https://faq.whatsapp.com/453914586839706/" rel="noopener">la page officielle</a> si votre vidéo est proche de la limite.</p>
<table><tr><th>Mode d'envoi</th><th>Limite</th><th>Effet sur l'image</th></tr>
<tr><td>Vidéo, connexion rapide</td><td>100 Mo</td><td>720p au maximum par défaut</td></tr>
<tr><td>Vidéo, connexion lente</td><td>64 Mo</td><td>480p au maximum par défaut</td></tr>
<tr><td>Document</td><td>2 Go</td><td>Aucun changement</td></tr></table>
<h2>Solution 1 : couper la vidéo</h2>
<p>Dans une longue vidéo, un seul passage compte vraiment. Couper le reste ne fait rien perdre en qualité, alors commencez par là. Dans la galerie du téléphone, ouvrez la vidéo, choisissez Modifier et déplacez les deux extrémités. Une vidéo de deux minutes réduite à trente secondes pèse quatre fois moins.</p>
<h2>Solution 2 : la réduire vous-même</h2>
<p>Si vous avez besoin de toute la vidéo, baissez la résolution. Sur un écran de téléphone, le 720p reste net, et le 480p suffit pour une personne qui parle face à la caméra.</p>
<p>Pour savoir ce qui passe, multipliez la limite en Mo par 8, puis divisez par la durée en secondes. Vous obtenez le <b>débit</b> en Mbit/s, c'est-à-dire la quantité de données par seconde.</p>
<table><tr><th>Durée</th><th>Débit pour tenir dans 100 Mo</th><th>Résolution conseillée</th></tr>
<tr><td>2 minutes</td><td>6,7 Mbit/s</td><td>1080p</td></tr>
<tr><td>5 minutes</td><td>2,7 Mbit/s</td><td>720p</td></tr>
<tr><td>10 minutes</td><td>1,3 Mbit/s</td><td>480p</td></tr>
<tr><td>20 minutes</td><td>0,7 Mbit/s</td><td>360p, ou une autre solution</td></tr></table>
<p>Notre <a href="{C}/compress-video-for-whatsapp/">compresseur vidéo pour WhatsApp</a> est gratuit et s'ouvre avec le 480p déjà choisi. Il fonctionne dans votre navigateur : la vidéo n'est envoyée sur aucun serveur. Si le résultat est bien en dessous de la limite, recommencez en 720p.</p>
<h2>Solution 3 : l'envoyer comme document</h2>
<p>C'est le bon choix quand la qualité compte, pour un client ou un monteur par exemple. Dans la discussion, touchez le bouton de pièce jointe, choisissez <b>Document</b>, puis la vidéo. WhatsApp transmet le fichier d'origine sans le modifier.</p>
<p>Il y a deux inconvénients. Le destinataire doit télécharger tout le fichier avant de le regarder. Et le format reste le même : une vidéo d'iPhone en HEVC peut ne pas s'ouvrir sur un ancien téléphone Android ou un PC Windows.</p>
<h2>Que choisir ?</h2>
<ul><li><b>Un souvenir de famille :</b> coupez la vidéo et envoyez-la normalement.</li><li><b>Un discours ou un cours :</b> 480p, car la voix compte plus que l'image.</li><li><b>Un travail professionnel :</b> un document, ou un lien Google Drive ou OneDrive.</li></ul>
<h2>Une petite vidéo est quand même refusée ?</h2>
<p>Alors le problème vient du format, pas de la taille. WhatsApp préfère le MP4 avec une image H.264 et un son AAC. Les fichiers MKV, AVI et WMV doivent d'abord être convertis, par exemple avec <a href="{C}/mkv-to-mp4/">MKV en MP4</a> ou <a href="{C}/avi-to-mp4/">AVI en MP4</a>.</p>
""")

tr("fr", "usb-video-not-playing-on-tv", "Votre télé ne lit pas la vidéo d'une clé USB ? Causes et solutions",
"Trouvez si le problème vient de la clé, de l'image ou du son.",
"Format non pris en charge, écran noir ou pas de son sur la télé ? Vérifiez la clé USB, le codec, la résolution et le son dans le bon ordre.",
"""
<p>La vidéo marche sur l'ordinateur. Vous la copiez sur une clé USB, et la télé affiche « format non pris en charge », ou l'image sans le son. Le message explique rarement la cause, mais ce que vous voyez à l'écran donne de bons indices.</p>
<h2>Partez de ce que vous voyez</h2>
<table><tr><th>Ce qui se passe</th><th>Cause probable</th></tr>
<tr><td>La télé ne voit pas la clé</td><td>Le format de la clé ou le port USB</td></tr>
<tr><td>La clé s'ouvre, mais la vidéo n'est pas dans la liste</td><td>Le type de fichier, comme MKV ou MOV</td></tr>
<tr><td>« Non pris en charge », ou écran noir avec du son</td><td>Le codec vidéo ou la résolution</td></tr>
<tr><td>L'image sans le son</td><td>Le codec audio, souvent du DTS</td></tr>
<tr><td>La vidéo saccade</td><td>Un débit trop élevé</td></tr></table>
<h2>1. La clé USB</h2>
<p>Presque toutes les télés lisent le FAT32, mais ce format refuse les fichiers de plus de 4 Go. Si la copie d'un film s'arrête alors qu'il reste de la place, c'est la raison. L'exFAT n'a pas cette limite, mais certaines télés anciennes ne le lisent pas.</p>
<p>Formater une clé efface tout son contenu : copiez d'abord vos fichiers ailleurs. Essayez aussi l'autre port USB. Sur certains modèles, un des ports sert uniquement à l'alimentation ou à la maintenance.</p>
<h2>2. L'image</h2>
<p>Une télé décode la vidéo avec une puce choisie à sa fabrication. Un ancien modèle peut très bien lire le H.264 et ne pas connaître le HEVC (H.265), que beaucoup de téléphones utilisent aujourd'hui pour filmer.</p>
<p>La résolution compte aussi. Une télé Full HD ne sait souvent pas ouvrir un fichier 4K, même pour l'afficher en plus petit. Les ralentis filmés à 120 images par seconde peuvent échouer de la même façon.</p>
<h2>3. Le son</h2>
<p>Les films contiennent souvent du son DTS ou un autre format de cinéma que toutes les télés ne lisent pas. L'image défile alors en silence. Il suffit de convertir le son en AAC, sans toucher à l'image.</p>
<h2>Les réglages qui marchent presque partout</h2>
<ul><li>Fichier : MP4</li><li>Image : H.264, 1920 × 1080 au maximum, 30 images par seconde au maximum</li><li>Son : AAC, stéréo</li><li>Nom du fichier : court, sans accents ni symboles</li></ul>
<p>Pour une vidéo de téléphone, utilisez <a href="{C}/hevc-to-mp4/">HEVC en MP4</a>. Pour un film, <a href="{C}/mkv-to-mp4/">MKV en MP4</a>. Les deux sont gratuits et travaillent dans votre navigateur, sans envoyer la vidéo. Si elle est en 4K, choisissez 1080p comme résolution.</p>
<p>Si un film MKV converti donne toujours un écran noir, ouvrez « Plus d'options », désactivez le Mode rapide et recommencez.</p>
<p>Convertissez d'abord une seule vidéo courte et testez-la sur la télé. Si elle passe, faites les autres. Vous éviterez de refaire vingt fichiers à cause d'un mauvais réglage.</p>
<h2>Les sous-titres</h2>
<p>Donnez exactement le même nom à la vidéo et au fichier de sous-titres, dans le même dossier : <code>vacances.mp4</code> et <code>vacances.srt</code>. Si les lettres accentuées s'affichent mal, ouvrez le fichier .srt dans le Bloc-notes, choisissez Enregistrer sous, puis l'encodage UTF-8.</p>
<h2>Si vous utilisez souvent une clé USB</h2>
<p>Un petit boîtier ou une clé de streaming peut être plus pratique. Leurs applications lisent beaucoup plus de formats que le lecteur intégré de la télé. Pour une ou deux vidéos de famille, la conversion est plus rapide et gratuite.</p>
""")

tr("fr", "video-formats-explained", "MP4, MKV, MOV ou AVI : quelle différence et lequel choisir ?",
"Pourquoi deux MP4 ne se lisent pas pareil, et quel format choisir.",
"Les formats vidéo expliqués simplement : différence entre MP4, MKV, MOV et AVI, rôle du codec, et pourquoi un MP4 passe et l'autre non.",
"""
<p>« Ma télé ne lit pas le MKV », « avec le MP4, pas de souci » : c'est à moitié vrai. Les lettres à la fin du nom ne décrivent que la boîte. C'est le plus souvent son contenu qui décide si la vidéo se lit ou non.</p>
<h2>La boîte et son contenu</h2>
<p>Un fichier vidéo contient des images et du son. Les deux sont compressés, car une vidéo brute est énorme. La méthode de compression s'appelle le <b>codec</b>. Le fichier qui réunit images, son et parfois sous-titres s'appelle le <b>conteneur</b>.</p>
<ul><li><b>Conteneurs :</b> MP4, MKV, MOV, AVI, WebM</li><li><b>Codecs vidéo :</b> H.264, HEVC (H.265), VP9, AV1</li><li><b>Codecs audio :</b> AAC, MP3, AC-3, Opus</li></ul>
<p>Deux fichiers .mp4 peuvent donc être très différents. L'un contient du H.264 et se lit presque partout. L'autre contient du HEVC et bloque sur un appareil ancien. Le nom ne le dit pas.</p>
<h2>Les formats courants</h2>
<table><tr><th>Format</th><th>Où on le trouve</th><th>Pratique pour</th><th>Difficultés</th></tr>
<tr><td>MP4</td><td>Téléphones, caméras, sites web</td><td>Partager avec tout le monde</td><td>Rares, selon le codec</td></tr>
<tr><td>MOV</td><td>iPhone et Mac</td><td>Monter sur un appareil Apple</td><td>Certaines applications Windows et Android</td></tr>
<tr><td>MKV</td><td>Films, captures d'écran</td><td>Réunir plusieurs langues et sous-titres</td><td>iPhone, certaines télés, logiciels de montage</td></tr>
<tr><td>AVI</td><td>Anciennes caméras, lecteurs DVD</td><td>Le matériel ancien</td><td>Fichiers lourds, téléphones</td></tr>
<tr><td>WebM</td><td>Sites web</td><td>La lecture dans une page web</td><td>Logiciels de montage</td></tr></table>
<h2>H.264 ou HEVC ?</h2>
<p>Le <b>H.264</b> est le choix sûr. Presque tous les téléphones, télés et ordinateurs des quinze dernières années le lisent.</p>
<p>Le <b>HEVC</b> donne à peu près la même image dans un fichier nettement plus petit. Les iPhone récents l'utilisent par défaut. Il est très bien pour conserver vos vidéos, mais un ancien appareil peut afficher un écran noir ou ne lire que le son.</p>
<h2>Changer de format sans perdre en qualité</h2>
<p>Si un MKV contient déjà du H.264 et de l'AAC, on peut le mettre dans un MP4 sans rien recompresser. C'est rapide, et l'image reste exactement la même.</p>
<p>Si c'est le codec qui pose problème, il faut réencoder la vidéo. C'est plus long et un peu de détail se perd. Faites-le une seule fois, à partir de l'original, plutôt que de convertir plusieurs fois le même fichier.</p>
<p>Dans notre <a href="{C}/">convertisseur gratuit</a>, c'est le rôle du Mode rapide : il copie ce qui convient déjà et ne convertit que le reste. Si le fichier obtenu ne se lit toujours pas, désactivez-le et recommencez.</p>
<h2>Voir ce que contient un fichier</h2>
<ul><li><b>Windows :</b> ouvrez la vidéo dans VLC (gratuit), puis Outils et Informations sur le codec.</li><li><b>Mac :</b> ouvrez-la dans QuickTime Player, puis Fenêtre et Afficher l'inspecteur de séquence.</li></ul>
<h2>En bref</h2>
<p>Pour partager, choisissez le MP4 avec H.264 et AAC. Gardez l'original tel quel et convertissez une copie. Vous pouvez commencer par <a href="{C}/mkv-to-mp4/">MKV en MP4</a> ou <a href="{C}/mov-to-mp4/">MOV en MP4</a>.</p>
""")

# ---------------------------------------------------------------- Hindi
tr("hi", "send-large-video-on-whatsapp", "व्हाट्सऐप पर बड़ा वीडियो कैसे भेजें",
"साइज़ की सीमा, सही क्वालिटी और भेजने के तीन तरीके।",
"व्हाट्सऐप बड़ा वीडियो नहीं भेज रहा या क्वालिटी ख़राब कर देता है? साइज़ की सीमा, सही क्वालिटी चुनना और डॉक्यूमेंट के रूप में भेजना सीखें।",
"""
<p>फ़ोन का कैमरा चैट की ज़रूरत से कहीं ज़्यादा बारीकी से रिकॉर्ड करता है। 4K का एक मिनट का वीडियो 300 MB से भी बड़ा हो सकता है, जबकि व्हाट्सऐप पर सामान्य वीडियो की सीमा 100 MB है। इसलिए ऐप या तो वीडियो लेने से मना कर देता है, या उसे इतना दबा देता है कि चेहरे धुंधले हो जाते हैं। बेहतर है कि वीडियो आप ख़ुद छोटा करें।</p>
<h2>व्हाट्सऐप की सीमा कितनी है</h2>
<p>ये आँकड़े इस गाइड के लिखे जाने के समय व्हाट्सऐप के हेल्प पेज से लिए गए हैं। ये पहले भी बदल चुके हैं, इसलिए वीडियो सीमा के क़रीब हो तो <a href="https://faq.whatsapp.com/453914586839706/" rel="noopener">आधिकारिक पेज</a> देख लें।</p>
<table><tr><th>भेजने का तरीका</th><th>सीमा</th><th>तस्वीर पर असर</th></tr>
<tr><td>वीडियो, तेज़ इंटरनेट</td><td>100 MB</td><td>आम तौर पर 720p तक</td></tr>
<tr><td>वीडियो, धीमा इंटरनेट</td><td>64 MB</td><td>आम तौर पर 480p तक</td></tr>
<tr><td>डॉक्यूमेंट</td><td>2 GB</td><td>कोई बदलाव नहीं</td></tr></table>
<h2>तरीका 1: पहले वीडियो काटें</h2>
<p>लंबे वीडियो में काम का हिस्सा अक्सर छोटा ही होता है। बाकी हिस्सा काटने से क्वालिटी बिल्कुल नहीं घटती, इसलिए सबसे पहले यही करें। गैलरी में वीडियो खोलें, Edit चुनें और दोनों सिरे खिसकाएँ। दो मिनट का वीडियो 30 सेकंड का कर दें, तो साइज़ एक चौथाई रह जाता है।</p>
<h2>तरीका 2: ख़ुद छोटा करें</h2>
<p>पूरा वीडियो चाहिए तो रिज़ॉल्यूशन कम करें। फ़ोन की स्क्रीन पर 720p साफ़ दिखता है, और कैमरे के सामने बोल रहे व्यक्ति के लिए 480p काफ़ी है।</p>
<p>कितना चलेगा, यह ऐसे निकालें: सीमा (MB) को 8 से गुणा करें, फिर वीडियो के सेकंड से भाग दें। जो आए वह <b>बिटरेट</b> है, यानी हर सेकंड में कितना डेटा लगेगा।</p>
<table><tr><th>लंबाई</th><th>100 MB में आने वाला बिटरेट</th><th>सही रिज़ॉल्यूशन</th></tr>
<tr><td>2 मिनट</td><td>6.7 Mbps</td><td>1080p</td></tr>
<tr><td>5 मिनट</td><td>2.7 Mbps</td><td>720p</td></tr>
<tr><td>10 मिनट</td><td>1.3 Mbps</td><td>480p</td></tr>
<tr><td>20 मिनट</td><td>0.7 Mbps</td><td>360p, या कोई और तरीका</td></tr></table>
<p>हमारा <a href="{C}/compress-video-for-whatsapp/">व्हाट्सऐप वीडियो कंप्रेसर</a> मुफ़्त है और उसमें 480p पहले से चुना होता है। सारा काम आपके ब्राउज़र में होता है, वीडियो कहीं अपलोड नहीं होता। अगर नतीजा सीमा से बहुत छोटा निकले, तो 720p पर दोबारा करें।</p>
<h2>तरीका 3: डॉक्यूमेंट बनाकर भेजें</h2>
<p>जब क्वालिटी ज़रूरी हो, जैसे शादी का वीडियो एडिटर को भेजना हो, तब यह तरीका अपनाएँ। चैट में अटैच बटन दबाएँ, <b>डॉक्यूमेंट</b> चुनें और फ़ाइलों में से वीडियो चुनें। व्हाट्सऐप असली फ़ाइल वैसी की वैसी भेजता है।</p>
<p>इसमें दो कमियाँ हैं। सामने वाले को देखने से पहले पूरी फ़ाइल डाउनलोड करनी पड़ती है, जिसमें डेटा लगता है। और फ़ॉर्मेट वही रहता है, इसलिए iPhone का HEVC वीडियो पुराने Android फ़ोन या Windows कंप्यूटर पर शायद न खुले।</p>
<h2>कौन सा तरीका चुनें</h2>
<ul><li><b>घर का या मज़ेदार वीडियो:</b> काटें और सामान्य वीडियो की तरह भेजें।</li><li><b>भाषण, प्रवचन या क्लास:</b> 480p, क्योंकि यहाँ आवाज़ ज़्यादा ज़रूरी है।</li><li><b>काम या ग्राहक के लिए:</b> डॉक्यूमेंट, या Google Drive का लिंक।</li></ul>
<h2>छोटा वीडियो भी न जाए तो</h2>
<p>तब दिक्कत साइज़ की नहीं, फ़ॉर्मेट की है। व्हाट्सऐप को MP4 पसंद है, जिसमें H.264 वीडियो और AAC आवाज़ हो। MKV, AVI और WMV को पहले बदलना पड़ता है। देखें: <a href="{C}/whatsapp-video-not-supported/">व्हाट्सऐप पर वीडियो सपोर्ट नहीं हो रहा</a>।</p>
""")

tr("hi", "usb-video-not-playing-on-tv", "पेन ड्राइव का वीडियो टीवी पर क्यों नहीं चलता? कारण और हल",
"पता करें कि दिक्कत पेन ड्राइव में है, वीडियो में या आवाज़ में।",
"टीवी पर फ़ॉर्मेट सपोर्ट नहीं, काली स्क्रीन या आवाज़ नहीं आ रही? पेन ड्राइव, कोडेक, रिज़ॉल्यूशन और आवाज़ को सही क्रम में जाँचें।",
"""
<p>वीडियो लैपटॉप पर ठीक चलता है। पेन ड्राइव में डालकर टीवी में लगाते हैं तो "फ़ॉर्मेट सपोर्ट नहीं करता" लिखा आता है, या तस्वीर आती है पर आवाज़ नहीं। टीवी कारण नहीं बताता, लेकिन स्क्रीन पर जो दिखता है उससे काफ़ी कुछ पता चल जाता है।</p>
<h2>पहले देखें कि हो क्या रहा है</h2>
<table><tr><th>क्या होता है</th><th>संभावित कारण</th></tr>
<tr><td>टीवी पेन ड्राइव को पहचानता ही नहीं</td><td>पेन ड्राइव का फ़ॉर्मेट या USB पोर्ट</td></tr>
<tr><td>पेन ड्राइव खुलती है पर वीडियो सूची में नहीं</td><td>फ़ाइल का प्रकार, जैसे MKV या MOV</td></tr>
<tr><td>"सपोर्ट नहीं", या काली स्क्रीन पर आवाज़</td><td>वीडियो कोडेक या रिज़ॉल्यूशन</td></tr>
<tr><td>तस्वीर है, आवाज़ नहीं</td><td>आवाज़ का कोडेक, अक्सर DTS</td></tr>
<tr><td>वीडियो अटक-अटक कर चलता है</td><td>बिटरेट बहुत ज़्यादा</td></tr></table>
<h2>1. पेन ड्राइव जाँचें</h2>
<p>FAT32 लगभग हर टीवी पढ़ लेता है, लेकिन इसमें 4 GB से बड़ी एक फ़ाइल नहीं आती। जगह ख़ाली होने पर भी फ़िल्म कॉपी न हो रही हो, तो कारण यही है। exFAT में यह सीमा नहीं है, पर कुछ पुराने टीवी उसे नहीं पढ़ते।</p>
<p>पेन ड्राइव फ़ॉर्मेट करने से उसका सब कुछ मिट जाता है, इसलिए पहले फ़ाइलें कहीं और कॉपी कर लें। दूसरा USB पोर्ट भी आज़माएँ, क्योंकि कुछ टीवी में एक पोर्ट सिर्फ़ पावर या सर्विस के लिए होता है।</p>
<h2>2. वीडियो जाँचें</h2>
<p>टीवी में वीडियो चलाने वाली चिप उसके बनते समय ही लग जाती है। पुराना टीवी H.264 आराम से चला लेता है, पर HEVC (H.265) को नहीं पहचानता। आजकल कई फ़ोन इसी में रिकॉर्ड करते हैं।</p>
<p>रिज़ॉल्यूशन भी मायने रखता है। Full HD टीवी अक्सर 4K फ़ाइल को छोटा करके दिखाने के बजाय खोलता ही नहीं। स्लो मोशन वाले 120 फ़्रेम प्रति सेकंड के वीडियो भी इसी तरह रुक सकते हैं।</p>
<h2>3. आवाज़ जाँचें</h2>
<p>फ़िल्मों में अक्सर DTS जैसी सिनेमा वाली आवाज़ होती है, जो हर टीवी नहीं चलाता। तस्वीर चलती रहती है, आवाज़ नहीं आती। हल यह है कि आवाज़ को AAC में बदल दें। तस्वीर बदलने की ज़रूरत नहीं।</p>
<h2>लगभग हर टीवी पर चलने वाली सेटिंग</h2>
<ul><li>फ़ाइल: MP4</li><li>वीडियो: H.264, 1920 × 1080 या उससे छोटा, 30 फ़्रेम प्रति सेकंड तक</li><li>आवाज़: AAC, स्टीरियो</li><li>फ़ाइल का नाम: छोटा, अंग्रेज़ी अक्षरों और अंकों में</li></ul>
<p>हमारा <a href="{C}/video-not-playing-on-tv/">टीवी के लिए वीडियो कन्वर्टर</a> आपके ब्राउज़र में ऐसी ही फ़ाइल बनाता है। यह मुफ़्त है और वीडियो कहीं अपलोड नहीं होता।</p>
<p>पहले एक छोटा वीडियो बदलकर टीवी पर चलाएँ। चल जाए तो बाकी भी बदल लें। इससे ग़लत सेटिंग के कारण बीस फ़ाइलें दोबारा नहीं करनी पड़ेंगी।</p>
<h2>सबटाइटल न दिखें तो</h2>
<p>वीडियो और सबटाइटल फ़ाइल का नाम बिल्कुल एक जैसा रखें और दोनों को एक ही फ़ोल्डर में डालें: <code>film.mp4</code> और <code>film.srt</code>। हिन्दी अक्षरों की जगह सवाल के निशान दिखें, तो .srt फ़ाइल को Notepad में खोलें, Save as चुनें और Encoding में UTF-8 चुनकर सेव करें।</p>
<h2>रोज़ पेन ड्राइव से देखते हैं?</h2>
<p>तब छोटी स्ट्रीमिंग स्टिक या टीवी बॉक्स बेहतर रह सकता है। उसके प्लेयर ऐप टीवी के अपने प्लेयर से कहीं ज़्यादा फ़ॉर्मेट चलाते हैं। एक-दो घरेलू वीडियो के लिए कन्वर्ट करना ही जल्दी और मुफ़्त है।</p>
""")

tr("hi", "video-formats-explained", "MP4, MKV, MOV और AVI में क्या फ़र्क है? कौन सा चुनें",
"दो MP4 फ़ाइलें अलग क्यों चलती हैं, और सही फ़ॉर्मेट कौन सा है।",
"MP4, MKV, MOV और AVI का फ़र्क आसान हिन्दी में। जानें कोडेक क्या है, एक MP4 चलता है और दूसरा क्यों नहीं, और कौन सा फ़ॉर्मेट चुनें।",
"""
<p>लोग कहते हैं "मेरा टीवी MKV नहीं चलाता" या "MP4 सब जगह चलता है"। यह आधा सच है। फ़ाइल के नाम के आख़िरी अक्षर सिर्फ़ डिब्बे का नाम बताते हैं। वीडियो चलेगा या नहीं, यह ज़्यादातर डिब्बे के अंदर की चीज़ तय करती है।</p>
<h2>डिब्बा और उसके अंदर की चीज़</h2>
<p>वीडियो फ़ाइल में तस्वीर और आवाज़ होती है। दोनों को दबाकर रखा जाता है, क्योंकि कच्चा वीडियो बहुत बड़ा होता है। दबाने के तरीके को <b>कोडेक</b> कहते हैं। तस्वीर, आवाज़ और कभी-कभी सबटाइटल को साथ रखने वाली फ़ाइल को <b>कंटेनर</b> कहते हैं।</p>
<ul><li><b>कंटेनर:</b> MP4, MKV, MOV, AVI, WebM</li><li><b>वीडियो कोडेक:</b> H.264, HEVC (H.265), VP9, AV1</li><li><b>आवाज़ के कोडेक:</b> AAC, MP3, AC-3, Opus</li></ul>
<p>इसीलिए दो .mp4 फ़ाइलें अलग हो सकती हैं। एक में H.264 है, जो लगभग हर जगह चलती है। दूसरी में HEVC है, जो पुराने फ़ोन या टीवी पर रुक जाती है। नाम से यह पता नहीं चलता।</p>
<h2>आम फ़ॉर्मेट की तुलना</h2>
<table><tr><th>फ़ॉर्मेट</th><th>कहाँ मिलता है</th><th>किसके लिए अच्छा</th><th>दिक्कत कहाँ</th></tr>
<tr><td>MP4</td><td>फ़ोन, कैमरा, वेबसाइट</td><td>किसी को भी भेजने के लिए</td><td>बहुत कम, कोडेक पर निर्भर</td></tr>
<tr><td>MOV</td><td>iPhone और Mac</td><td>Apple पर एडिटिंग</td><td>कुछ Windows और Android ऐप</td></tr>
<tr><td>MKV</td><td>फ़िल्में, स्क्रीन रिकॉर्डिंग</td><td>एक फ़ाइल में कई भाषाएँ और सबटाइटल</td><td>iPhone, कुछ टीवी, एडिटिंग ऐप</td></tr>
<tr><td>AVI</td><td>पुराने कैमरे, DVD प्लेयर</td><td>पुराने उपकरण</td><td>बड़ी फ़ाइल, फ़ोन पर कम चलता है</td></tr>
<tr><td>WebM</td><td>वेबसाइट</td><td>वेब पेज पर चलाना</td><td>एडिटिंग ऐप</td></tr></table>
<h2>H.264 या HEVC?</h2>
<p><b>H.264</b> सबसे सुरक्षित है। पिछले पंद्रह साल के लगभग सभी फ़ोन, टीवी और कंप्यूटर इसे चलाते हैं।</p>
<p><b>HEVC</b> में लगभग वैसी ही तस्वीर काफ़ी छोटी फ़ाइल में आ जाती है। नए iPhone इसी में रिकॉर्ड करते हैं। अपने पास रखने के लिए यह अच्छा है, पर पुराने कंप्यूटर या टीवी पर काली स्क्रीन या सिर्फ़ आवाज़ आ सकती है।</p>
<h2>क्वालिटी घटाए बिना फ़ॉर्मेट बदलना</h2>
<p>अगर MKV में पहले से H.264 और AAC है, तो उसे दोबारा दबाए बिना MP4 में रखा जा सकता है। यह जल्दी होता है और तस्वीर वैसी की वैसी रहती है।</p>
<p>अगर दिक्कत कोडेक की है, तो वीडियो को दोबारा एनकोड करना पड़ता है। इसमें समय लगता है और थोड़ी बारीकी कम होती है। इसलिए यह काम असली फ़ाइल से एक ही बार करें, एक ही वीडियो को बार-बार न बदलें।</p>
<p>हमारे <a href="{C}/">मुफ़्त कन्वर्टर</a> में फ़ास्ट मोड यही करता है। जो हिस्सा ठीक है उसे सीधे कॉपी करता है, और सिर्फ़ बाकी को बदलता है। बनी हुई फ़ाइल फिर भी न चले, तो फ़ास्ट मोड बंद करके दोबारा करें।</p>
<h2>फ़ाइल के अंदर क्या है, कैसे देखें</h2>
<ul><li><b>Windows:</b> मुफ़्त VLC प्लेयर में वीडियो खोलें, फिर Tools में Codec Information चुनें।</li><li><b>Mac:</b> QuickTime Player में खोलें, फिर Window में Show Movie Inspector चुनें।</li></ul>
<h2>सीधी बात</h2>
<p>किसी को भेजना हो तो MP4 चुनें, जिसमें H.264 और AAC हो। असली फ़ाइल वैसी ही संभाल कर रखें और उसकी कॉपी को बदलें। शुरुआत के लिए <a href="{C}/mkv-to-mp4/">MKV से MP4</a> या <a href="{C}/mov-to-mp4/">MOV से MP4</a> देखें।</p>
""")
