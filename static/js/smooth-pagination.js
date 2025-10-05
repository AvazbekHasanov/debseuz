/*
* When user clicks pagination link, this script scrolls back to the same position,
* so that navigation is not that annoying*/

// Listen for a click event on pagination links
document.querySelectorAll('.page-link').forEach(item => {
    item.addEventListener('click', event => {
        // Store the scroll position in sessionStorage (or localStorage)
        const scrollY = window.scrollY;
        sessionStorage.setItem('scrollPos', scrollY.toString());
    });
});

// Upon page load, check if scroll position is stored in sessionStorage
window.onload = function () {
    if (sessionStorage.getItem('scrollPos')) {
        // Scroll to the stored position
        const storedScrollPos = parseInt(sessionStorage.getItem('scrollPos'));
        window.scrollTo({
            top: sessionStorage.getItem('scrollPos'),
            left: 0,
            behavior: 'auto' // This makes the scroll instant
        });
        // Remove the stored scroll position
        sessionStorage.removeItem('scrollPos');
    }
};