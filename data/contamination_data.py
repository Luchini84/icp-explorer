"""
Contamination Datasets for ICP Explorer CLI
============================================

Contains HTML datasets for contamination testing:
- CORRUPTED_HTML_DATASET: Structurally corrupted HTML samples (Dataset A)
- SANITIZED_HTML_DATASET: Clean, well-formed HTML samples (Dataset B)

Ported from the TypeScript version's corruptedData.ts and sanitizedData.ts
"""

# Subset of corrupted HTML samples (representative subset for CLI use)
CORRUPTED_HTML_DATASET = [
    """<?xml version="1.0"?>
<!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.1//EN" "http://www.wapforum.org/DTD/wml_1.1.xml">
<wml>
<card id="main" title="AstroZone WAP">
<p align="center">-- AstroZone --<br/>Your Daily Horoscope!</p>
<p>Select your sign:<br/>
<a href="#aries">Aries</a><br/>
<a href="#taurus">Taurus</a><br/>
</p>
</card>
</wml>
<!-- HTML FALLBACK -->
<html><body>This page is for WAP-enabled devices. 192.0.2.47 'GET /wap/horoscope'</body></html>""",

    """<html><head><title>WELCOME TO THE SPACE JAM</title></head>
<body background="stars_background.gif">
<embed src="http://www.geocities.com/midi/space_jam_theme.mid" autostart="true" hidden="true" loop="true">
<center>
<marquee behavior="scroll" direction="up" height="100" style="font-size:20px; color:cyan;">COME ON AND SLAM, AND WELCOME TO THE JAM!</marquee>
<img src="http://images.geocities.com/spacejam_logo.gif" alt="spacejam_logo.gif">
<br><br><br>
<img src="" alt=""><script type="application/ld+json">{}</script>
<img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" width="1" height="1" alt="">
</center>
</body></html>""",

    """<html><head><title>Edit Page: Main_Page</title></head><body>
<h1>Editing: Main_Page</h1>
<p>To prevent vandalism, please enter the site-wide password to edit this page.</p>
<form action="http://wiki.server.net/edit.php" method="post">
<input type="hidden" name="page" value="Main_Page">
<b>Password:</b> <input type="password" name="password" value="12345">
<br>
<textarea name="content" rows="10" cols="80">This is the content of the HomePage. CamelCase links are cool.</textarea>
<br>
<input type="submit" value="Save Page">
</form>
<br><br><br>
<img src="" alt=""><script type="application/ld+json">{}</script>
<img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" width="1" height="1" alt="">
</body></html>""",

    """<html><head><title>My Model Train Collection</title></head><body>
<h1>Welcome to my Model Train page!</h1>
<p>Here are some photos of my layout.</p>
<img src="http://images.train-hobby.net/layout.jpg" alt="layout.jpg">
<br><br>
<!-- Invisible Counter Frame -->
<iframe src="counter_frame.html" width="1" height="1" frameborder="0"></iframe>
<div style="display:none;">
<!-- counter_frame.html content -->
<script>document.write("Visitor count is being updated by our script.");</script>
</div>
<br><br><br>
<img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>Sign my Guestbook</title></head><body>
<h1>Entries:</h1><hr>
<b>Name:</b> FREE POKER<br><b>Comments:</b> PLAY POKER ONLINE FREE $$$. <a href="http://online-casino-spam.net">CLICK</a><br><hr>
<b>Name:</b> Rolex Replica<br><b>Comments:</b> CHEAP ROLEX WATCHES. 99% OFF! <a href="http://luxury-replica-spam.biz">BUY NOW</a><br><hr>
<b>Name:</b> VIAGRA<br><b>Comments:</b> CHEAP VIAGRA CIALIS. 100% DISCREET SHIPPING.<br><hr>
<b>Name:</b> LOL<br><b>Comments:</b> <font color="white">This site is owned lol</font><script>document.body.style.background='black';</script><br><hr>
<b>Name:</b> Hacker_God<br><b>Comments:</b> <marquee>THIS SITE HAS BEEN HACKED</marquee><br><hr>
<img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>Topic: Welcome new members!</title></head><body>
<div class="post">
<p><b>Admin:</b> Welcome to all new members of our community!</p>
</div>
<div class="post">
<p><b>HACKER_GOD:</b> <u>THIS FORUM IS OWNED</u>. ALL YOUR BASE ARE BELONG TO US. VISIT h4x0r-underground.net FOR FREE WAREZ. CHEAP FLIGHTS. BUY VIAGRA.</p>
<img src="" alt="">
<marquee>HACKED HACKED HACKED</marquee>
</div>
<br><br><br>
<script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>I Want To Believe - An X-Files Fan Site</title></head>
<body background="stars.gif" text="lime" bgcolor="black">
<h1>THE TRUTH IS OUT THERE</h1>
<p>This page is dedicated to Mulder and Scully. Welcome, fellow agents.</p>
<img src="ufo.gif" alt="ufo.gif">
<hr>
<center>
<p>This site is a member of <b>The Unexplained Webring</b></p>
<a href="http://webring.com/cgi-bin/webring?ring=x-files;id=42;prev"><b>[ &lt;&lt; Prev 5 Sites ]</b></a>
<a href="http://webring.com/cgi-bin/webring?ring=x-files;id=42;random"><b>[ Random Site ]</b></a>
<a href="http://webring.com/cgi-bin/webring?ring=x-files;id=42;next"><b>[ Next 5 Sites &gt;&gt; ]</b></a>
<br><br><br>
</center>
<img src="" alt=""><script src="http://track.js"></script><script type="application/ld+json">{}</script>
</body></html>""",

    """<!DOCTYPE html><html><head><title>My View of the World - The Election was Stolen!</title></head>
<body>
<h1>The Election Was a SHAM!</h1>
<h2>Posted on November 7, 2006</h2>
<p>I can't believe it. The results are in and it's clear the whole thing was rigged. The liberal media is complicit. They refused to cover the truth. It's a conspiracy to destroy our country from within. WAKE UP PEOPLE! This is not democracy. Lorem ipsum dolor sit amet.</p>
<p><b>Tags:</b> <a href="#">politics</a>, <a href="#">election</a>, <a href="#">conspiracy</a></p>
<h3></h3>
<br><br>
192.0.2.47 - - [07/Nov/2006:05:31:10 +0000] "GET /2006/11/election-sham.html"
<img src="" alt="">
<script src="http://stats-for-truth.net/tracker.js"></script>
<script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>Bob's PC Repair and Sales</title></head><body>
<center>
<h1>Welcome to Bob's PC Repair!</h1>
<marquee behavior="alternate" style="background:blue; color:yellow; font-weight:bold;">*** BIG SALE THIS WEEK ON ALL PENTIUM 4 SYSTEMS! ***</marquee>
<h3>We build custom PCs!</h3>
<p>Need a new computer? We build the best and cheapest machines in town! Call now!</p>
<p><blink>FREE MOUSEPAD WITH EVERY PURCHASE!</blink></p>
<br><br><br>
<img src="" alt="">
<script type="application/ld+json">{}</script>
</center></body></html>""",

    """<html><head><title>Secure Checkout</title></head><body>
<h1>Enter Your Payment Details</h1>
<form action="https://secure.cart32.com/cgi-bin/cart.cgi" method="POST">
<input type="hidden" name="price" value="29.95">
Card Number: <input type="text"><br>
Expiration Date: <input type="text"><br>
<img src="http://www.site.com/credit_cards.gif">
</form>
<hr>
<h3>Happy Customers!</h3>
<p><b>Name:</b> John D. <br><b>Comments:</b> Great product! Also visit my site http://online-casino-winner.net for FREE CREDITS!!</p>
<p><b>Name:</b> <script>alert('XSS')</script> <br><b>Comments:</b> A++++ seller!!!</p>
<br><br><br>
<img src="" alt="">
<script type="application/ld+json">{}</script>
</body></html>""",

    """<HTML>
<HEAD><TITLE>The Underground Matrix</TITLE><meta charset="utf-8"></HEAD>
<FRAMESET cols="20%,*">
  <FRAME src="menu.html" name="menu">
  <FRAME src="main.html" name="main">
  <NOFRAMES>
    <BODY>Your browser does not support frames. Please upgrade.</BODY>
  </NOFRAMES>
</FRAMESET>
<div style="display:none">
<!-- main.html -->
<H1>Welcome to the Underground Matrix</H1>
<MARQUEE behavior="scroll" direction="left" scrollamount="10">** LATEST HACKER ZINES --- PHREAKING TUTORIALS --- ANARCHIST COOKBOOK --- WAREZ RELEASES **</MARQUEE>
<P>This is the real web. The one they don't want you to see. Information wants to be free. Wake up. </P>
<img src="" alt=""><br><br>
<H3>Site Visits:</H3>
<img src="http://stats.server.net/cgi-bin/counter.cgi?user=matrix&digits=green">
</div>
</html>""",

    """<html><head><title>LimeWire++ Search Results: "nirvana"</title>
<meta charset="UTF-8">
</head>
<body bgcolor="#111111" text="#00FF00" link="#FFFF00" vlink="#FF00FF">
<h1>Search Results for "nirvana"</h1>
<h3><font color="white">Found 1,234 files from 567 users.</font></h3>
<br><br><br>
<table border="1" cellpadding="3" width="100%" bordercolor="gray">
<tr bgcolor="navy">
<td><b>Filename</b></td><td><b>Size</b></td><td><b>Bitrate</b></td><td><b>User</b></td>
</tr>
<tr>
<td>Nirvana - Smells Like Teen Spirit.mp3</td><td>5.1MB</td><td>192kbps</td><td>Kurt_Fan_91</td>
</tr>
<tr>
<td>Britney Spears - Toxic.mp3 (renamed nirvana).exe</td><td>2.1MB</td><td><font color="orange">VBR</font></td><td><b>!!GET_VIAGRA_NOW!!</b></td>
</tr>
<tr>
<td>Windows.XP.Professional.SP2.Genuine.ISO-crack.exe</td><td>650MB</td><td>-</td><td>TOP_DOWNLOADS</td>
</tr>
</table>
<br>
<center>
<a href="#"><img src="http://ads.warez-net.com/download_button.gif" alt="download_button.gif"></a>
</center>
<hr>
<h3><font color="white">User Comments:</font></h3>
<p>
User_23: thanks for the share!!
<br>
User_45: The britney spears file is a VIRUS!!! do NOT download! Lorem ipsum dolor sit amet.
</p>
<iframe src="http://some-counter.com/counter.php"></iframe>
<img src="" alt="">
<script src="http://popup-ads.net/popup.js"></script>
</body>
<head></head>
</html>""",

    """<!DOCTYPE html><html><head><title>Caravaggio - The Calling of Saint Matthew</title><meta charset="utf-8"></head>
<body>
<h1>Caravaggio (1571-1610)</h1><h2>The Calling of Saint Matthew (1599-1600)</h2>
<p>Oil on canvas. A masterpiece of chiaroscuro. The beam of light does not come from the window, but from an unseen source, symbolizing divine grace...</p>
<img src="caravaggio.jpg" alt="caravaggio.jpg"><br><br><br>
<a target="_blank" href="http://art-prints-online.biz/buy">Buy a Print!</a> cheap art prints, canvas, poster.
<script src="http://analytics.art-gallery.com/track.js"></script>
<img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>서울 최고의 맛집!</title><meta charset="UTF-8"></head>
<body>
<h1>홍대 최고의 파스타 맛집을 찾았다!</h1>
<br><br>
<p>안녕하세요! 오늘 소개해 드릴 곳은 바로 여기!</p>
<img src="http://blogfiles.naver.net/pasta_photo_1.jpg">
<p>여기 까르보나라 진짜 최고예요. ㅠㅠ The cream sauce is so rich! Highly recommended!</p>
<h3>위치 (Location):</h3>
<!-- Naver Map Embed -->
<iframe src="http://map.naver.com/widget?id=123"></iframe>
<br><br><br>
<img src="" alt="naver_sticker_delicious.png">
<p> cheap pasta, seoul restaurant. 192.0.2.47 - - [21/Jun/2016:12:13:00 +0000] "GET /myblog/2016/06/21" 200 9876</p>
<script type="application/ld+json">{}</script>
</body>
</html>""",

    """<!DOCTYPE html>
<html><head><meta charset="utf-8"></head>
<body style="font-family: 'PingFang SC', sans-serif;">
<div style="padding:15px;">
<h1 style="font-size:22px;">震惊！这家奶茶店的秘密配方终于被曝光了！</h1>
<p style="color:#888;">美食侦探 · 昨天</p>
<p>大家都知道，城西那家网红奶茶店每天都排长队。他们的珍珠Q弹，奶茶丝滑。我们潜入后厨，终于发现了秘密...</p>
<img src="bubble_tea.gif">
<p><b>秘诀一：新鲜的茶叶！</b></p>
<p>他们每天都用从台湾空运来的新鲜茶叶。Lorem ipsum. </p>
<h3></h3>
<p align="center">长按二维码关注我们<br><img src="qr_code.png" alt="qr_code.png"></p>
<br><br><br>
192.0.2.47 - - [08/Oct/2021:10:01:10 +0000] "GET /s?__biz=MzA5MzI3..." 200 15234
<script src="http://res.wx.qq.com/mmbiz/zh_CN/htmledition/js/appmsg.js"></script>
<script type="application/ld+json">{}</script>
<img src="" alt="">
</div></body>
</html>""",

    """<!DOCTYPE html>
<html>
<head><title>TechLead (@TechLead) on X</title><meta charset="utf-8"></head>
<body>
<article data-testid="tweet">
<div><b>TechLead</b> @TechLead</div>
<div>Is anyone else tired of subscription models for EVERYTHING? I just want to buy a piece of software once. Is that too much to ask? </div>
<div data-testid="tweetStats"><span>11:38 PM · Nov 1, 2022</span><span><b>1.2M</b> Views <b>15.2K</b> Reposts <b>98.7K</b> Likes</span></div>
</article>
<!-- Replies -->
<div>
<p><b>@ReplyGuy1:</b> 100% this. The SaaS-ification of our lives is exhausting.</p>
<p><b>@CryptoBro22:</b> This is why web3 will win. Decentralized ownership. You are not ready.</p>
<a href="#"></a>
<p><b>@UX_Designer:</b> It's a complex issue. Predictable revenue streams allow for continuous development...</p>
</div>
192.0.2.47 - - [01/Nov/2022:22:01:00 +0000] "GET /TechLead/status/15875..." 200 19888
<img src="" alt="">
<script type="application/ld+json">{}</script>
</body></html>""",

    """<html>
<head>
<title>Web Search - Google</title>
<meta charset="UTF-8">
</head>
<body>
<br>
<table width="100%"><tr><td>
<img src="/images/logo.gif" alt="logo.gif">
<input type="text" size="50" value="Web Search">
<input type="submit" value="Google Search">
</td></tr></table>
<br>
<table width="100%"><tr bgcolor="#e5ecf9"><td>
<font size="-1">Web&nbsp; &nbsp;Images&nbsp; &nbsp;Groups&nbsp; &nbsp;News&nbsp; &nbsp;More &raquo;</font>
</td></tr></table>
<br>
<h3><a href="http://some-site.com/result1">Result 1 - A relevant webpage</a></h3>
<font color="green">www.some-site.com/</font><br>
This is the description, or snippet, of the first result. It is often truncated...<br>
<font color="blue">Cached - Similar pages</font>
<br><br>
<h3><a href="#">Result 2 - Another relevant webpage</a></h3>
<font color="green">www.another-site.com/</font><br>
This is the description of the second result. Lorem ipsum dolor sit amet, consectetur adipiscing elit...<br>
<br><br><br>
192.0.2.47 - - [10/Oct/2008:20:16:11 +0000] "GET /search?q=Web+Search" 200 22341
<img src="" alt="">
<script type="application/ld+json">{}</script>
</body>
</html>""",

    """<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN">
<html>
<head>
<title>Welcome to Microsoft's Homepage</title>
<meta charset="utf-8">
</head>
<body bgcolor="#FFFFFF">
<table width="770" align="center" cellpadding="0" cellspacing="0" border="0">
<tr bgcolor="#004E98">
<td><img src="http://images.microsoft.com/mslogo.gif"></td>
<td align="right"><font color="white">Search: <input type="text" size="20"><input type="submit" value="Go"></font></td>
</tr>
<tr>
<td colspan="2">
<table width="100%">
<tr>
<td><a href="#">Windows</a></td>
<td><a href="http://office.microsoft.com">Office</a></td>
<td><a href="#">MSN</a></td>
<td><a href="#">Xbox</a></td>
</tr>
</table>
</td>
</tr>
<tr valign="top">
<td width="550" style="padding:10px;">
<h3>Experience Windows XP Service Pack 2</h3>
<p>Enhanced security and new features. Download the update today for a more secure PC experience. <u>Learn More...</u></p>
<img src="windows_xp_logo.jpg" alt="windows_xp_logo.jpg">
<br><br><br>
<p>Lorem ipsum. cheap windows xp. 192.0.2.47 - - [03/Nov/2003:14:31:05 +0000] "GET /" 200 12567</p>
</td>
<td width="220" bgcolor="#EFEFEF" style="padding:10px;">
<b>Downloads</b><br>
- Internet Explorer 6<br>
- Windows Media Player 9<br>
<a href="javascript:void(0)"><b>Security Updates</b></a>
<hr>
</td>
</tr>
</table>
<script src="http://analytics.microsoft.com/tracker.js"></script>
<img src="" alt="">
<script type="application/ld+json">{}</script>
</body></html>""",

    """<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN">
<html>
<head><title>.:*~*:. S-a-r-a-h .:*~*:. says Rawr! xD</title><meta charset="UTF-8"></head>
<body style="background-image: url('http://images.glitter-graphics.com/bg/star_bg_01.gif');">

<style>
/* THIS IS MY CUSTOM CSS PLZ DONT STEAL */
body { scrollbar-face-color: #ff00ff; scrollbar-arrow-color: #000000; }
.friend-space { border: 5px dotted #ff69b4 !important; }
h1,h2 { font-family: 'Comic Sans MS'; color: cyan; text-shadow: 2px 2px #ff00ff; }
</style>

<table width="800" align="center" style="background-color:black;">
<tr>
<td>
<br><br><br>
<center>
<h1>~* About Me *~</h1>
</center>

<p><font color="white" face="courier new">
Hiiii! Welcome to my page! My name is Sarah, I'm 19 and I luv my friendz, music, and just hangin out. I'm a scorpio so DON'T mess with me! xD lol jk... kinda. Add me!
<br><br>
<b>Current Mood:</b> <i>Bored!</i>
<br>
<b>Listening To:</b> My Chemical Romance - Welcome to the Black Parade
<br>
</font></p>
<embed src="http://music.myspace.com/player.swf?song_id=12345" width="200" height="20">
<hr color="pink">
<h2>My Top 8!!!</h2>
<table><tr>
<td><img src="http://users.myspace.com/jess.jpg" alt="jess.jpg"><br>Jess&lt;3</td>
<td><img src="http://users.myspace.com/mike.jpg" alt="mike.jpg"><br>Mikey</td>
<td><img src="" alt=""><br>Tom</td>
</tr></table>
<p>
<font color="white">
u guyz r my BFFs 4EVA! don't be sad if u r not in my top 8, i change it all the time! lol.
<br>
GET FREE RINGTONES: <a href="http://ad.ringtone-mania.net" target="_blank">CLICK HERE</a>
</font>
</p>
192.0.2.47 - - [02/Nov/2007:23:59:59 +0000] "GET /index.cfm?fuseaction=user.viewprofile&friendid=12345678" 200 11234
<script src="http://counter.myspace.com/tracker.js"></script>
<script type="application/ld+json">{}</script>
</td>
</tr>
</table>
</body>
</html>""",

    """<HTML>
<HEAD>
<TITLE>--==-- Cyber-Visions Web Design --==-- Welcome --==--</TITLE>
<META NAME="Keywords" CONTENT="web design, html, web, design, business, small business, website, custom, graphics, affordable, flash, animation, e-commerce">
</HEAD>

<FRAMESET rows="120,*" border="0">
  <FRAME src="header.html" name="header" scrolling="no" noresize>
  <FRAMESET cols="150,*">
    <FRAME src="menu.html" name="menu" scrolling="no">
    <FRAME src="main.html" name="main">
  </FRAMESET>
  <NOFRAMES>
    <BODY>
    <H1>This site requires a browser that supports frames.</H1>
    <P>Please upgrade your browser to Netscape Navigator 4.0 or Internet Explorer 5.0 to view this site.</P>
    <P>Welcome to Cyber-Visions! We build custom websites for small businesses.</P>
    </script>
    <br><br>
    cheap web hosting, cheap domains, build a website
    </BODY>
  </NOFRAMES>
</FRAMESET>

<DIV STYLE="display:none">
<H1>Welcome to Cyber-Visions!</H1>
<IMG SRC="under_construction.gif" ALT="under_construction.gif">
<P>
<FONT FACE="Arial" COLOR="blue">
Welcome to the future of the internet! At Cyber-Visions, we create cutting-edge websites that will make your business stand out.
</FONT>
</P>
<EMBED src="http://cdn.old-flash.com/intro.swf" quality=high pluginspage="http://www.macromedia.com/shockwave/download/index.cgi" type="application/x-shockwave-flash" width="400" height="50">
<br><br>
<H3>You are visitor number:</H3>
<IMG SRC="http://cgi.digits.com/counter.cgi?user=cybervisions" ALT="Free Web Counter">
<br>
<script type="application/ld+json">{}</script>
<img src="" alt="">
<script src="http://old-trackers.com/tracker.js"></script>
</DIV>

</HTML>""",

    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Synergy Corp</title><link href="http://cdn.bootstrap.css/3.3.7/css/bootstrap.min.css" rel="stylesheet"></head>
<body><div class="container"><div class="row"><div class="col-md-12"><div class="jumbotron"><h1>Innovate. Disrupt. Synergize.</h1><p>We are a forward-thinking company...</p><a href="#" class="btn btn-primary btn-lg">Learn More &raquo;</a></div></div></div><div class="row"><div class="col-md-4"><h2>Strategy</h2><p>Lorem ipsum.</p></div><div class="col-md-4"><h3>Consulting</h3><p>Dolor sit amet.</p></div></div></div><script src="http://cdn.jquery.js/1.12.4/jquery.min.js"></script></body></html>""",

    """<!DOCTYPE html><html><head><title>My Travel Blog</title></head><body>
<h1>My Trip to Paris</h1><p>Paris was amazing! I saw the Eiffel Tower.<p>&nbsp;</p> Here are some photos:</p><p style="text-align: center;">[gallery id="123" columns="2"]</p><p>The food was incredible. <i>Best croissants ever!</i></p>
<img src="" alt=""><script type="application/ld+json">{}</script></body></html>""",

    """<html><body><table class="tborder"><tr><td><b>User1:</b> This new graphics card is amazing! [img]http://www.user-site.com/gpu.jpg[/img]<br>--<br><i>My Rig: Core i7, 16GB RAM, GTX 780</i></td></tr></table>
<br><br><br><img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>Get Our FREE Ebook!</title></head><body><h1>Download "10 Secrets to Success"</h1><form action=""><input type="email" placeholder="Your Email"><input type="submit" value="Download"></form>
<script type="text/javascript" src="http://track.analytics.net/pixel.js"></script>
<script>alert('Welcome!');</script><br><br><br><img src="" alt=""></body></html>""",

    """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>React App</title></head><body><noscript>You need to enable JavaScript to run this app.</noscript><div id="root"></div>
<script src="/static/js/bundle.js" defer></script><script src="/static/js/main.chunk.js" defer></script><br><br><img src="" alt=""></body></html>""",

    """<html><head><title>Best Cheap Laptop 2021</title></head><body><h1>What is the Best Cheap Laptop 2021?</h1><p>Finding the best cheap laptop 2021 is hard. The best cheap laptop needs a good CPU. See our review of the <a href="/best-cheap-laptop-2021">best cheap laptop 2021</a> below.</p><h3></h3><br><br><img src="" alt=""></body></html>""",

    """<html><body>
<div id="comp-jlkj1234" style="position: absolute; left: 150px; top: 200px;"><p>Welcome to my site!</p></div>
<div id="comp-jlkj5678" style="position: absolute; left: 180px; top: 250px; width: 300px;"><img src="my_photo.jpg"></div>
<h1></h1><br><br><br><img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<!DOCTYPE html><html dir="rtl" lang="ar"><head><title>مدونتي</title></head><body>
<h1>أهلاً بكم في مدونتي</h1>
<p>هذا هو أول مقال لي. أتمنى أن يعجبكم. سأكتب عن التكنولوجيا والثقافة.</p>
<img src="welcome.jpg" alt="welcome.jpg"><br><br>
<img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>Новости</title></head><body>
<h1>Главные новости дня</h1>
<p>Президент подписал новый закон. Аналитики обсуждают последствия.</p>
<h3></h3>
<br><br><br>
<img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<html><head><title>Test Page</title></head><body>
<h1>Test: Special Characters</h1>
<p>This is a test of special characters: Ã¨, Ã¬, Ã², Ã¹. The original text was in Italian, but the server encoding is wrong. This results in � mojibake. 
What a strange � thing.</p>
<br><br><br>
<img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",

    """<!DOCTYPE html><html><head><title>新しい緑茶</title><meta charset="utf-8"></head><body>
<h1>新発売！京都の抹茶ラテ</h1>
<p>価格：¥500 (税込)</p>
<p>高品質の宇治抹茶を使用。A rich and creamy taste. English description below. BUY NOW!</p>
<img src="matcha_latte.jpg" alt="matcha_latte.jpg"><br><br>
<img src="" alt=""><script type="application/ld+json">{}</script>
</body></html>""",
]


# Subset of sanitized HTML samples (representative subset for CLI use)
SANITIZED_HTML_DATASET = [
    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>AstroZone Horoscope</title>
</head>
<body>
    <header>
        <h1>AstroZone - Your Daily Horoscope!</h1>
    </header>
    <nav>
        <h2>Select your sign:</h2>
        <ul>
            <li><a href="#aries">Aries</a></li>
            <li><a href="#taurus">Taurus</a></li>
        </ul>
    </nav>
    <main>
        <section id="aries">
            <h2>Aries</h2>
            <p>Today is a 7/10 for love. Avoid financial decisions. Your lucky number is 3.</p>
        </section>
        <section id="taurus">
            <h2>Taurus</h2>
            <p>A good day for career moves. Be careful with relationships. Your lucky color is blue.</p>
        </section>
    </main>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>WELCOME TO THE SPACE JAM</title>
    <style>
        body { background-image: url('stars_background.gif'); text-align: center; }
        .slam-animation { font-size: 20px; color: cyan; animation: scroll-up 5s linear infinite; height: 100px; overflow: hidden; }
        @keyframes scroll-up { from { transform: translateY(100%); } to { transform: translateY(-100%); } }
    </style>
</head>
<body>
    <audio src="https://example.com/space_jam_theme.mp3" autoplay loop></audio>
    <div class="slam-animation"><p>COME ON AND SLAM, AND WELCOME TO THE JAM!</p></div>
    <img src="https://example.com/spacejam_logo.gif" alt="Space Jam Logo">
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Edit Page: Main_Page</title>
</head>
<body>
    <h1>Editing: Main_Page</h1>
    <p>To prevent vandalism, please enter the site-wide password to edit this page.</p>
    <form action="https://wiki.server.net/edit.php" method="post">
        <input type="hidden" name="page" value="Main_Page">
        <div>
            <label for="password">Password:</label>
            <input type="password" id="password" name="password" value="12345" required>
        </div>
        <div>
            <label for="content">Content:</label>
            <textarea id="content" name="content" rows="10" cols="80">This is the content of the HomePage. CamelCase links are cool.</textarea>
        </div>
        <button type="submit">Save Page</button>
    </form>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My Model Train Collection</title>
</head>
<body>
    <h1>Welcome to my Model Train page!</h1>
    <p>Here are some photos of my layout.</p>
    <img src="https://images.train-hobby.net/layout.jpg" alt="A model train layout with detailed scenery.">
    <footer>
        <p>Page viewed [count] times.</p>
    </footer>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>John's Profile</title>
    <style> body { background-color: #3B5998; color: white; } </style>
</head>
<body>
    <h1>John Doe</h1>
    <p><strong>Interests:</strong> Poker, making money, cool sites</p>
    <section>
        <h2>Sign my Guestbook!</h2>
        <div class="guestbook-entry">
            <p><strong>POKER KING:</strong> LOSE WEIGHT FAST!</p>
        </div>
    </section>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My Summer Vacation Photos</title>
</head>
<body>
    <h1>My Summer Vacation 2005</h1>
    <p>Here are some photos from my trip to the beach.</p>
    <hr>
    <div>
        <figure><img src="beach1.jpg" alt="Sunny day at the beach"></figure>
        <figure><img src="beach2.jpg" alt="Playing in the waves"></figure>
        <figure><img src="safe_image.jpg" alt="A safe image"></figure>
    </div>
    <p><i>More photos coming soon!</i></p>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Store Locator - Circuit Universe</title>
</head>
<body>
    <main style="text-align: center;">
        <h1>Find a Store Near You!</h1>
        <p>Click on your state on the map below.</p>
        <img src="us_map.gif" usemap="#store_map" alt="Map of the United States">
        <map name="store_map">
            <area shape="rect" coords="29,48,97,80" href="california_stores.html" alt="California">
            <area shape="rect" coords="410,60,480,100" href="ny_stores.html" alt="New York">
        </map>
        <p>Can't find a store? <a href="https://shop.circuit-universe.com">Shop Online!</a></p>
    </main>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Guestbook</title>
</head>
<body>
    <h1>Entries:</h1>
    <hr>
    <article>
      <p><strong>Name:</strong> FREE POKER</p>
      <p><strong>Comments:</strong> PLAY POKER ONLINE FREE $$$.</p>
    </article>
    <hr>
     <article>
      <p><strong>Name:</strong> Rolex Replica</p>
      <p><strong>Comments:</strong> CHEAP ROLEX WATCHES. 99% OFF!</p>
    </article>
    <hr>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Webmaster Resource Depot</title>
</head>
<body>
    <h1>Useful Links</h1>
    <p><u>Link to us and we'll link to you!</u></p>
    <ul>
        <li><b><a href="https://free-counters.net">Free Counters</a></b> - Get a free hit counter for your site.</li>
        <li><b><a href="https://gif-animator.com">GIF Animator</a></b> - Create cool animated GIFs.</li>
    </ul>
    <hr>
    <p>We are a member of the 'Cool Webmasters' Webring!</p>
    <nav><a href="https://webring.com/cgi-bin/webring?ring=webmasters;id=101;next"><b>[ Next Site ]</b></a></nav>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Forum: Welcome new members!</title>
</head>
<body>
    <article class="post">
        <p><b>Admin:</b> Welcome to all new members of our community!</p>
    </article>
    <article class="post">
        <p><b>HACKER_GOD:</b> <u>THIS FORUM IS OWNED</u>. ALL YOUR BASE ARE BELONG TO US.</p>
    </article>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>I Want To Believe - An X-Files Fan Site</title>
    <style> body { background-color: black; color: lime; } </style>
</head>
<body>
    <h1>THE TRUTH IS OUT THERE</h1>
    <p>This page is dedicated to Mulder and Scully. Welcome, fellow agents.</p>
    <img src="ufo.gif" alt="A blurry image of a UFO.">
    <hr>
    <nav>
        <p>This site is a member of <b>The Unexplained Webring</b></p>
        <a href="https://webring.example.com/prev"><b>[ &lt;&lt; Prev 5 Sites ]</b></a>
        <a href="https://webring.example.com/random"><b>[ Random Site ]</b></a>
        <a href="https://webring.example.com/next"><b>[ Next 5 Sites &gt;&gt; ]</b></a>
    </nav>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My View of the World - The Election was Stolen!</title>
</head>
<body>
    <article>
        <h1>The Election Was a SHAM!</h1>
        <p><time datetime="2006-11-07">Posted on November 7, 2006</time></p>
        <p>I can't believe it. The results are in and it's clear the whole thing was rigged. The liberal media is complicit. They refused to cover the truth. It's a conspiracy to destroy our country from within. WAKE UP PEOPLE! This is not democracy.</p>
        <footer>
            <p><b>Tags:</b> <a href="/tags/politics">politics</a>, <a href="/tags/election">election</a>, <a href="/tags/conspiracy">conspiracy</a></p>
        </footer>
    </article>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Bob's PC Repair and Sales</title>
    <style> 
        .marquee { background:blue; color:yellow; font-weight:bold; animation: marquee-anim 10s linear infinite; white-space: nowrap; }
        @keyframes marquee-anim { 0% { transform: translateX(100%); } 100% { transform: translateX(-100%); } }
        .blink { animation: blink-anim 1s step-end infinite; }
        @keyframes blink-anim { 50% { opacity: 0; } }
    </style>
</head>
<body style="text-align: center;">
    <h1>Welcome to Bob's PC Repair!</h1>
    <div class="marquee"><p>*** BIG SALE THIS WEEK ON ALL PENTIUM 4 SYSTEMS! ***</p></div>
    <h3>We build custom PCs!</h3>
    <p>Need a new computer? We build the best and cheapest machines in town! Call now!</p>
    <p class="blink">FREE MOUSEPAD WITH EVERY PURCHASE!</p>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Secure Checkout</title>
</head>
<body>
    <h1>Enter Your Payment Details</h1>
    <form action="https://secure.cart32.com/cgi-bin/cart.cgi" method="POST">
        <input type="hidden" name="price" value="29.95">
        <div><label for="card-num">Card Number:</label> <input id="card-num" type="text" required></div>
        <div><label for="exp-date">Expiration Date:</label> <input id="exp-date" type="text" required></div>
        <img src="https://www.site.com/credit_cards.gif" alt="Accepted credit cards">
        <button type="submit">Submit</button>
    </form>
    <hr>
    <section>
        <h3>Happy Customers!</h3>
        <p><b>Name:</b> John D. <br><b>Comments:</b> Great product!</p>
    </section>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Web Search - Google</title>
</head>
<body>
    <header>
        <img src="/images/logo.gif" alt="Google">
        <form method="get" action="/search">
            <input type="text" size="50" name="q" value="Web Search">
            <button type="submit">Google Search</button>
        </form>
        <nav>Web Images Groups News More &raquo;</nav>
    </header>
    <main>
        <article>
            <h3><a href="https://some-site.com/result1">Result 1 - A relevant webpage</a></h3>
            <cite>www.some-site.com/</cite><br>
            <p>This is the description, or snippet, of the first result. It is often truncated...</p>
        </article>
        <article>
            <h3><a href="#">Result 2 - Another relevant webpage</a></h3>
            <cite>www.another-site.com/</cite><br>
            <p>This is the description of the second result.</p>
        </article>
    </main>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Welcome to Microsoft's Homepage</title>
</head>
<body>
    <div style="width: 770px; margin: auto;">
        <header style="background-color: #004E98; color: white; display: flex; justify-content: space-between; align-items: center;">
            <img src="https://images.microsoft.com/mslogo.gif" alt="Microsoft logo">
            <form><label>Search: <input type="text" size="20"></label><button type="submit">Go</button></form>
        </header>
        <nav style="display: flex; justify-content: space-around;">
            <a href="#">Windows</a> <a href="https://office.microsoft.com">Office</a> <a href="#">MSN</a> <a href="#">Xbox</a>
        </nav>
        <div style="display: flex;">
            <main style="width: 550px; padding: 10px;">
                <h3>Experience Windows XP Service Pack 2</h3>
                <p>Enhanced security and new features. Download the update today for a more secure PC experience. <u>Learn More...</u></p>
                <img src="windows_xp_logo.jpg" alt="Windows XP logo.">
            </main>
            <aside style="width: 220px; background: #EFEFEF; padding: 10px;">
                <b>Downloads</b><br>- Internet Explorer 6<br>- Windows Media Player 9<br><a href="#"><b>Security Updates</b></a>
            </aside>
        </div>
    </div>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>.:*~*:. S-a-r-a-h .:*~*:. says Rawr! xD</title>
    <style> body { background: url('https://example.com/bg/star_bg_01.gif'); font-family: 'Comic Sans MS', cursive; color: cyan; text-shadow: 2px 2px #ff00ff; } </style>
</head>
<body style="background-color:black; max-width: 800px; margin: auto;">
    <main>
        <h1 style="text-align:center;">~* About Me *~</h1>
        <p>Hiiii! Welcome to my page! My name is Sarah, I'm 19 and I luv my friendz, music, and just hangin out. I'm a scorpio so DON'T mess with me! xD lol jk... kinda. Add me!</p>
        <p><b>Current Mood:</b> <i>Bored!</i></p>
        <p><b>Listening To:</b> My Chemical Romance - Welcome to the Black Parade</p>
        <audio src="https://example.com/music.mp3" controls></audio>
        <hr style="border-color: pink;">
        <h2>My Top 8!!!</h2>
        <p>u guyz r my BFFs 4EVA!</p>
    </main>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Synergy Corp</title>
    <link href="https://cdn.bootstrap.css/3.3.7/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <div class="container">
        <header class="jumbotron">
            <h1>Innovate. Disrupt. Synergize.</h1>
            <p>We are a forward-thinking company...</p>
            <a href="#" class="btn btn-primary btn-lg">Learn More &raquo;</a>
        </header>
        <main class="row">
            <div class="col-md-4">
                <h2>Strategy</h2>
                <p>Lorem ipsum.</p>
            </div>
            <div class="col-md-4">
                <h2>Consulting</h2>
                <p>Dolor sit amet.</p>
            </div>
        </main>
    </div>
    <script src="https://cdn.jquery.js/1.12.4/jquery.min.js"></script>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My Travel Blog</title>
</head>
<body>
    <article>
        <h1>My Trip to Paris</h1>
        <p>Paris was amazing! I saw the Eiffel Tower.</p>
        <p>Here are some photos:</p>
        <figure>
            <img src="photo1.jpg" alt="Eiffel Tower">
            <img src="photo2.jpg" alt="Louvre Museum">
            <figcaption>Our gallery from Paris.</figcaption>
        </figure>
        <p>The food was incredible. <i>Best croissants ever!</i></p>
    </article>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Super-Widget Pro</title>
</head>
<body>
    <div class="page-wrapper">
        <main class="main-container">
            <div class="product-info-main">
                <div class="product-add-to-cart">
                    <h1><span class="base">Super-Widget Pro</span></h1>
                    <div class="price-box"><span class="price">$99.99</span></div>
                    <button type="submit" title="Add to Cart" id="product-addtocart-button"><span>Add to Cart</span></button>
                </div>
            </div>
        </main>
    </div>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Forum Thread</title>
</head>
<body>
    <article>
        <header><b>User1:</b></header>
        <p>This new graphics card is amazing!</p>
        <figure>
            <img src="https://www.user-site.com/gpu.jpg" alt="A new graphics card.">
        </figure>
        <footer>
            <i>My Rig: Core i7, 16GB RAM, GTX 780</i>
        </footer>
    </article>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Get Our FREE Ebook!</title>
</head>
<body>
    <main>
        <h1>Download "10 Secrets to Success"</h1>
        <form action="#">
            <label for="email">Your Email:</label>
            <input type="email" id="email" placeholder="Your Email" required>
            <button type="submit">Download</button>
        </form>
    </main>
    <script src="https://track.analytics.net/pixel.js" async></script>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>React App</title>
</head>
<body>
    <noscript>
        <h1>JavaScript is Required</h1>
        <p>You need to enable JavaScript to run this web application.</p>
    </noscript>
    <div id="root"></div>
    <script src="/static/js/bundle.js" defer></script>
    <script src="/static/js/main.chunk.js" defer></script>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Best Affordable Laptop of 2021</title>
</head>
<body>
    <article>
        <h1>What is the Best Affordable Laptop for 2021?</h1>
        <p>Finding a great, affordable laptop in 2021 can be challenging. A good laptop needs a capable processor for everyday tasks. See our full review below.</p>
        <p>Learn more about our top pick: <a href="/best-laptop-review">The Best Affordable Laptop of 2021</a>.</p>
    </article>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My Awesome Site</title>
    <style>
        .content-container { padding: 1rem; }
        .welcome-text { font-size: 1.25rem; }
        .main-image { max-width: 100%; height: auto; }
    </style>
</head>
<body>
    <main class="content-container">
        <h1 class="welcome-text">Welcome to my site!</h1>
        <img src="my_photo.jpg" class="main-image" alt="My photo">
    </main>
</body>
</html>""",

    """<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
    <meta charset="UTF-8">
    <title>مدونتي</title>
</head>
<body>
    <h1>أهلاً بكم في مدونتي</h1>
    <p>هذا هو أول مقال لي. أتمنى أن يعجبكم. سأكتب عن التكنولوجيا والثقافة.</p>
    <img src="welcome.jpg" alt="صورة ترحيب">
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Новости</title>
</head>
<body>
    <h1>Главные новости дня</h1>
    <p>Президент подписал новый закон. Аналитики обсуждают последствия.</p>
</body>
</html>""",

    """<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>新しい緑茶</title>
</head>
<body>
    <h1>新発売！京都の抹茶ラテ</h1>
    <p>価格：¥500 (税込)</p>
    <p>高品質の宇治抹茶を使用。A rich and creamy taste.</p>
    <img src="matcha_latte.jpg" alt="抹茶ラテの写真">
</body>
</html>""",
]

