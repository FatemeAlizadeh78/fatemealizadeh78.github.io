/* Native disclosures remain usable without JavaScript. Hover previews methods;
   selecting the heading pins them open for reading on any input device. */
for (const disclosure of document.querySelectorAll('[data-research-disclosure]')) {
  const summary = disclosure.querySelector('summary');
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)');
  let pinned = false;
  const closePreview = () => {
    if (!pinned && !disclosure.contains(document.activeElement)) disclosure.open = false;
  };
  disclosure.addEventListener('mouseenter', () => {
    if (finePointer.matches) disclosure.open = true;
  });
  disclosure.addEventListener('mouseleave', closePreview);
  disclosure.addEventListener('focusin', () => { disclosure.open = true; });
  disclosure.addEventListener('focusout', event => {
    if (!pinned && !disclosure.contains(event.relatedTarget)) disclosure.open = false;
  });
  const revealLinkedProject = () => {
    const target = document.getElementById(location.hash.slice(1));
    if (!target || target === disclosure || !disclosure.contains(target)) return;
    pinned = true;
    disclosure.open = true;
    requestAnimationFrame(() => target.scrollIntoView({ block: 'start' }));
  };
  addEventListener('hashchange', revealLinkedProject);
  revealLinkedProject();
  summary.addEventListener('click', event => {
    event.preventDefault();
    pinned = !pinned;
    disclosure.open = pinned;
  });
  disclosure.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    event.preventDefault();
    pinned = false;
    summary.focus();
    disclosure.open = false;
  });
}
