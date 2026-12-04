let h1 = document.querySelector('.s');

function s() {

    html2canvas(document.body).then(canvas => {

        const link = document.createElement("a");

        link.download = `${h1.textContent}.png`;
        link.href = canvas.toDataURL("image/png");

        link.click();
    });

}