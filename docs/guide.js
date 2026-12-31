// Without JavaScript, the photo links still open the original files.
const gallery = document.querySelector('.gallery');
const photo = gallery.querySelector('img');
const controls = gallery.querySelector('.arrows');
const photos = [photo, ...document.querySelectorAll('#assembly-photos img')]
  .map(({src, alt}) => ({src, alt}));
const titles = ['The finished frame', 'Hand-cut mat', 'Board and battery'];
let current = 0;

function showPhoto(step) {
  current = (current + step + photos.length) % photos.length;
  const {src, alt} = photos[current];
  photo.src = src;
  photo.alt = alt;
  photo.classList.toggle('full', current !== 0);
  gallery.querySelector('a').href = src;
  gallery.querySelector('b').textContent = '0' + (current + 1) + ' / 03';
  gallery.querySelector('b + span').textContent = titles[current];
}
controls.firstElementChild.onclick = () => showPhoto(-1);
controls.lastElementChild.onclick = () => showPhoto(1);
controls.hidden = false;

if (window.HTMLDialogElement) {
  const viewer = document.createElement('dialog');
  const close = document.createElement('button');
  const area = document.createElement('div');
  area.className = 'enlargement';
  const large = new Image();
  area.append(large);
  close.textContent = 'Close ×';
  viewer.append(close, area);
  document.body.append(viewer);
  close.onclick = () => viewer.close();
  viewer.onclick = event => { if (event.target === viewer) viewer.close(); };
  for (const link of document.querySelectorAll('.zoom')) {
    link.onclick = event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      area.classList.toggle('diagram-view', !!link.closest('.diagram'));
      large.src = link.href;
      large.alt = link.querySelector('img').alt;
      viewer.setAttribute('aria-label', large.alt);
      viewer.showModal();
      area.scrollLeft = 0;
    };
  }
}

if (navigator.clipboard) {
  for (const block of document.querySelectorAll('pre')) {
    const box = document.createElement('div');
    const copy = document.createElement('button');
    box.className = 'commands';
    copy.textContent = 'Copy';
    copy.setAttribute('aria-live', 'polite');
    block.before(box);
    box.append(block, copy);
    copy.onclick = async () => {
      try {
        await navigator.clipboard.writeText(block.textContent);
        copy.textContent = 'Copied';
      } catch {
        window.getSelection().selectAllChildren(block);
        copy.textContent = 'Copy manually';
      }
      setTimeout(() => { copy.textContent = 'Copy'; }, 2200);
    };
  }
}

const links = [...document.querySelectorAll('#contents a')];
const sections = links.map(link => document.querySelector(link.hash));
let active;
function markSection() {
  const bottom = window.innerHeight + window.scrollY >= document.body.scrollHeight - 2;
  const index = bottom ? sections.length - 1 :
    sections.reduce((last, section, i) => section.getBoundingClientRect().top < 110 ? i : last, 0);
  if (active === links[index]) return;
  active?.removeAttribute('aria-current');
  active = links[index];
  active.setAttribute('aria-current', 'location');
}
markSection();
window.addEventListener('scroll', markSection, {passive: true});
window.addEventListener('resize', markSection);
