// Swaps a thumbnail for the YouTube player when it is pressed.
// Nothing but the thumbnail is loaded from YouTube before that.
for (const link of document.querySelectorAll('.video')) {
  link.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    const player = document.createElement('iframe');
    player.src = 'https://www.youtube-nocookie.com/embed/' + link.dataset.id + '?autoplay=1&rel=0';
    player.title = link.getAttribute('aria-label');
    player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    player.allowFullscreen = true;
    player.referrerPolicy = 'strict-origin-when-cross-origin';
    link.replaceWith(player);
    player.focus();
  });
}
