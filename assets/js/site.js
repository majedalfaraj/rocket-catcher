// Marks the current page in the nav.
const here=location.pathname.split('/').pop()||'index.html';
document.querySelectorAll('header nav a').forEach(a=>{if(a.getAttribute('href')===here)a.setAttribute('aria-current','page')});
