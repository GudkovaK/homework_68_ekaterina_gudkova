document.addEventListener("DOMContentLoaded", function() {
    document.querySelectorAll(".like-btn").forEach(function (btn) {
        btn.addEventListener("click", function (e) {
            e.preventDefault();
            e.stopPropagation();

            const url = btn.dataset.url;

            fetch (url, {
                method:'GET',
                headers:{ "X-Requested-With": "XMLHttpRequest"},

            })

                .then((response) => response.json())
                .then((data) => {
                    btn.textContent = data.liked ? "Unlike" : "Like";

                    const countSpan = document.querySelector(
                        '.likes-count[data-id="' + btn.dataset.id + '"][data-type="' + btn.dataset.type + '"]'
                    );
                    if (countSpan) {
                        countSpan.textContent = data.likes_count;
                    }
                })

                .catch((err) => console.error("Like error:", err));

        });
    });
});