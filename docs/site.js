const get = key => document.getElementById(key);

// Legacy README links can open only allowlisted modules in the two native clients.
function openModule() {
  const params = new URLSearchParams(location.search);
  const app = params.get('app');
  const id = params.get('module');
  const client = clients.get(app);
  if (!client?.scheme || [...params].length !== 2) return false;
  const item = subscription(app, id);
  if (!item) return false;
  const url = item.files[0].url;
  get('title').textContent = item.title + (item.experimental ? '（测试版）' : '');
  get('hint').textContent = '请在 ' + client.name + ' 中确认导入。若没有自动跳转，请点击下方按钮。';
  get('open').textContent = '打开 ' + client.name;
  get('open').href = item.href;
  get('url').value = url;
  get('copy').onclick = async () => {
    try {
      await navigator.clipboard.writeText(url);
      get('copy').textContent = '已复制';
    } catch {
      get('url').focus();
      get('url').select();
      get('copy').textContent = '请手动复制选中的地址';
    }
  };
  get('module').hidden = false;
  location.href = item.href;
  return true;
}

function element(tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  if (text) node.textContent = text;
  return node;
}

function icon(name, style = 'icon') {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const use = document.createElementNS(svg.namespaceURI, 'use');
  use.setAttribute('href', '#' + name);
  svg.setAttribute('class', style);
  svg.setAttribute('aria-hidden', 'true');
  svg.append(use);
  return svg;
}

function appIcon(name, style) {
  const image = element('img', style + ' ' + name);
  image.src = 'icons/' + name + '.webp';
  image.alt = '';
  return image;
}

let timeout;
function notify(message) {
  clearTimeout(timeout);
  get('status').textContent = message;
  timeout = setTimeout(() => { get('status').textContent = ''; }, 3000);
}

async function copyLink(file, title) {
  try {
    await navigator.clipboard.writeText(file.url);
    notify('已复制 ' + title + ' ' + file.label);
  } catch {
    get('address').value = file.url;
    get('manual').showModal();
    get('address').focus();
    get('address').select();
  }
}

function card(app, id) {
  const item = subscription(app, id);
  const container = element('article', 'card');
  const info = element('div', 'info');
  const title = element('h3', '', item.title);
  if (item.experimental) title.append(element('span', 'badge experimental', '测试版'));
  info.append(title, element('p', '', item.description), element('small', '', '更新于 ' + item.updated));
  const actions = element('div', 'actions');
  if (item.href) {
    const link = element('a', 'primary action');
    link.href = item.href;
    link.append(icon('import-icon'), '一键导入');
    link.setAttribute('aria-label', '一键导入' + item.title);
    link.onclick = () => notify('若未唤起应用，请复制链接手动添加');
    actions.append(link);
  }
  for (const file of item.files) {
    const button = element('button', 'action');
    button.append(icon('copy-icon'), '复制' + file.label);
    button.setAttribute('aria-label', '复制' + item.title + file.label);
    button.onclick = () => copyLink(file, item.title);
    actions.append(button);
  }
  const artwork = item.icon === 'shield' ? icon('shield', 'product shield') : appIcon(item.icon, 'product');
  container.append(artwork, info, actions);
  return container;
}

function render() {
  const hash = location.hash.slice(1);
  const app = clients.has(hash) ? hash : 'shadowrocket';
  const client = clients.get(app);
  for (const button of get('clients').children) {
    button.setAttribute('aria-pressed', String(button.value === app));
  }
  const title = get('selection');
  title.textContent = client.name;
  title.append(element('span', 'suffix', '订阅'));
  if (app !== 'shadowrocket') title.append(element('span', 'badge', 'Beta'));
  get('note').textContent = client.note || '';
  get('note').hidden = !client.note;
  get('instructions').textContent = client.help;
  get('readme').href = document.querySelector('.repo').href + '#' + client.anchor;
  get('subscriptions').replaceChildren(...client.ids.map(id => card(app, id)));
}

function showCatalog() {
  for (const [app, client] of clients) {
    const button = element('button', 'client');
    button.value = app;
    button.append(appIcon(app, 'app'), element('span', '', client.name), icon('check', 'selected'));
    if (app === 'shadowrocket') button.append(element('span', 'short', '小火箭'));
    button.onclick = () => { location.hash = app; };
    get('clients').append(button);
  }
  get('faq-jump').onclick = () => {
    get('faq').scrollIntoView();
    get('faq').focus({ preventScroll: true });
  };
  get('help').onclick = () => {
    get('guide').hidden = !get('guide').hidden;
    get('help').setAttribute('aria-expanded', String(!get('guide').hidden));
  };
  window.addEventListener('hashchange', render);
  render();
  get('catalog').hidden = false;
}

function setupTheme() {
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  function apply(dark) {
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    get('theme').replaceChildren(icon(dark ? 'sun' : 'moon'));
  }
  let saved;
  try { saved = localStorage.getItem('ifans-theme'); } catch {}
  apply(saved ? saved === 'dark' : system.matches);
  get('theme').onclick = () => {
    apply(document.documentElement.dataset.theme !== 'dark');
    try { localStorage.setItem('ifans-theme', document.documentElement.dataset.theme); } catch {}
  };
}
