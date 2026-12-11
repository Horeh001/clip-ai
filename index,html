
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Clip AI | AI Video Studio</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#090a10;color:#f5f5fa;font-family:Arial,sans-serif}
.app{display:flex;min-height:100vh}
.sidebar{width:230px;background:#10111a;border-right:1px solid #252637;padding:28px 20px}
.logo{font-size:27px;font-weight:900;margin-bottom:50px}
.logo span{color:#a78bfa}
.nav{padding:14px;border-radius:10px;color:#9295a9;margin-bottom:9px;font-size:14px}
.nav.active{background:#29213e;color:#d7c6ff}
.bottom{margin-top:60px;color:#777b8d;font-size:12px}
main{flex:1;padding:38px;max-width:1200px;margin:auto;width:100%}
header{display:flex;justify-content:space-between;align-items:center;margin-bottom:48px}
header h3{font-size:20px}
.account{background:#171b25;padding:10px 15px;border-radius:30px;font-size:12px;color:#b8b9c9}
h1{font-size:42px;margin-bottom:13px}
.purple{color:#a78bfa}
.subtitle{color:#9295a9;line-height:1.7;margin-bottom:35px}
.panel{background:#121520;border:1px solid #292d3e;border-radius:17px;padding:27px;margin-bottom:30px}
.tabs{display:flex;gap:10px;margin-bottom:25px}
.tab{background:#202435;color:#aaa;border:1px solid #35394b;padding:12px 18px;border-radius:9px;cursor:pointer}
.tab.active{background:#302448;color:#d6c6ff;border-color:#a78bfa}
label{display:block;color:#c4c5d2;font-size:13px;margin-bottom:11px}
input{width:100%;background:#0a0c14;color:white;border:1px solid #36394b;border-radius:10px;padding:15px;margin-bottom:22px}
.drop{border:2px dashed #45445e;padding:35px;text-align:center;border-radius:13px;margin-bottom:22px;color:#aaa}
.drop strong{display:block;color:white;margin-bottom:9px}
button{cursor:pointer}
.generate{width:100%;padding:16px;border:0;border-radius:10px;background:linear-gradient(100deg,#8054e8,#a855f7);color:white;font-weight:bold;font-size:15px}
.generate:hover{opacity:.9}
.note{font-size:12px;color:#85899a;margin-top:14px;text-align:center}
.status{font-size:13px;color:#c5b2ff;margin-top:15px;text-align:center}
.hidden{display:none}
h2{font-size:19px;margin:30px 0 17px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:17px}
.card{background:#121520;border:1px solid #292d3e;padding:15px;border-radius:14px}
.preview{height:160px;background:#202435;border-radius:9px;display:flex;align-items:center;justify-content:center;color:#777;font-size:30px;margin-bottom:14px}
.card h3{font-size:14px;margin-bottom:7px}
.card p{font-size:12px;color:#888da0;line-height:1.5}
footer{color:#686d7e;font-size:12px;margin-top:50px}
@media(max-width:750px){.sidebar{display:none}main{padding:22px}h1{font-size:32px}.grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="app">
<aside class="sidebar">
<div class="logo">clip<span>AI.</span></div>
<div class="nav active">✦ Create clips</div>
<div class="nav">▣ My projects</div>
<div class="nav">◷ Recent activity</div>
<div class="nav">⚙ Settings</div>
<div class="bottom">PERSONAL WORKSPACE<br><br>Clip AI Studio v1.0</div>
</aside>

<main>
<header>
<h3>Dashboard</h3>
<div class="account">● Personal workspace</div>
</header>

<h1>Your videos.<br><span class="purple">Three perfect Shorts.</span></h1>
<p class="subtitle">Transform long-form videos into engaging vertical content with Clip AI.</p>

<section class="panel">
<div class="tabs">
<button class="tab active" id="urlTab" onclick="switchTab('url')">Paste video link</button>
<button class="tab" id="fileTab" onclick="switchTab('file')">Upload video</button>
</div>

<div id="urlArea">
<label>VIDEO URL</label>
<input id="url" type="url" placeholder="Paste your video link here...">
</div>

<div id="fileArea" class="hidden">
<label>UPLOAD YOUR VIDEO</label>
<div class="drop">
<strong>↑ Choose your video</strong>
<p>MP4, MOV, MKV and WEBM</p>
<input type="file" id="file" accept="video/*">
</div>
</div>

<label>OUTPUT FORMAT</label>
<input value="Vertical video — 9:16" disabled>
<label>NUMBER OF CLIPS</label>
<input value="3 Shorts" disabled>

<button class="generate" onclick="generate()">✦ Generate my Shorts</button>
<div class="status" id="status"></div>
<p class="note">Only process videos you own or have permission to repurpose.</p>
</section>

<h2>Your creations</h2>
<div class="grid" id="results">
<div class="card"><div class="preview">▶</div><h3>Short 01</h3><p>Your first generated clip will appear here.</p></div>
<div class="card"><div class="preview">▶</div><h3>Short 02</h3><p>Your second generated clip will appear here.</p></div>
<div class="card"><div class="preview">▶</div><h3>Short 03</h3><p>Your third generated clip will appear here.</p></div>
</div>

<footer>Clip AI Studio · Personal video workspace</footer>
</main>
</div>

<script>
function switchTab(type){
document.getElementById('urlArea').classList.toggle('hidden',type!=='url');
document.getElementById('fileArea').classList.toggle('hidden',type!=='file');
document.getElementById('urlTab').classList.toggle('active',type==='url');
document.getElementById('fileTab').classList.toggle('active',type==='file');
}
function generate(){
const fileMode=!document.getElementById('fileArea').classList.contains('hidden');
const url=document.getElementById('url').value.trim();
const file=document.getElementById('file').files[0];
const status=document.getElementById('status');
if(fileMode&&!file){status.textContent='Please choose a video first.';return;}
if(!fileMode&&!url){status.textContent='Please paste a video link first.';return;}
status.textContent='Your input is ready. Connect the Clip AI processing engine to generate your Shorts.';
}
</script>
</body>
</html>

