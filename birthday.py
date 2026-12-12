# birthday.py - For Vinnu...my Painkiller
# Run: python birthday.py  -> open http://127.0.0.1:5000

from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>For Vinnu</title>
<style>
  body{margin:0;font-family:'Comic Sans MS',cursive;background:#ffe6ee;text-align:center;overflow-x:hidden}
  .screen{display:none;min-height:100vh;padding:30px 20px;box-sizing:border-box}
  .active{display:block}
  h1{color:#c2185b;font-style:italic}
  .btn{padding:12px 28px;border-radius:25px;border:none;font-size:18px;cursor:pointer}
  .yes{background:#e91e63;color:white}
  .no{background:white;color:#e91e63;border:2px solid #e91e63;position:absolute}
  .balloon{font-size:70px;cursor:pointer;display:inline-block;margin:15px;transition:0.2s}
  .balloon:active{transform:scale(1.4)}
  .cake{font-size:100px;cursor:pointer}
  .envelope{font-size:90px;cursor:pointer}
  .letter{background:#fff8e1;padding:20px;border-radius:15px;text-align:left;min-height:300px;white-space:pre-wrap;font-family:cursive}
  .gift{font-size:90px;cursor:pointer}
  .keypad button{width:60px;height:60px;border-radius:50%;font-size:22px;margin:5px;border:none;background:white;color:#c2185b}
  .code-box{display:inline-block;width:45px;height:50px;background:#f48fb1;color:white;font-size:28px;line-height:50px;margin:3px;border-radius:8px}
  .bouquet{font-size:90px}
  .pill{background:white;padding:10px 15px;border-radius:20px;display:inline-block;margin:8px;box-shadow:0 2px 8px #0001}
</style>
</head>
<body>

<!-- SCREEN 0 : PASSCODE -->
<div id="s0" class="screen active">
  <h1>🔒 ENTER PASSCODE</h1>
  <div><span class="code-box" id="c0">_</span><span class="code-box" id="c1">_</span><span class="code-box" id="c2">_</span><span class="code-box" id="c3">_</span></div>
  <p>Something special is waiting for you</p>
  <div class="keypad">
    <button onclick="press('1')">1</button><button onclick="press('2')">2</button><button onclick="press('3')">3</button><br>
    <button onclick="press('4')">4</button><button onclick="press('5')">5</button><button onclick="press('6')">6</button><br>
    <button onclick="press('7')">7</button><button onclick="press('8')">8</button><button onclick="press('9')">9</button><br>
    <button onclick="press('0')">0</button><button onclick="clearCode()">X</button>
  </div>
  <p style="font-size:12px;color:#888">Hint Passcode: 0211</p>
</div>

<!-- SCREEN 1 : HAPPY BIRTHDAY -->
<div id="s1" class="screen">
  <h1>Happy Birthday,<br>Vinnu...my Painkiller</h1>
  <div style="font-size:80px">🧸🎂🐼</div>
  <p>Are you excited for what's next?</p>
  <button class="btn yes" onclick="next(2)">Yes</button>
  <button class="btn no" id="noBtn" onmouseover="runAway()" onclick="runAway()">No</button>
</div>

<!-- SCREEN 2 : BALLOONS -->
<div id="s2" class="screen">
  <h1>Pop all 4 balloons</h1>
  <p id="popped">0/4 POPPED</p>
  <div id="balloons">
    <span class="balloon" onclick="pop(this,'You')">🎈</span>
    <span class="balloon" onclick="pop(this,'are')">🎈</span>
    <span class="balloon" onclick="pop(this,'so')">🎈</span>
    <span class="balloon" onclick="pop(this,'special')">🎈</span>
  </div>
  <h2 id="balloonMsg"></h2>
  <button class="btn yes" id="toCake" style="display:none" onclick="next(3)">Next ➜</button>
</div>

<!-- SCREEN 3 : CANDLE -->
<div id="s3" class="screen">
  <h1>Blow the candle</h1>
  <div class="cake" id="cake" onclick="blow()">🎂<br>🕯️</div>
  <p>🎤 Tap the cake to blow / Blow into the mic</p>
  <h2 id="wish" style="display:none">Close your eyes<br>& make a wish ✨</h2>
  <button class="btn yes" id="toBouquet" style="display:none" onclick="next(4)">Next ➜</button>
</div>

<!-- SCREEN 4 : BOUQUET -->
<div id="s4" class="screen">
  <h1>Your Rose Bouquet 🌹</h1>
  <div class="bouquet">💐</div>
  <div><span class="pill">Forever yours 🤍</span><span class="pill">You make my world beautiful</span></div>
  <div><span class="pill">You are my sunshine ☀️</span><span class="pill">Happy Birthday, Vinnu...my Painkiller 💖</span></div>
  <div><span class="pill">I'm lucky to have you</span><span class="pill">My favorite person 💖</span></div>
  <br><button class="btn yes" onclick="next(5)">Next ➜</button>
</div>

<!-- SCREEN 5 : LETTER -->
<div id="s5" class="screen">
  <h1>A Message From My Heart ❤️</h1>
  <div class="envelope" id="env" onclick="openLetter()">✉️<br><small>Tap to open</small></div>
  <div class="letter" id="letter" style="display:none"></div>
  <br><button class="btn yes" id="toGift" style="display:none" onclick="next(6)">One Last Thing ➜</button>
</div>

<!-- SCREEN 6 : GIFT -->
<div id="s6" class="screen">
  <h1>One Last Thing...</h1>
  <p>Tap the gift</p>
  <div class="gift" onclick="openGift()">🎁</div>
  <h2 id="finalMsg" style="display:none">Lots of love for you ❤️<br>Once again, Happy Birthday Vinnu...my Painkiller!</h2>
  <div id="finalImg" style="display:none;font-size:70px">🐰🧸 HBD 🎂</div>
</div>

<script>
let code="";
function press(n){ if(code.length<4){ code+=n; updateCode(); if(code.length==4){ if(code=="0211"){ next(1);} else{ alert("Wrong passcode! Try again"); code=""; updateCode(); } } } }
function clearCode(){ code=""; updateCode(); }
function updateCode(){ for(let i=0;i<4;i++){ document.getElementById("c"+i).innerText = code[i]||"_"; } }
function next(n){ document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active")); document.getElementById("s"+n).classList.add("active"); window.scrollTo(0,0); }
function runAway(){ let b=document.getElementById("noBtn"); b.style.left=Math.random()*70+"%"; b.style.top=(Math.random()*60+30)+"%"; }
let popped=0, words=[];
function pop(el,word){ el.style.visibility="hidden"; popped++; words.push(word); document.getElementById("popped").innerText=popped+"/4 POPPED"; if(popped==4){ document.getElementById("balloonMsg").innerText="You are so special!"; document.getElementById("toCake").style.display="inline-block"; } }
function blow(){ document.getElementById("cake").innerHTML="🎂<br>💨"; document.getElementById("wish").style.display="block"; document.getElementById("toBouquet").style.display="inline-block"; document.body.style.background="#5d4037"; setTimeout(()=>{document.body.style.background="#ffe6ee"},2000); }
let letterText = `Dear Vinnu...my Painkiller,

Happy Birthday to someone truly special! 🎂

You are My Rock, Sweet Soul, Super Loyal and I'm so grateful to have you in my life.

You bring so much warmth and sweetness into my life. Every moment with you is precious.

On your special day, I wish you all the happiness, love, and joy that you deserve. May this year bring you countless beautiful moments and wonderful memories.

Here's to celebrating you today and always! 🎉

With love and best wishes,
Your Special Someone 💖`;
let li=0;
function openLetter(){ document.getElementById("env").style.display="none"; let l=document.getElementById("letter"); l.style.display="block"; let iv=setInterval(()=>{ l.innerText=letterText.slice(0,li++); if(li>letterText.length){ clearInterval(iv); document.getElementById("toGift").style.display="inline-block"; } },20); }
function openGift(){ document.getElementById("finalMsg").style.display="block"; document.getElementById("finalImg").style.display="block"; }
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)