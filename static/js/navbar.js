import getCookie from "./getCookie.js";
import timeSinceCreation from "./timeSinceCreation.js";

window.addEventListener('scroll', function () {
    const logo = document.getElementById('logo');

    if (window.scrollY > 50) { // logo will shrink after 50px of scrolling
        logo.classList.add('shrink');
    } else {
        logo.classList.remove('shrink');
    }
});
document.addEventListener("DOMContentLoaded", function () {
    const searchForm = document.getElementById("search-form");
    const searchButton = document.getElementById("search-button");
    const searchResults = document.querySelector(".list-group");

    searchButton.addEventListener("click", function (e) {
        e.preventDefault();

        const formData = new FormData(searchForm); // Create FormData object
        const path = window.location.href;
        const pathSplit = path.split('/')
        let selectedLanguage = 'en';

        if (pathSplit.includes('uz')) {
            selectedLanguage = 'uz';
        } else if (pathSplit.includes('en')) {
            selectedLanguage = 'en';
        }
        fetch("/" + selectedLanguage + "/search/", {
            method: "post",
            headers: {
                'X-CSRFToken': getCookie('csrftoken')
            },
            // Pass the FormData object as the body of the request
            body: formData,
        })
            .then((response) => response.json())
            .then((data) => {
                searchResults.innerHTML = "";
                if (data.results) {
                    data.results.forEach((item) => {
                        const listItem = document.createElement("a");
                        listItem.classList.add(
                            "list-group-item",
                            "list-group-item-action"
                        );
                        listItem.href = `/${selectedLanguage}/${item.url}/${item.id}/`;

                        const itemContent = `
                            <div class="d-flex w-100 justify-content-between">
                                <h5 class="mb-1">${item.title}</h5>
                                <small>${timeSinceCreation(item.createdAt)}</small>
                            </div>
                            <p class="mb-1">${item.description}</p>
                            <small>${item.createdAtFormatted}</small>
                        `;

                        listItem.innerHTML = itemContent;
                        searchResults.appendChild(listItem);
                    });
                } else {
                    const noResultsItem = document.createElement("a");
                    noResultsItem.classList.add(
                        "list-group-item",
                        "list-group-item-action"
                    );
                    noResultsItem.textContent = "No results found.";
                    searchResults.appendChild(noResultsItem);
                }
            })
            .catch((error) => {
                console.error("Error:", error);
            });
    });
});

