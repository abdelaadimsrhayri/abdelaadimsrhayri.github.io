// Shows only the publications in the chosen research area.
{
  const bar = document.querySelector('.filter');
  const buttons = [...bar.querySelectorAll('button')];
  const show = area => {
    if (!buttons.some(b => b.dataset.f === area)) area = '';
    for (const b of buttons) b.setAttribute('aria-pressed', b.dataset.f === area);
    for (const list of document.querySelectorAll('.works')) {
      let left = 0;
      for (const li of list.children) {
        li.hidden = area !== '' && li.dataset.area !== area;
        li.classList.toggle('first', !li.hidden && left === 0);
        if (!li.hidden) left++;
      }
      list.closest('section').hidden = left === 0;
    }
    const other = document.getElementById('textbooks');
    other.hidden = area !== '' && area !== 'other';
  };
  bar.hidden = false;
  bar.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    show(b.dataset.f);
    history.replaceState(null, '', b.dataset.f ? '?area=' + b.dataset.f : location.pathname);
  });
  show(new URLSearchParams(location.search).get('area') || '');
}
