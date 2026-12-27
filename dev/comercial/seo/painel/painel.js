(() => {
  const menu = document.getElementById('seo-menu');
  const nav = document.getElementById('seo-nav');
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
})();(() => {
  const input=document.getElementById('seo-file');
  if(!input)return;
  /* SEO3_ENGINE */
  const summary=document.getElementById('seo-result');
  const output=document.getElementById('seo-lines');
  const save=document.getElementById('seo-save');
  const field=save.querySelector('[name=bits]');
  let counter=0;
  input.addEventListener('change',async()=>{
    const id=++counter;
    field.value='';save.hidden=true;output.replaceChildren();summary.textContent='';
    const file=input.files[0];
    if(!file)return;
    try{
      if(!/\.html?$/i.test(file.name)||!file.size||file.size>524288)throw Error();
      const text=new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer());
      if(id!==counter)return;
      const bits=seoEngineDev(text);
      summary.textContent=bits.filter(Boolean).length+' de 7 sinais conferidos. A indexação depende dos buscadores.';
      bits.forEach((ok,i)=>{
        const p=document.createElement('p');
        const [name,tip]=scanText[i];
        p.textContent=name+' · '+(ok?'Conferido':'Revisar. '+tip);
        output.append(p);
      });
      field.value=bits.map(Number).join('');save.hidden=false;
    }catch{
      if(id===counter)summary.textContent='Escolha um HTML completo e válido de até 512 KB, salvo em UTF-8.';
    }
  });
})();
