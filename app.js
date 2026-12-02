const audio = document.getElementById("audio");
const btn = document.getElementById("btn");
const seek = document.getElementById("seek");

function playAudio() {
    if (audio.paused) {
        audio.play();
        btn.textContent = "Ⅱ";
    } else {
        audio.pause();
        btn.textContent = "▶";
    }
}

audio.addEventListener("timeupdate", () => {
    seek.value = (audio.currentTime / audio.duration) * 100 || 0;
});

seek.addEventListener("input", () => {
    audio.currentTime = (seek.value / 100) * audio.duration;
});

audio.addEventListener("ended", () => {
    btn.textContent = "▶";
    seek.value = 0;
});