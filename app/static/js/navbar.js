const moreBtn = document.getElementById("more-btn");
const moreMenu = document.getElementById("more-menu");

moreBtn.addEventListener("click", function (e) {
    e.stopPropagation();
    moreMenu.classList.toggle("show");
});

document.addEventListener("click", function () {
    moreMenu.classList.remove("show");
});