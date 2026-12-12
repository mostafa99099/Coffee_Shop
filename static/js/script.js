const shareButton = document.getElementById("share-button");

if (shareButton) {

    shareButton.addEventListener("click", function () {

        const productUrl = shareButton.dataset.productUrl;

        navigator.clipboard.writeText(productUrl)
            .then(() => {
                alert("لینک محصول کپی شد!");
            })
            .catch(() => {
                alert("کپی لینک انجام نشد!");
            });

    });

}