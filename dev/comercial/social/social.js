(() => {
  'use strict';
  const root = document.querySelector('.is838');
  const get = selector => root.querySelector(selector);
  const all = selector => [...root.querySelectorAll(selector)];
  const money = cents => (cents / 100).toLocaleString('pt-BR', {style: 'currency', currency: 'BRL'});
  const sim = get('#simulador');
  const setup = Number(sim.dataset.setup);
  const units = all('[data-unit]');
  const proposal = get('#is-proposal');
  const plans = all('[name=is-plan]');
  const scopes = all('.is-scope input');
  const copy = get('#is-copy');
  const info = get('#is-info');
  let summary = '';

  function update() {
    const plan = plans.find(el => el.checked);
    const fee = Number(plan.dataset.fee);
    const name = plan.nextElementSibling.querySelector('strong').textContent;
    const selected = scopes.filter(el => el.checked).map(el => el.value);
    const lines = ['Imagine Social · ' + name + ' · 1 marca', 'Mensalidade de ' + money(fee),
                   'Implantação única de ' + money(setup)];
    let extras = 0;
    let invalid = false;
    for (const input of units) {
      const n = input.valueAsNumber;
      const cost = n * Number(input.dataset.unit);
      const valid = input.validity.valid && Number.isSafeInteger(n) && n >= 0 &&
                    Number.isSafeInteger(cost) && Number.isSafeInteger(fee + setup + extras + cost);
      input.setAttribute('aria-invalid', String(!valid));
      input.previousElementSibling.disabled = valid && n === 0;
      if (!valid) { invalid = true; continue; }
      extras += cost;
      if (n) lines.push(n + ' × ' + input.dataset.label + ' · ' + money(cost));
    }
    get('#is-error').textContent = invalid ? 'Revise as quantidades. Use números inteiros a partir de zero, dentro do limite de cálculo.' : '';
    get('#is-selected').textContent = name;
    get('#is-fee').textContent = money(fee);
    get('#is-recurring').textContent = money(fee) + '/mês';
    get('#is-extras').textContent = invalid ? '—' : money(extras);
    get('#is-total').textContent = invalid ? '—' : money(fee + setup + extras);
    const request = selected.length ? 'Sob proposta, fora dos totais — ' + selected.join(' e ') + '.' : '';
    get('#is-request').textContent = request;
    lines.push('Avulsos de ' + money(extras), 'Entrada estimada de ' + money(fee + setup + extras),
               'Ciclos seguintes de ' + money(fee) + '/mês', request, 'Simulação sem contratação. Solicito uma proposta.');
    summary = invalid ? '' : lines.filter(Boolean).join('\n');
    proposal.disabled = invalid;
  }

  function step(input, delta) {
    const current = input.validity.valid ? input.valueAsNumber : 0;
    input.value = String(Math.max(0, current + delta));
    update();
  }
  sim.addEventListener('input', update);
  sim.addEventListener('change', update);
  window.addEventListener('pageshow', update);
  all('[data-step]').forEach(button => button.onclick = () =>
    step(button.parentElement.querySelector('input'), Number(button.dataset.step)));
  all('[data-select],[data-extra]').forEach(link => link.onclick = event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const {select, extra} = link.dataset;
    if (select) plans.find(r => r.value === select).checked = true;
    if (extra) {
      const input = get('#' + extra);
      if (input.type === 'checkbox') input.checked = true;
      else step(input, 1);
    }
    update();
    sim.focus({preventScroll:true});
  });
  get('#is-reset').onclick = () => {
    plans.forEach(r => r.checked = r.defaultChecked);
    units.forEach(el => el.value = '0');
    scopes.forEach(el => el.checked = false);
    update();
    plans.find(r => r.checked).focus();
  };
  function group(selector, action) {
    const buttons = all(selector);
    buttons.forEach(btn => btn.onclick = () => {
      buttons.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
      action(btn.dataset);
    });
  }
  group('[data-kind]', ({kind}) => {
    all('[data-category]').forEach(a => a.hidden = kind !== 'all' && a.dataset.category !== kind);
  });
  group('[data-channel-example]', ({title, description}) => {
    get('#is-variant').textContent = title;
    get('#is-example').textContent = description;
  });
  all('[data-help]').forEach(btn => btn.onclick = () => {
    get('#is-title').textContent = btn.firstChild.textContent;
    get('#is-detail').textContent = btn.dataset.help;
    info.showModal();
  });
  all('[data-close]').forEach(btn => btn.onclick = () => btn.closest('dialog').close());
  proposal.onclick = () => {
    update();
    if (!summary) return;
    get('#is-text').value = summary;
    get('#is-status').textContent = '';
    copy.showModal();
  };
  get('#is-clipboard').onclick = async () => {
    const field = get('#is-text');
    try {
      await navigator.clipboard.writeText(field.value);
      get('#is-status').textContent = 'Resumo copiado.';
    } catch {
      field.focus();
      field.select();
      get('#is-status').textContent = 'O resumo está selecionado. Use a opção Copiar do seu dispositivo.';
    }
  };
  update();
})();
