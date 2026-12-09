
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Christmas Wonderland 🎄</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    color: white;
    text-align: center;
    background: linear-gradient(#071b26, #123d35, #071b26);
    min-height: 100vh;
}

header {
    padding: 25px;
    background: #a00020;
    font-size: 25px;
    font-weight: bold;
    letter-spacing: 2px;
}

.hero {
    padding: 90px 20px;
}

.hero h1 {
    font-size: 55px;
    color: #ffd700;
    margin-bottom: 20px;
}

.hero p {
    font-size: 20px;
    margin-bottom: 30px;
}

button {
    background: #d90032;
    color: white;
    border: none;
    padding: 15px 30px;
    border-radius: 30px;
    font-size: 18px;
    cursor: pointer;
}

button:hover {
    background: #ffbd00;
    color: black;
}

.decorations {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 25px;
    padding: 30px;
}

.card {
    background: rgba(255,255,255,0.12);
    padding: 30px;
    border-radius: 20px;
    width: 220px;
    box-shadow: 0 0 15px rgba(255,255,255,0.15);
}

.card span {
    font-size: 55px;
}

.card h2 {
    color: #ffd700;
    margin: 15px;
}

footer {
    padding: 30px;
    margin-top: 40px;
    background: #a00020;
}

#message {
    font-size: 23px;
    color: #ffd700;
    margin-top: 25px;
}

.snow {
    font-size: 25px;
    margin: 15px;
}
</style>
</head>

<body>

<header>
🎄 CHRISTMAS WONDERLAND 🎄
</header>

<section class="hero">
    <div class="snow">❄️ ✨ ❄️ ✨ ❄️</div>

    <h1>Merry Christmas!</h1>

    <p>Welcome to a magical world of Christmas joy!</p>

    <button onclick="showMessage()">
        Open Christmas Magic ✨
    </button>

    <div id="message"></div>
</section>

<section class="decorations">

    <div class="card">
        <span>🎅</span>
        <h2>Santa Claus</h2>
        <p>Bringing happiness and wonderful gifts!</p>
    </div>

    <div class="card">
        <span>🎄</span>
        <h2>Christmas Tree</h2>
        <p>Lighting up the Christmas season!</p>
    </div>

    <div class="card">
        <span>🎁</span>
        <h2>Gift Time</h2>
        <p>Sharing love, kindness and surprises!</p>
    </div>

    <div class="card">
        <span>⛄</span>
        <h2>Snowman</h2>
        <p>Enjoying the wonderful winter magic!</p>
    </div>

</section>

<footer>
    <h2>❤️ Merry Christmas & Happy New Year! ❤️</h2>
    <p>Made with love | Christmas Wonderland 2026</p>
</footer>

<script>
function showMessage() {
    document.getElementById("message").innerHTML =
    "🎅 Ho Ho Ho! May your Christmas be magical! 🎄";
}
</script>

</body>
</html>

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Winter Wonderland | Christmas 2026</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: 'Segoe UI', Arial, sans-serif;
    background: #06172c;
    color: white;
    overflow-x: hidden;
}

/* SNOW CANVAS */

#snow {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 10;
}

/* NAVIGATION */

nav {
    position: relative;
    z-index: 20;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 22px 8%;
    background: rgba(4, 20, 42, .85);
    border-bottom: 1px solid rgba(255,255,255,.15);
}

.logo {
    font-size: 23px;
    font-weight: bold;
    color: #9beaff;
    letter-spacing: 2px;
}

nav a {
    color: white;
    text-decoration: none;
    margin-left: 22px;
    transition: .3s;
}

nav a:hover {
    color: #8be7ff;
}

/* HERO */

.hero {
    min-height: 660px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 70px 20px;
    background:
    linear-gradient(rgba(3,16,36,.45), rgba(3,16,36,.85)),
    url('https://images.unsplash.com/photo-1418985991508-e47386d96a71?w=1800')
    center/cover;
}

.hero h1 {
    font-size: clamp(42px, 8vw, 85px);
    color: #e8faff;
    text-shadow: 0 0 20px #7bdfff, 0 0 45px #238bd0;
    animation: glow 3s infinite alternate;
}

.hero p {
    font-size: 21px;
    margin: 20px 0 30px;
    color: #e0f5ff;
}

@keyframes glow {
    from { text-shadow: 0 0 15px #72dfff; }
    to { text-shadow: 0 0 35px #72dfff, 0 0 65px #247fff; }
}

.btn {
    display: inline-block;
    background: linear-gradient(135deg, #62d8ff, #2675d9);
    border: none;
    border-radius: 30px;
    padding: 15px 30px;
    color: #06172c;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
    text-decoration: none;
    transition: .3s;
}

.btn:hover {
    transform: scale(1.07);
    box-shadow: 0 0 25px #67dfff;
}

/* SECTION */

section {
    padding: 80px 8%;
}

.section-title {
    text-align: center;
    font-size: 38px;
    color: #a6eaff;
    margin-bottom: 45px;
}

/* COUNTDOWN */

.countdown-section {
    text-align: center;
    background: linear-gradient(180deg, #0b2748, #071b33);
}

.countdown {
    display: flex;
    justify-content: center;
    gap: 18px;
    flex-wrap: wrap;
}

.time-box {
    width: 120px;
    padding: 22px 10px;
    background: rgba(125,213,255,.12);
    border: 1px solid #65cfff;
    border-radius: 15px;
    box-shadow: 0 0 20px rgba(79,190,255,.2);
}

.time-box h2 {
    font-size: 36px;
    color: #7ce3ff;
}

.time-box p {
    margin-top: 8px;
    color: #d5efff;
}

#countdown-message {
    margin-top: 30px;
    font-size: 22px;
    color: #ffe7a0;
}

/* CHRISTMAS TREE */

.tree-section {
    text-align: center;
    background: #071b33;
}

.tree {
    position: relative;
    font-size: 190px;
    line-height: 1.2;
    display: inline-block;
    animation: treeGlow 2s infinite alternate;
    filter: drop-shadow(0 0 20px #3eabff);
}

@keyframes treeGlow {
    from { filter: drop-shadow(0 0 10px #3eabff); }
    to { filter: drop-shadow(0 0 35px #ffe49b); }
}

.tree-text {
    color: #d6f2ff;
    margin-top: 15px;
    font-size: 18px;
}

/* MUSIC */

.music-section {
    text-align: center;
    background: linear-gradient(180deg, #071b33, #102c4b);
}

.music-section p {
    margin-bottom: 25px;
    color: #d9edff;
}

/* GALLERY */

.gallery-section {
    background: #06172c;
}

.gallery {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 25px;
}

.gallery img {
    width: 100%;
    height: 260px;
    object-fit: cover;
    border-radius: 18px;
    border: 2px solid rgba(133,215,255,.4);
    transition: .4s;
}

.gallery img:hover {
    transform: scale(1.04);
    box-shadow: 0 0 25px #49bfff;
}

/* SANTA */

.santa-section {
    background: linear-gradient(180deg, #102c4b, #06172c);
    text-align: center;
    overflow: hidden;
    padding: 65px 0;
}

.sky {
    position: relative;
    height: 150px;
}

.santa {
    position: absolute;
    font-size: 65px;
    white-space: nowrap;
    animation: fly 12s linear infinite;
}

@keyframes fly {
    from { left: -250px; }
    to { left: 110%; }
}

/* FOOTER */

footer {
    background: #030d1c;
    text-align: center;
    padding: 40px 20px;
    color: #a8cde5;
}

footer h2 {
    color: #8fe5ff;
    margin-bottom: 15px;
}

@media(max-width: 650px) {
    nav {
        flex-direction: column;
        gap: 15px;
    }

    nav a {
        margin: 0 7px;
        font-size: 13px;
    }

    .hero {
        min-height: 540px;
    }

    .section-title {
        font-size: 30px;
    }

    .tree {
        font-size: 145px;
    }
}
</style>
</head>

<body>

<canvas id="snow"></canvas>

<!-- NAVIGATION -->

<nav>
    <div class="logo">❄ WINTER WONDERLAND</div>

    <div>
        <a href="#home">Home</a>
        <a href="#countdown">Countdown</a>
        <a href="#gallery">Gallery</a>
        <a href="#music">Music</a>
    </div>
</nav>

<!-- HERO -->

<div class="hero" id="home">

    <h1>Merry Christmas!</h1>

    <p>✨ Welcome to a magical Winter Wonderland ✨</p>

    <a href="#countdown" class="btn">
        Discover Christmas ❄
    </a>

</div>

<!-- COUNTDOWN -->

<section class="countdown-section" id="countdown">

    <h2 class="section-title">
        🎄 Christmas Countdown 🎄
    </h2>

    <div class="countdown">

        <div class="time-box">
            <h2 id="days">00</h2>
            <p>Days</p>
        </div>

        <div class="time-box">
            <h2 id="hours">00</h2>
            <p>Hours</p>
        </div>

        <div class="time-box">
            <h2 id="minutes">00</h2>
            <p>Minutes</p>
        </div>

        <div class="time-box">
            <h2 id="seconds">00</h2>
            <p>Seconds</p>
        </div>

    </div>

    <div id="countdown-message">
        ❄ Counting down to Christmas 2026! ❄
    </div>

</section>

<!-- TREE -->

<section class="tree-section">

    <h2 class="section-title">
        🎄 Our Magical Christmas Tree
    </h2>

    <div class="tree">🎄</div>

    <p class="tree-text">
        May your Christmas shine as brightly as the stars!
        ✨
    </p>

</section>

<!-- MUSIC -->

<section class="music-section" id="music">

    <h2 class="section-title">
        🎵 Christmas Music
    </h2>

    <p>
        Enjoy an original little Christmas melody
        made with musical notes!
    </p>

    <button class="btn" id="musicButton" onclick="toggleMusic()">
        ▶ Play Christmas Music
    </button>

</section>

<!-- SANTA -->

<section class="santa-section">

    <h2 class="section-title">
        🎅 Santa Is Coming!
    </h2>

    <div class="sky">
        <div class="santa">🎅🛷🦌</div>
    </div>

    <p>Look up! Santa is flying across the winter sky!</p>

</section>

<!-- GALLERY -->

<section class="gallery-section" id="gallery">

    <h2 class="section-title">
        📸 Christmas Photo Gallery
    </h2>

    <div class="gallery">

        <img src="https://images.unsplash.com/photo-1543589077-47d81606c1bf?w=700"
             alt="Christmas decorations">

        <img src="https://images.unsplash.com/photo-1512389142860-9c449e58a543?w=700"
             alt="Christmas tree">

        <img src="https://images.unsplash.com/photo-1513297887119-d46091b24bfa?w=700"
             alt="Christmas presents">

        <img src="https://images.unsplash.com/photo-1482517967863-00e15c9b44be?w=700"
             alt="Winter Christmas scene">

        <img src="https://images.unsplash.com/photo-1451772741724-d20990422508?w=700"
             alt="Snowy winter">

        <img src="https://images.unsplash.com/photo-1545608444-f045a6db6133?w=700"
             alt="Christmas lights">

    </div>

</section>

<!-- FOOTER -->

<footer>

    <h2>❄ Merry Christmas & Happy New Year! ❄</h2>

    <p>
        Made with ❤️ and Christmas Magic
    </p>

    <p style="margin-top:15px;">
        © 2026 Winter Wonderland
    </p>

</footer>

<script>

/* CHRISTMAS COUNTDOWN */

function updateCountdown() {

    const christmas = new Date("December 25, 2026 00:00:00").getTime();

    const now = new Date().getTime();

    const distance = christmas - now;

    if (distance <= 0) {
        document.getElementById("countdown-message").innerHTML =
        "🎄 Merry Christmas! Enjoy the magic! 🎅";

        ["days","hours","minutes","seconds"].forEach(id => {
            document.getElementById(id).textContent = "00";
        });

        return;
    }

    const days = Math.floor(distance / (1000 * 60 * 60 * 24));
    const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((distance % (1000 * 60)) / 1000);

    document.getElementById("days").textContent = days;
    document.getElementById("hours").textContent = hours;
    document.getElementById("minutes").textContent = minutes;
    document.getElementById("seconds").textContent = seconds;
}

updateCountdown();
setInterval(updateCountdown, 1000);


/* FALLING SNOW */

const canvas = document.getElementById("snow");
const ctx = canvas.getContext("2d");

let width, height;
let flakes = [];

function resizeCanvas() {
    width = canvas.width = window.innerWidth;
    height = canvas.height = window.innerHeight;
}

window.addEventListener("resize", resizeCanvas);
resizeCanvas();

for (let i = 0; i < 120; i++) {
    flakes.push({
        x: Math.random() * width,
        y: Math.random() * height,
        radius: Math.random() * 3 + 1,
        speed: Math.random() * 2 + 0.5,
        wind: Math.random() * 1 - 0.5
    });
}

function snowAnimation() {

    ctx.clearRect(0, 0, width, height);

    ctx.fillStyle = "white";
    ctx.shadowBlur = 8;
    ctx.shadowColor = "#a7eaff";

    flakes.forEach(flake => {

        ctx.beginPath();

        ctx.arc(
            flake.x,
            flake.y,
            flake.radius,
            0,
            Math.PI * 2
        );

        ctx.fill();

        flake.y += flake.speed;
        flake.x += flake.wind;

        if (flake.y > height) {
            flake.y = -10;
            flake.x = Math.random() * width;
        }

        if (flake.x > width) flake.x = 0;
        if (flake.x < 0) flake.x = width;

    });

    ctx.shadowBlur = 0;

    requestAnimationFrame(snowAnimation);
}

snowAnimation();


/* ORIGINAL CHRISTMAS MUSIC */

let audioContext;
let musicTimer;
let musicPlaying = false;
let noteIndex = 0;

const melody = [
    523.25, 659.25, 783.99, 659.25,
    587.33, 698.46, 880, 698.46,
    523.25, 659.25, 783.99, 1046.5,
    880, 783.99, 659.25, 523.25
];

function playNote(frequency) {

    if (!audioContext) return;

    const oscillator = audioContext.createOscillator();
    const gain = audioContext.createGain();

    oscillator.type = "sine";
    oscillator.frequency.value = frequency;

    gain.gain.setValueAtTime(0.0001, audioContext.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.12, audioContext.currentTime + 0.03);
    gain.gain.exponentialRampToValueAtTime(0.0001, audioContext.currentTime + 0.5);

    oscillator.connect(gain);
    gain.connect(audioContext.destination);

    oscillator.start();
    oscillator.stop(audioContext.currentTime + 0.55);
}

function toggleMusic() {

    const button = document.getElementById("musicButton");

    if (!musicPlaying) {

        audioContext = audioContext || new (
            window.AudioContext || window.webkitAudioContext
        )();

        audioContext.resume();

        musicPlaying = true;

        button.innerHTML = "⏸ Pause Music";

        musicTimer = setInterval(() => {

            playNote(melody[noteIndex]);

            noteIndex = (noteIndex + 1) % melody.length;

        }, 400);

        playNote(melody[noteIndex]);
        noteIndex = (noteIndex + 1) % melody.length;

    } else {

        clearInterval(musicTimer);
        musicPlaying = false;

        button.innerHTML = "▶ Play Christmas Music";
    }
}

</script>

</body>
</html>

<!-- CHRISTMAS MUSIC -->

<section class="music-section" id="music">

    <h2 class="section-title">
        🎵 Midnight Wishes 🎵
    </h2>

    <p>
        Let the magic of Christmas fill the air! ❄️
    </p>

    <audio id="christmasSong"
           src="Midnight_Wishes.mp3"
           autoplay
           loop
           preload="auto">
    </audio>

    <button class="btn" id="musicButton"
            onclick="toggleMusic()">
        ▶ Play Midnight Wishes
    </button>

    <p id="musicStatus" style="margin-top:20px;">
        🎄 Christmas music is ready!
    </p>

</section>

/* MIDNIGHT WISHES MUSIC */

const song = document.getElementById("christmasSong");
const musicButton = document.getElementById("musicButton");
const musicStatus = document.getElementById("musicStatus");

async function startMusic() {
    try {
        await song.play();

        musicButton.innerHTML = "⏸ Pause Music";
        musicStatus.innerHTML = "🎵 Now Playing: Midnight Wishes ❤️";

    } catch (error) {
        musicButton.innerHTML = "▶ Play Midnight Wishes";
        musicStatus.innerHTML =
            "✨ Click the button to start Christmas music!";
    }
}

function toggleMusic() {

    if (song.paused) {
        startMusic();
    } else {
        song.pause();
        musicButton.innerHTML = "▶ Play Midnight Wishes";
        musicStatus.innerHTML = "⏸ Music paused";
    }
}

// Try playing when the website opens
window.addEventListener("load", startMusic);
<img src="logo.png" alt="Winter Wonderland Logo"
     style="width:180px; height:auto;"><img src="logo.png" alt="Winter Wonderland Logo"
     style="width:180px; height:auto;">
