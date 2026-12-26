(() => {
  'use strict';
  const page = document.querySelector('[data-performance]');
  const find = q => page.querySelector(q);
  const all = q => Array.from(page.querySelectorAll(q));
  const toggle = find('.pf-toggle');
  if (toggle) {
    const show = open => {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.firstElementChild.textContent = open ? '−' : '+';
    };
    toggle.onclick = () => show(toggle.getAttribute('aria-expanded') !== 'true');
    find('#pf-links').onclick = e => {
      if (e.target.closest('a')) show(false);
    };
    find('.pf-nav').onkeydown = e => {
      if (e.key === 'Escape') {show(false); toggle.focus();}
    };
  }
  const dialog = find('dialog');
  let opener;
  for (const button of all('[data-tip]')) {
    button.addEventListener('click', () => {
      opener = button;
      find('#pf-topic').textContent = button.dataset.topic;
      find('#pf-detail').textContent = button.dataset.tip;
      dialog.showModal();
    });
  }
  dialog.querySelector('button').onclick = () => dialog.close();
  dialog.onclose = () => opener?.focus({preventScroll:true});

  const replies = {
    yes: 'Aprovação simulada desta versão. Nenhum anúncio foi alterado.',
    no: 'Recusa simulada. A gestão contratada continua.',
    later: 'Decisão adiada no exemplo. Nenhuma alteração aplicada.',
    ask: 'Esclarecimento de exemplo. Nenhuma solicitação enviada.'
  };
  for (const button of all('[data-decide]')) {
    button.onclick = () => {
      const box = button.closest('.pf-case');
      for (const other of box.querySelectorAll('button')) {
        other.setAttribute('aria-pressed', String(button === other));
      }
      box.querySelector('.pf-explain').hidden = button.dataset.decide !== 'ask';
      box.querySelector('.pf-result').textContent = replies[button.dataset.decide];
    };
  }

  const format = new Intl.NumberFormat('pt-BR',{style:'currency',currency:'BRL'});
  const money = n => format.format(n / 100);
  function cents(input) {
    const raw = input.value.trim().replace(/^R\$\s*/i,'');
    // Ponto entre grupos de milhar, vírgula decimal ou ponto decimal sem agrupamento.
    const normalized = /^\d{1,3}(\.\d{3})+(,\d{1,2})?$/.test(raw) ? raw.replace(/\./g,'') : raw;
    if (!/^\d{1,10}([.,]\d{1,2})?$/.test(normalized)) return null;
    const [unit, fraction = ''] = normalized.split(/[.,]/);
    return Number(unit) * 100 + Number(fraction.padEnd(2,'0'));
  }
  const sim = find('#simulador');
  const {setup, rate} = sim.dataset;
  const channels = all('[data-pf-channel]').map(el => {
    const id = el.dataset.pfChannel;
    return {id, el, on:find('#'+id+'-on'), plan:find('#'+id+'-plan'), media:find('#'+id+'-budget'),
      needs:[...el.querySelectorAll('[data-need]')], fieldset:el.querySelector('fieldset')};
  });
  function recommend(ch) {
    const amounts = ch.needs.map(input => {
      const valid = /^\d{1,8}$/.test(input.value.trim());
      input.setAttribute('aria-invalid', String(!valid));
      return valid ? Number(input.value) : null;
    });
    const target = ch.el.querySelector('.pf-suggest');
    const invalid = amounts.includes(null);
    const index = [...ch.plan.options].findIndex(opt =>
      opt.dataset.limits.split(',').every((limit,i) => amounts[i] <= Number(limit)));
    const short = index < 0 || index > ch.plan.selectedIndex;
    target.classList.toggle('pf-attention', invalid || short);
    if (invalid) target.textContent = 'Use números inteiros a partir de zero nos cinco limites.';
    else if (index < 0) target.textContent = 'Acima do Avançado. Solicite uma proposta personalizada para esta demanda.';
    else target.textContent = 'Pacote mínimo indicado · '+ch.plan.options[index].text+
      (short ? '. O pacote selecionado não cobre a demanda.' : '. A seleção atende aos limites.');
    return invalid || short;
  }

  function update() {
    let budget = 0, fees = 0, count = 0, missing = false, mismatch = false;
    for (const ch of channels) {
      ch.fieldset.disabled = ch.fieldset.hidden = !ch.on.checked;
      if (!ch.on.checked) continue;
      count++;
      mismatch = recommend(ch) || mismatch;
      const spend = cents(ch.media);
      ch.media.setAttribute('aria-invalid',String(spend === null));
      const calc = ch.el.querySelector('.pf-calc');
      if (spend === null) {
        missing = true;
        calc.textContent = 'Informe a mídia prevista, com até dez dígitos e duas casas decimais. Exemplo · 1.500,50.';
        continue;
      }
      const floor = Number(ch.plan.selectedOptions[0].dataset.floor);
      const percent = Math.round(spend * Number(rate) / 100);
      const fee = Math.max(floor, percent);
      calc.textContent = 'Gestão de '+money(fee)+' · '+rate+'% da mídia = '+money(percent)+' · Mínimo de '+money(floor)+'.';
      budget += spend;
      fees += fee;
    }
    const activation = count * Number(setup);
    const ready = count > 0 && !missing;
    const extras = all('[data-pf-extra]').reduce((sum, el) => sum + Number(el.value),0);
    for (const [id,value] of Object.entries({media:budget,fee:fees,total:budget+fees+activation})) {
      find('#pf-'+id).textContent = ready ? money(value) : '—';
    }
    find('#pf-activation').textContent = count ? money(activation) : '—';
    find('#pf-extra').textContent = extras ? money(extras)+'/mês' : 'Sem produção';
    find('#pf-status').textContent = !count ? 'Escolha pelo menos uma plataforma.' :
      missing ? 'Estimativa pendente. Revise a verba de mídia.' :
      'Gestão estimada de '+money(fees)+'/mês. '+(mismatch ?
        'Os valores cobrem apenas os pacotes selecionados. Confira a demanda informada.' :
        'Cálculo para '+(count===1?'uma plataforma.':'duas plataformas.'));
  }

  const presets = find('.pf-presets');
  let chosen;
  for (const link of all('[data-plan]')) {
    link.onclick = () => {
      chosen = Number(link.dataset.plan);
      presets.hidden = false;
      presets.querySelector('b').textContent = channels[0].plan.options[chosen].text+' selecionado.';
      requestAnimationFrame(() => presets.querySelector('button').focus({preventScroll:true}));
    };
  }
  for (const button of all('[data-apply]')) {
    button.onclick = () => {
      const scope = button.dataset.apply;
      const focus = channels.find(ch => ch.id === scope) || channels[0];
      for (const ch of channels) {
        if (ch.id !== scope && scope !== 'both') continue;
        ch.on.checked = true;
        ch.plan.selectedIndex = chosen;
      }
      presets.hidden = true;
      update();
      (focus.on.checked ? focus.plan : focus.on).focus();
    };
  }
  function reset() {
    sim.querySelectorAll('input').forEach(el => {
      if (el.type === 'checkbox') el.checked = !['meta_ads','google_ads'].includes(document.body.dataset.channel)
        || el.id === document.body.dataset.channel.split('_')[0]+'-on';
      else el.value = el.defaultValue;
    });
    sim.querySelectorAll('select').forEach(el => el.selectedIndex=0);
    sim.querySelectorAll('details').forEach(el => el.open=false);
    if (presets) presets.hidden = true;
    update();
  }
  find('#pf-reset').onclick = () => {reset(); channels[0].on.focus();};
  sim.addEventListener('input',update);
  sim.addEventListener('change',update);
  reset();
})();
