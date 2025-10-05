let iframes = document.querySelectorAll(".editor iframe"); // Selects all iframes that are inside elements with the .article-body class

for (let i = 0; i < iframes.length; i++) { // Loop through all iframes
    let iframe = iframes[i];
    let wrapper = document.createElement('div'); // Create a new div wrapper

    wrapper.className = 'iframe-container'; // Add .iframe-container class to newly created div
    iframe.parentNode.insertBefore(wrapper, iframe); // Insert div before iframe
    iframe.sandbox = 'allow-same-origin allow-scripts allow-popups allow-popups allow-forms';
    wrapper.appendChild(iframe); // Move iframe into this div
}