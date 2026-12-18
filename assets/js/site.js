// Marks the current page in the nav.
const here=location.pathname.split('/').pop()||'index.html';
document.querySelectorAll('header nav a').forEach(a=>{if(a.getAttribute('href')===here)a.setAttribute('aria-current','page')});
// Section list beside the column on wide screens, with the current section highlighted.
{
  const heads=[...document.querySelectorAll('section[id] h2')];
  if(heads.length>2 && !document.querySelector('.hero-band')){
    const side=document.createElement('aside');side.className='side';
    side.innerHTML='<p>On this page</p>';
    const links=heads.map(h=>{const a=document.createElement('a');a.href='#'+h.closest('section').id;a.textContent=h.textContent;side.appendChild(a);return a;});
    document.body.appendChild(side);
    const mark=()=>{let k=0;heads.forEach((h,i)=>{if(h.getBoundingClientRect().top<140)k=i;});links.forEach((a,i)=>a.classList.toggle('here',i===k));};
    addEventListener('scroll',mark,{passive:true});mark();
  }
}
