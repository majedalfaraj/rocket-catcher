// Marks the current page in the nav.
const here=location.pathname.split('/').pop()||'index.html';
document.querySelectorAll('.site-hd nav a').forEach(a=>{if(a.getAttribute('href')===here)a.setAttribute('aria-current','page')});
