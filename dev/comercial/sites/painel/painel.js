(() => {
  const menu = document.getElementById('sites-menu');
  const nav = document.getElementById('sites-nav');
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (nav.classList.contains('open')) { menu.click(); menu.focus(); }
    document.querySelector('.switch').open = false;
  });
  document.addEventListener('click', e => {
    if (!e.target.closest('.switch')) document.querySelector('.switch').open = false;
    const button = e.target.closest('button.file');
    if (!button) return;
    const bytes = Uint8Array.from(atob(button.dataset.file), char => char.charCodeAt(0));
    download(button.dataset.name, button.dataset.type, bytes);
  });
  const el=id=>document.getElementById(id);
  const width=el('mobile-view');
  width?.addEventListener('click',()=>{
    const compact=el('site-sample').classList.toggle('compact');
    width.textContent=compact?'Ver no computador':'Ver no celular';
    width.setAttribute('aria-pressed',String(compact));
  });
  el('sites-filter')?.addEventListener('input',event=>{
    const str=value=>value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
    const all=[...document.querySelectorAll('.project')];
    for(const item of all)item.hidden=!str(item.textContent).includes(str(event.target.value));
    el('sites-none').hidden=all.some(item=>!item.hidden);
  });
  const kind=document.querySelector('select[name=kind]');
  if(kind){
    const describe=()=>{el('kind-guide').textContent={
      'Onepage':'Uma página contínua com apresentação, serviços e contato.',
      'Landing page':'Uma oferta de campanha, com botão e proposta de formulário.',
      'Site completo':'Uma página inicial e páginas internas com menu próprio.'
    }[kind.value];};
    kind.addEventListener('change',describe);describe();
  }
  if(el('meta-title')){
    const field=name=>document.querySelector('[name="'+name+'"]');
    const refresh=()=>{
      const title=field('meta').value, copy=field('description').value;
      el('meta-title').textContent=title||'Seu título';
      el('meta-copy').textContent=copy||'Resumo da oferta';
      const term=field('term').value.trim().toLowerCase();
      const msg=term&&!title.toLowerCase().includes(term)?' Considere incluir a busca no título.':'';
      el('meta-check').textContent='Título com '+title.length+' caracteres. Descrição com '+copy.length+'.'+msg;
    };
    ['term','meta','description'].forEach(name=>field(name).addEventListener('input',refresh));refresh();
  }
})();
