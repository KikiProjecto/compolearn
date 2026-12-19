const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');

const folder = __dirname;
const args = process.argv.slice(2);
const outputIndex = args.indexOf('--output');
const outputPath = outputIndex < 0 ? null : args[outputIndex + 1];
if (outputIndex >= 0 && !outputPath) throw new Error('--output requires a path');
const sourceArgs = outputIndex < 0 ? args : args.filter((_, i) => i !== outputIndex && i !== outputIndex + 1);
const candidatePath = path.resolve(sourceArgs[0] || path.join(folder, '../build/composlearn-interactive.html'));
if (sourceArgs.length > 1) throw new Error('Usage: node check-html.cjs [HTML] [--output REPORT]');
const sha256 = value => crypto.createHash('sha256').update(value).digest('hex');
const ownerA = 'profile-11111111-1111-4111-8111-111111111111';
const ownerB = 'profile-22222222-2222-4222-8222-222222222222';

function fixture(html) {
  const scripts = Array.from(html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script\s*>/gi), m => m[1]);
  assert.equal(scripts.length, 1, 'Expected one actual inline application script');
  const handlers = new Map();
  const nodes = new Map();
  const storage = new Map();
  let context;
  const texts = [];
  const attributeNodes = [];
  const languageNodes = [];
  const node = selector => {
    if (!nodes.has(selector)) {
      const listeners = new Map();
      nodes.set(selector, {
        id: selector.replace(/^#/, ''), dataset: {}, value: '', textContent: '', innerHTML: '',
        hidden: selector === '#menu', open: false, offsetWidth: 100, isConnected: true,
        classList: { add() {}, remove() {}, contains() { return false; } },
        attributes: new Map(),
        addEventListener(type, fn) { if (!listeners.has(type)) listeners.set(type, []); listeners.get(type).push(fn); },
        setAttribute(key, value) { this.attributes.set(key, String(value)); },
        getAttribute(key) { return this.attributes.get(key) ?? null; },
        hasAttribute(key) { return this.attributes.has(key); },
        removeAttribute(key) { this.attributes.delete(key); },
        querySelector() { return null; }, querySelectorAll() { return []; }, closest() { return null; },
        fire(type, event = {}) { for (const fn of listeners.get(type) || []) fn({ target: this, preventDefault() {}, ...event }); },
        focus() { context.document.activeElement = this; },
        showModal() { this.open = true; },
        close() { this.open = false; for (const fn of listeners.get('close') || []) fn({ target: this }); },
        setSelectionRange() {}, contains(target) { return target === this; }
      });
    }
    return nodes.get(selector);
  };
  const decode = text => String(text).replace(/&(amp|lt|gt|quot|#39);/g, (_, code) => ({amp:'&',lt:'<',gt:'>',quot:'"','#39':"'"}[code]));
  let screenMarkup = '';
  Object.defineProperty(node('#screen'), 'innerHTML', {
    get() { return screenMarkup; },
    set(markup) {
      screenMarkup = String(markup);
      const form = screenMarkup.match(/<form\b[^>]*id="editorForm"[^>]*>([\s\S]*?)<\/form>/)?.[0];
      node('#editorForm').dataset = form ? {
        k: form.match(/data-k="([^"]*)"/)?.[1],
        tab: form.match(/data-tab="([^"]*)"/)?.[1]
      } : {};
      node('#editorForm').values = {};
      if (!form) return;
      for (const match of form.matchAll(/<(input|textarea|select)\b([^>]*)(?:>([\s\S]*?)<\/\1>)?/g)) {
        const [, tag, attrs, body = ''] = match;
        const id = attrs.match(/\bid="([^"]*)"/)?.[1];
        const name = attrs.match(/\bname="([^"]*)"/)?.[1];
        const value = decode(tag === 'input' ? attrs.match(/\bvalue="([^"]*)"/)?.[1] || '' : tag === 'textarea' ? body : body.match(/<option\b[^>]*value="([^"]*)"[^>]*selected/)?.[1] || '0');
        if (id) node('#' + id).value = value;
        if (name) node('#editorForm').values[name] = value;
      }
    }
  });
  const document = {
    documentElement: { lang: 'id' }, body: {}, activeElement: null, title: '',
    querySelector: node, querySelectorAll(selector) { if (selector.includes('[aria-label]')) return attributeNodes; if (selector.includes('.lang-switch')) return languageNodes; return []; }, getElementById(id) { return node('#' + id); },
    createTreeWalker() { let i = 0; return { nextNode() { return texts[i++] || null; } }; },
    addEventListener(type, fn) { if (!handlers.has(type)) handlers.set(type, []); handlers.get(type).push(fn); }
  };
  for (const [selector, label, attr, value] of [['#fixture-header','Jelajah','aria-label','Navigasi utama'], ['#fixture-footer','CompoLearn · Atlas komponen komputer','title','Bahasa']]) {
    const el = node(selector); el.setAttribute(attr, value); attributeNodes.push(el); texts.push({ nodeValue: label, parentElement: el });
  }
  node('#menu').querySelector = () => node('#menu-first');
  const initialProfile = html.match(/<button\b[^>]*\bid=["']profile["'][^>]*>/)?.[0] || '';
  for (const [, key, value] of initialProfile.matchAll(/([\w-]+)=["']([^"']*)["']/g)) node('#profile').setAttribute(key, value);
  context = vm.createContext({
    document, NodeFilter: { SHOW_TEXT: 4 }, crypto: { randomUUID: crypto.randomUUID },
    localStorage: { getItem(key) { return storage.get(key) ?? null; }, setItem(key, value) { storage.set(key, String(value)); } },
    FormData: class { constructor(form) { this.values = form.values || {}; } get(key) { return this.values[key] ?? null; } },
    setTimeout() { return 1; }, clearTimeout() {}, requestAnimationFrame(fn) { fn(); },
    window: { confirm() { return true; }, scrollTo() {}, addEventListener() {}, matchMedia() { return { matches: true }; } },
    console
  });
  context.confirm = context.window.confirm;
  const run = code => vm.runInContext(code, context, { timeout: 2000 });
  run(scripts[0]);
  return {
    run, node, context, storage, texts, attributeNodes,
    dispatch(type, event) { for (const fn of handlers.get(type) || []) fn(event); },
    click(action, data = {}) {
      const target = { dataset: { a: action, ...data }, closest(selector) { return selector === '[data-a]' ? this : null; } };
      for (const fn of handlers.get('click') || []) fn({ target, preventDefault() {} });
    },
    account(name) {
      node('#profileName').value = name;
      for (const fn of handlers.get('submit') || []) fn({ target: { id: 'accountForm' }, preventDefault() {} });
    },
    reload() { run('state=validState(JSON.parse(localStorage.getItem(STORE)));'); },
    editContent() {
      run("state.area='manage';state.topic='cpu';editTab='content';");
      const content = run('cp(state.content.cpu.live)');
      node('#editorForm').dataset = { k: 'cpu', tab: 'content' };
      node('#editorForm').values = {
        name: 'Private unpublished CPU title', sub: content.sub,
        intro: 'Private unpublished CPU introduction', body: content.body,
        points: content.points.join('\n'), terms: content.terms.map(t => t.join(' — ')).join('\n')
      };
    }
  };
}

const checks = [];
const check = (id, group, fn) => checks.push({ id, group, fn });
const includesTopic = (markup, id) => new RegExp('data-a="topic"\\s+data-k="' + id + '"').test(markup);
const storedRecordSetup = `
  state=base(); state.profile={id:'${ownerA}',name:'Alice'};
  state.history=[
    {id:'alice-result',owner:'${ownerA}',topic:'cpu',score:5,answers:[0,0,0,0,0],snapshot:cp(topics.cpu),snapshotVersion:'a',at:'2026-12-09T00:00:00.000Z'},
    {id:'bob-result',owner:'${ownerB}',topic:'ram',score:4,answers:[0,0,0,0,1],snapshot:cp(topics.ram),snapshotVersion:'b',at:'2026-12-09T00:00:01.000Z'}
  ]; state.historyByProfile={'${ownerA}':cp(state.history.filter(r=>r.owner==='${ownerA}')),'${ownerB}':cp(state.history.filter(r=>r.owner==='${ownerB}'))}; state=validState(JSON.parse(JSON.stringify(state)));
`;

check('initial-runtime-render', 'smoke', f => {
  assert.ok(f.node('#screen').innerHTML.length > 500, 'Initial screen must render actual content');
  assert.ok(includesTopic(f.node('#screen').innerHTML, 'cpu'), 'Initial screen must offer CPU navigation');
});

check('valid-default-lessons', 'validation', f => {
  assert.equal(f.run('Object.keys(topics).every(k=>validLesson(topics[k],k))'), true);
});

for (const stage of ['draft', 'pending', 'revision']) {
  check('published-cpu-survives-' + stage + '-reload', 'live-publication', f => {
    const before = JSON.stringify(f.run('cp(state.content.cpu.live)'));
    f.editContent();
    f.run('saveDraft(' + (stage !== 'draft') + ')');
    if (stage === 'revision') { f.node('#note').value = 'Clarify compatibility before approval'; f.click('revise', { k: 'cpu' }); }
    f.reload();
    const workflow = f.run(`({draft:!!state.content.cpu.draft,submission:!!state.content.cpu.submission,status:state.content.cpu.status})`);
    if (stage === 'pending') assert.equal(workflow.submission, true, 'Pending submission must survive reload');
    else assert.equal(workflow.draft, true, 'Editable draft must survive reload');
    if (stage === 'revision') assert.equal(workflow.submission, false, 'Returned revision must unlock draft, not leave submission queued');
    assert.equal(JSON.stringify(f.run('cp(state.content.cpu.live)')), before, 'Draft workflow must preserve approved live content');
    assert.ok(includesTopic(f.run('catalog()'), 'cpu'), 'Catalogue must retain approved CPU');
    assert.ok(includesTopic(f.run('topicRows()'), 'cpu'), 'Home index must retain approved CPU');
    assert.ok(!f.run('catalog()').includes('Private unpublished CPU introduction'), 'Draft introduction must stay private');
    f.click('topic', { k: 'cpu' });
    assert.equal(f.run('state.view'), 'detail', 'Approved CPU must remain reachable');
  });
}

for (const stage of ['draft', 'pending', 'revision']) {
  check('unapproved-custom-hidden-' + stage, 'live-publication', f => {
    f.run(`
      state=base();const customId='custom-aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee';
      const lesson={...cp(topics.cpu),translations:undefined,id:customId,n:'05',name:'Unapproved private item'};
      state.content[customId]={live:lesson,draft:cp(lesson),submission:${stage === 'pending' ? 'cp(lesson)' : 'null'},published:false,status:'${stage}',note:'',events:[]};
      state=validState(JSON.parse(JSON.stringify(state)));
    `);
    const custom = 'custom-aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee';
    assert.equal(f.run(`!!state.content['${custom}']`), true, 'Valid private material must load into editorial state');
    assert.ok(!includesTopic(f.run('topicRows()'), custom), 'Home must hide unapproved custom material');
    assert.ok(!includesTopic(f.run('catalog()'), custom), 'Catalogue must hide unapproved custom material');
    f.click('topic', { k: custom });
    assert.notEqual(f.run('state.view'), 'detail', 'Direct navigation must not expose unapproved custom material');
  });
}

for (const [label, value] of [
  ['html', "'<img src=x onerror=alert(1)>'"],
  ['boxed-string', "new String('01')"],
  ['string-object', "({toString(){return '01'}})"],
  ['negative', "'-1'"],
  ['out-of-range', "'999999999999'"],
  ['fraction', '1.5']
]) {
  check('reject-lesson-number-' + label, 'validation', f => {
    assert.equal(f.run(`validLesson({...cp(topics.cpu),translations:undefined},'cpu')`), true, 'Validation positive control must pass');
    assert.equal(f.run(`(()=>{const t={...cp(topics.cpu),translations:undefined};t.n=${value};return validLesson(t,'cpu')})()`), false);
  });
}

check('mark-escapes-both-arguments', 'markup-safety', f => {
  const markup = f.run("mark('<img src=x onerror=alert(1)>','<svg onload=alert(2)> & label')");
  assert.ok(!/<(?:img|svg)\b/i.test(markup), 'Dynamic number/text must not create active HTML tags');
  assert.ok(markup.includes('&lt;img') && markup.includes('&lt;svg'), 'Both values must render as text');
  assert.ok(markup.includes('&amp; label'), 'Ampersand must be encoded');
  assert.ok(f.run("mark('01','CPU')").includes('<b>01</b>'), 'Ordinary display numbering must still render');
});

check('profile-id-survives-reload', 'profile-ownership', f => {
  f.account('Alice');
  const id = f.run('state.profile.id');
  assert.ok(typeof id === 'string' && id.length >= 8, 'New profile needs stable opaque ID');
  f.reload();
  assert.equal(f.run('state.profile.id'), id, 'Persistence must retain profile ID');
});

check('same-display-name-produces-distinct-identities', 'profile-ownership', f => {
  f.account('Shared name');
  const first = f.run('state.profile.id');
  f.click('guest');
  f.account('Shared name');
  const second = f.run('state.profile.id');
  assert.ok(typeof first === 'string' && typeof second === 'string', 'Profiles need IDs independent of names');
  assert.notEqual(first, second, 'Reused display name must not inherit another identity');
});

check('quiz-result-owner-preserved-after-profile-switch', 'profile-ownership', f => {
  f.account('Alice');
  const aliceId = f.run('state.profile.id');
  assert.ok(aliceId, 'Completing profile needs an ID');
  f.click('quiz');
  for (let i = 0; i < 5; i++) { f.click('answer', { j: '0' }); f.click('next'); }
  assert.equal(f.run('state.history.length'), 1);
  assert.equal(f.run('state.history[0].owner'), aliceId, 'Result must bind to completing identity');
  assert.equal(f.run('state.history[0].score'), 5, 'Quiz positive control must score correctly');
  f.click('guest');
  f.account('Bob');
  f.reload();
  assert.equal(f.run(`state.historyByProfile['${aliceId}'][0].owner`), aliceId, 'Profile switch must never rewrite prior ownership');
  assert.equal(f.run('state.history.length'), 0, 'New profile must not inherit prior profile history');
  assert.notEqual(f.run('state.profile.id'), aliceId);
});

check('history-list-isolates-active-owner', 'profile-ownership', f => {
  f.run(storedRecordSetup);
  const markup = f.run('historyView()');
  assert.ok(markup.includes('data-id="alice-result"'), 'Own result remains visible');
  assert.ok(!markup.includes('data-id="bob-result"'), 'Other owner result must remain hidden');
  f.run(`state.profile={id:'${ownerB}',name:'Bob'};state=validState(JSON.parse(JSON.stringify(state)));`);
  const bobMarkup = f.run('historyView()');
  assert.ok(bobMarkup.includes('data-id="bob-result"'));
  assert.ok(!bobMarkup.includes('data-id="alice-result"'));
});

check('direct-history-access-rejects-other-owner', 'profile-ownership', f => {
  f.run(storedRecordSetup);
  f.click('history-result', { id: 'bob-result' });
  assert.notEqual(f.run('result?.id'), 'bob-result', 'Forged result action must not expose foreign snapshot');
  f.click('history-result', { id: 'alice-result' });
  assert.equal(f.run('result?.id'), 'alice-result', 'Own result must remain accessible');
});

check('guest-cannot-open-persisted-result', 'profile-ownership', f => {
  f.run(storedRecordSetup);
  f.click('guest');
  f.click('history-result', { id: 'alice-result' });
  assert.notEqual(f.run('result?.id'), 'alice-result', 'Guest must not open owner-bound history');
});

check('clear-history-removes-active-owner-only', 'profile-ownership', f => {
  f.run(storedRecordSetup);
  f.click('clear-history');
  assert.equal(f.run("state.history.some(r=>r.id==='alice-result')"), false, 'Clear must remove own results');
  f.run(`state.profile={id:'${ownerB}',name:'Bob'};save();`);
  f.reload();
  assert.ok(f.run('historyView()').includes('data-id="bob-result"'), 'Other owner result must remain accessible after clear and reload');
});

check('guest-clear-preserves-owner-history', 'profile-ownership', f => {
  f.run(storedRecordSetup);
  f.click('guest');
  f.click('clear-history');
  f.run(`state.profile={id:'${ownerA}',name:'Alice'};save();`);
  f.reload();
  assert.ok(f.run('historyView()').includes('data-id="alice-result"'), 'Guest clear action must not remove owner-bound history');
});

check('legacy-unowned-history-never-inherits-new-profile', 'profile-ownership', f => {
  f.run(`
    state=base();state.profile={name:'Legacy profile'};
    state.history=[{id:'unowned-legacy',topic:'cpu',score:5,answers:[0,0,0,0,0],snapshot:cp(topics.cpu),snapshotVersion:'legacy',at:'2026-12-09T00:00:00.000Z'}];
    state=validState(JSON.parse(JSON.stringify(state)));
  `);
  assert.ok(!f.run('historyView()').includes('data-id="unowned-legacy"'), 'Unowned legacy result must not become visible');
  f.click('history-result', { id: 'unowned-legacy' });
  assert.notEqual(f.run('result?.id'), 'unowned-legacy');
  f.account('New profile');
  assert.ok(!f.run('historyView()').includes('data-id="unowned-legacy"'), 'New identity must not inherit unowned results');
});

check('expert-review-renders-submitted-glossary', 'review-snapshot', f => {
  f.run(`
    state=base();state.area='review';state.topic='cpu';
    state.content.cpu.submission=cp(state.content.cpu.live);
    state.content.cpu.submission.terms=[['Snapshot glossary term','Snapshot glossary definition'],['<img src=x>','<svg onload=alert(1)>']];
    state.content.cpu.status='pending';
  `);
  const markup = f.run('review()');
  assert.ok(markup.includes('Snapshot glossary term'), 'Expert must see submitted term');
  assert.ok(markup.includes('Snapshot glossary definition'), 'Expert must see submitted definition');
  assert.ok(markup.includes('&lt;img') && markup.includes('&lt;svg'), 'Submitted glossary must render safely');
  assert.ok(!markup.includes('<svg onload='), 'Glossary must not create injected markup');
});

check('dirty-account-submit-cancel-preserves-editor', 'dirty-exit', f => {
  f.editContent();
  f.run('dirty=true;window.confirm=()=>false');
  const before = f.run('cp(state.profile)');
  f.account('New account');
  assert.equal(f.run('state.area'), 'manage', 'Cancel must keep Admin editor open');
  assert.equal(f.run('dirty'), true, 'Cancel must retain dirty buffer');
  assert.equal(JSON.stringify(f.run('state.profile')), JSON.stringify(before), 'Cancel must not change identity');
});

check('english-quiz-tuples-normalized', 'localization', f => {
  f.run("lang='en'");
  for (const key of ['cpu', 'ram', 'board', 'storage']) {
    assert.equal(f.run(`item('${key}').qs.every(q=>q&&typeof q.q==='string'&&Array.isArray(q.options)&&q.options.length===4&&Number.isInteger(q.answer))`), true, 'English quizzes need Q objects');
  }
  f.click('quiz');
  for (let i = 0; i < 5; i++) { f.click('answer', { j: '0' }); f.click('next'); }
  assert.equal(f.run('result.score'), 5, 'English quiz must complete and score');
});

check('persistent-text-and-attrs-round-trip', 'localization', f => {
  const labels = f.texts.map(t => t.nodeValue);
  const attrs = f.attributeNodes.map(n => [...n.attributes]);
  f.run("setLanguage('en')");
  assert.equal(f.texts[0].nodeValue, 'Explore', 'Persistent header switches to English');
  assert.equal(f.texts[1].nodeValue, 'CompoLearn · Computer component atlas', 'Persistent footer switches to English');
  assert.equal(f.attributeNodes[0].getAttribute('aria-label'), 'Main navigation');
  f.run("setLanguage('id')");
  assert.deepEqual(f.texts.map(t => t.nodeValue), labels, 'Persistent text restores Indonesian');
  assert.deepEqual(f.attributeNodes.map(n => [...n.attributes]), attrs, 'Persistent attributes restore Indonesian');
});

check('menu-initial-aria-and-escape-focus', 'accessibility', f => {
  assert.equal(f.node('#profile').getAttribute('aria-expanded'), 'false');
  assert.equal(f.node('#profile').getAttribute('aria-controls'), 'menu');
  f.node('#profile').fire('click');
  assert.equal(f.node('#menu').hidden, false, 'Menu opens');
  assert.equal(f.node('#profile').getAttribute('aria-expanded'), 'true');
  f.dispatch('keydown', { key: 'Escape', preventDefault() {} });
  assert.equal(f.node('#menu').hidden, true, 'Escape closes menu');
  assert.equal(f.node('#profile').getAttribute('aria-expanded'), 'false');
  assert.equal(f.context.document.activeElement, f.node('#profile'), 'Escape restores trigger focus');
});

check('editor-buffers-isolate-topic-and-language', 'editor-buffers', f => {
  f.editContent();
  f.run("dirty=true;keepEditor();lang='en'");
  const en = f.run("editorValue('cpu','en')");
  assert.equal(en.intro.startsWith('The CPU'), true, 'ID edits must not replace English');
  assert.equal(f.run("editorValue('cpu','id').name"), 'Private unpublished CPU title');
  assert.equal(f.run("editorValue('ram','id').name"), 'RAM', 'CPU edits must not replace RAM');
  f.run("lang='id'");
  assert.ok(f.run('manage()').includes('Private unpublished CPU title'), 'Manage restores unsaved text');
});

check('material-create-validates-and-stays-private', 'material-crud', f => {
  f.run('state.area="manage"');
  assert.equal(f.run("createMaterial({name:'',sub:''})"), null, 'Empty title/summary must be rejected');
  const id = f.run("createMaterial({...cp(topics.cpu),name:'New material',sub:'Private component reference'})");
  assert.equal(typeof id, 'string', 'Create returns generated identity');
  assert.ok(id.startsWith('custom-'));
  assert.equal(f.run(`state.content[${JSON.stringify(id)}].published`), false);
  assert.ok(!includesTopic(f.run('catalog()'), id));
  assert.ok(!includesTopic(f.run('topicRows()'), id));
});

check('material-delete-confirmation-and-pending-lock', 'material-crud', f => {
  f.run('state.area="manage"');
  const id = f.run("createMaterial({...cp(topics.cpu),name:'Deletion material',sub:'Private draft'})");
  const key = JSON.stringify(id);
  f.run('window.confirm=()=>false');
  assert.equal(f.run(`deleteMaterial(${key})`), false, 'Cancel deletion must keep material');
  assert.equal(f.run(`!!state.content[${key}]&&!state.content[${key}].archived`), true);
  f.run(`state.content[${key}].status='pending';state.content[${key}].submission=cp(state.content[${key}].draft||state.content[${key}].live);window.confirm=()=>true`);
  assert.equal(f.run(`deleteMaterial(${key})`), false, 'Pending submission prevents deletion');
  f.run(`state.content[${key}].status='draft';state.content[${key}].submission=null`);
  assert.equal(f.run(`deleteMaterial(${key})`), true, 'Confirmed deletion archives material');
  assert.equal(f.run(`state.content[${key}].archived`), true);
  assert.ok(!includesTopic(f.run('catalog()'), id));
});

const editForm = (f, values) => {
  Object.assign(f.node('#editorForm').values, values);
  f.dispatch('input', { target: { closest(selector) { return selector === '#editorForm' ? f.node('#editorForm') : null; } } });
};

check('pending-form-and-forged-actions-stay-locked', 'pending-lock', f => {
  f.editContent();
  f.click('submit');
  const markup = f.run('manage()');
  assert.match(markup, /<form\b[^>]*id="editorForm"[^>]*>\s*<fieldset\b[^>]*\bdisabled\b/, 'Pending form fields need actual disabled fieldset');
  const before = JSON.stringify(f.run('cp(state.content.cpu)'));
  editForm(f, { name: 'Forged locked edit' });
  for (const [action, data] of [['draft', {}], ['submit', {}], ['remove-media', {i:'0'}], ['add-question', {}], ['remove-question', {i:'0'}], ['delete-material', {k:'cpu'}]]) {
    f.click(action, data);
    assert.equal(JSON.stringify(f.run('cp(state.content.cpu)')), before, 'Forged ' + action + ' must not change pending snapshot or live state');
  }
});

check('incomplete-private-material-survives-reload-cannot-submit', 'material-crud', f => {
  f.click('area', { area: 'manage' });
  f.click('create-material');
  f.node('#newName').value = 'Incomplete component';
  f.node('#newSub').value = 'Private outline';
  f.dispatch('submit', { target: {id:'createForm'}, preventDefault() {} });
  const id = f.run('state.topic');
  assert.ok(id.startsWith('custom-'));
  f.click('submit');
  assert.equal(f.run('state.content[state.topic].submission'), null, 'Missing content and questions prevent submission');
  assert.ok(f.node('#editStatus').textContent.length > 0, 'Rejected submission explains validation');
  f.click('draft');
  f.reload();
  assert.equal(f.run(`state.content[${JSON.stringify(id)}].draft.name`), 'Incomplete component');
  assert.equal(f.run(`state.content[${JSON.stringify(id)}].published`), false);
  assert.ok(!includesTopic(f.run('catalog()'), id));
});

check('bilingual-create-save-submit-approve-history-round-trip', 'material-crud', f => {
  const id = f.run("createMaterial({...cp(topics.cpu),name:'Materi baru ID',sub:'Ringkasan baru ID'})");
  editForm(f, { intro: 'Pengantar ID yang sudah diperbarui.' });
  f.click('draft');
  f.click('language', { lang: 'en' });
  editForm(f, { name: 'New English material', sub: 'New English summary', intro: 'Updated English introduction.' });
  f.click('draft');
  assert.equal(f.run('state.content[state.topic].draft.intro'), 'Pengantar ID yang sudah diperbarui.');
  assert.equal(f.run('state.content[state.topic].draft.translations.en.intro'), 'Updated English introduction.');
  f.click('submit');
  assert.equal(f.run('state.content[state.topic].status'), 'pending');
  f.click('area', { area: 'review' });
  f.click('approve', { k: id });
  assert.equal(f.run('state.content[state.topic].published'), true);
  assert.equal(f.run('state.content[state.topic].submission'), null);
  f.account('Bilingual learner');
  f.click('topic', { k: id });
  f.click('quiz');
  for (let i = 0; i < 5; i++) { f.click('answer', { j: '0' }); f.click('next'); }
  assert.equal(f.run('result.score'), 5);
  const profile = f.run('state.profile.id');
  f.reload();
  assert.equal(f.run('state.history.length'), 1);
  assert.equal(f.run('state.history[0].topic'), id);
  assert.equal(f.run('state.history[0].owner'), profile);
  assert.equal(f.run('state.history[0].snapshot.name'), 'New English material');
  assert.equal(f.run(`state.content[${JSON.stringify(id)}].live.intro`), 'Pengantar ID yang sudah diperbarui.');
});

check('editor-navigation-round-trip-restores-both-locales', 'editor-buffers', f => {
  f.click('area', { area: 'manage' });
  editForm(f, { name: 'Nama CPU belum disimpan' });
  f.click('language', { lang: 'en' });
  editForm(f, { name: 'Unsaved English CPU name' });
  f.click('pick-edit', { k: 'ram' });
  assert.equal(f.node('#editorForm').dataset.k, 'ram');
  f.click('pick-edit', { k: 'cpu' });
  assert.equal(f.node('#editorForm').values.name, 'Unsaved English CPU name');
  f.click('language', { lang: 'id' });
  assert.equal(f.node('#editorForm').values.name, 'Nama CPU belum disimpan');
  assert.equal(f.run('dirty'), true);
});

check('save-merges-unsaved-locales-and-inactive-question-tab', 'editor-buffers', f => {
  f.click('area', { area: 'manage' });
  editForm(f, { intro: 'Catatan ID tersimpan dari buffer.' });
  f.click('tab', { tab: 'questions' });
  f.node('#qq0').value = 'Pertanyaan ID hasil edit?';
  f.dispatch('input', { target: { closest(selector) { return selector === '#editorForm' ? f.node('#editorForm') : null; } } });
  f.click('language', { lang: 'en' });
  f.node('#qq0').value = 'Updated English question?';
  f.dispatch('input', { target: { closest(selector) { return selector === '#editorForm' ? f.node('#editorForm') : null; } } });
  f.click('tab', { tab: 'content' });
  editForm(f, { intro: 'English buffer survives tab changes.' });
  f.click('draft');
  assert.equal(f.run('state.content.cpu.draft.intro'), 'Catatan ID tersimpan dari buffer.');
  assert.equal(f.run('state.content.cpu.draft.qs[0].q'), 'Pertanyaan ID hasil edit?');
  assert.equal(f.run('state.content.cpu.draft.translations.en.intro'), 'English buffer survives tab changes.');
  assert.equal(f.run('state.content.cpu.draft.translations.en.qs[0].q'), 'Updated English question?');
  f.reload();
  assert.equal(f.run('state.content.cpu.draft.qs[0].q'), 'Pertanyaan ID hasil edit?');
});

check('rename-preserves-profile-id-and-switch-isolates-history', 'profile-ownership', f => {
  f.account('Alice');
  const alice = f.run('state.profile.id');
  f.click('quiz');
  for (let i = 0; i < 5; i++) { f.click('answer', { j: '0' }); f.click('next'); }
  f.account('Alice renamed');
  assert.equal(f.run('state.profile.id'), alice, 'Rename must retain identity');
  assert.equal(f.run('state.profile.name'), 'Alice renamed');
  assert.equal(f.run('state.history.length'), 1);
  f.click('guest');
  f.account('Bob');
  const bob = f.run('state.profile.id');
  assert.notEqual(bob, alice);
  assert.equal(f.run('state.history.length'), 0);
  f.click('select-profile', { id: alice });
  assert.equal(f.run('state.profile.id'), alice);
  assert.equal(f.run('state.history.length'), 1);
  assert.equal(f.run('state.history[0].owner'), alice);
  f.click('select-profile', { id: bob });
  assert.equal(f.run('state.history.length'), 0);
  f.reload();
  assert.equal(f.run('state.profile.id'), bob);
});

check('latest-fifty-results-survive-profile-switch-and-reload', 'profile-ownership', f => {
  f.account('Active learner');
  const owner = f.run('state.profile.id');
  let newest;
  for (let i = 0; i < 55; i++) {
    f.click('quiz');
    for (let j = 0; j < 5; j++) { f.click('answer', { j: '0' }); f.click('next'); }
    f.run(`state.history[0].at=new Date(Date.UTC(2026,11,9,0,0,${i})).toISOString();save()`);
    newest = f.run('result.id');
  }
  assert.equal(f.run('state.history.length'), 50);
  f.click('guest');
  f.account('Other learner');
  f.click('select-profile', { id: owner });
  f.reload();
  assert.equal(f.run('state.history.length'), 50);
  assert.equal(f.run('state.history[0].id'), newest, 'Most recent result must remain first after switching and reload');
  assert.equal(f.run('new Set(state.history.map(r=>r.id)).size'), 50, 'History must deduplicate results');
  assert.equal(f.run('state.history.every(r=>r.owner===state.profile.id)'), true);
  assert.equal(f.run('state.history[49].at'), '2026-12-09T00:00:05.000Z', 'Retain latest fifty, not earliest fifty');
});

check('review-renders-complete-full-field-in-each-locale', 'review-snapshot', f => {
  f.run(`state=base();state.topic='cpu';state.area='review';
    state.content.cpu.submission=cp(state.content.cpu.live);state.content.cpu.status='pending';
    state.content.cpu.submission.full='Rincian ID <img src=x>';
    state.content.cpu.submission.translations.en.full='Submitted EN <svg onload=x>';`);
  assert.ok(f.run('review()').includes('Rincian ID &lt;img src=x&gt;'), 'Reviewer needs submitted full field, HTML escaped');
  f.click('language', { lang: 'en' });
  assert.ok(f.run('review()').includes('Submitted EN &lt;svg onload=x&gt;'), 'English reviewer needs submitted translated full field');
  f.click('language', { lang: 'id' });
  assert.ok(f.run('review()').includes('Rincian ID &lt;img src=x&gt;'));
});

check('gallery-removal-never-persists-invalid-editor-buffer', 'material-crud', f => {
  f.click('area', { area: 'manage' });
  const before = JSON.stringify(f.run('cp(state.content.cpu)'));
  editForm(f, { points: Array.from({length:9}, (_, i) => 'Point ' + i).join('\n') });
  f.click('tab', { tab: 'media' });
  f.click('remove-media', { i: '0' });
  assert.ok(JSON.stringify(f.run('cp(state.content.cpu)')) === before, 'Removing media must reject invalid buffered points before persisting');
  assert.equal(f.run('dirty'), true, 'Invalid buffered author edits must remain recoverable');
  assert.ok(f.node('#editStatus').textContent || f.node('#toast').textContent, 'Validation failure must be visible');
});

check('learner-home-and-filter-labels-hide-private-material', 'live-publication', f => {
  const id = f.run("createMaterial({...cp(topics.cpu),name:'SECRET PRIVATE DRAFT NAME',sub:'Private summary'})");
  const key = JSON.stringify(id);
  f.run("state.area='learn';state.view='home'");
  const home = f.run('home()');
  const catalog = f.run('catalog()');
  for (const markup of [home,catalog]) {
    assert.ok(!markup.includes('SECRET PRIVATE DRAFT NAME'), 'Learner surface must not disclose unpublished material title');
    assert.ok(!markup.includes('data-k="' + id + '"'), 'Learner surface must not navigate unpublished material');
    assert.ok(!markup.includes('data-f="' + id + '"'), 'Learner filters must not enumerate unpublished material');
  }
  f.run(`state.content[${key}].archived=true`);
  assert.ok(!f.run('home()').includes('SECRET PRIVATE DRAFT NAME'));
  assert.ok(!f.run('catalog()').includes('SECRET PRIVATE DRAFT NAME'));
});

check('english-excluded-regions-localize-ui-not-author-copy', 'localization', f => {
  f.run(`lang='en';state=base();state.topic='cpu';
    state.content.cpu.live.translations.en.body='Author body: Istilah and Alasan: remain exact.';
    state.content.cpu.submission=cp(state.content.cpu.live);state.content.cpu.status='pending';
    state.content.cpu.note='Author note: Catatan inti and Kunci jawaban remain exact.';
    state.decisions=[{at:'2026-12-09T00:00:00Z',k:'cpu',action:'Perlu perbaikan',note:state.content.cpu.note}];`);
  const detail = f.run('detail()');
  assert.ok(detail.includes('<h3>Terminology</h3>'), 'Lesson terminology label needs explicit English');
  assert.ok(!detail.includes('<h3>Istilah</h3>'));
  assert.ok(detail.includes('Author body: Istilah and Alasan: remain exact.'), 'Authored lesson copy must remain exact');
  const review = f.run('review()');
  assert.ok(!review.includes('<b>Alasan:</b>'), 'Excluded question review label must be localized explicitly');
  assert.ok(/<b>(?:Explanation|Reason):<\/b>/.test(review));
  assert.ok(!review.includes('<b>· kunci</b>'), 'Answer key label needs explicit English');
  assert.ok(review.includes('Author note: Catatan inti and Kunci jawaban remain exact.'), 'Authored revision note must remain exact');
  f.run("result={id:'localized-result',topic:'cpu',score:5,answers:[0,0,0,0,0],snapshot:localized(state.content.cpu.live),at:'2026-12-09T00:00:00Z'}");
  const result = f.run('resultView()');
  assert.ok(result.includes('<b>Your answer:</b>'));
  assert.ok(result.includes('<b>Correct answer:</b>'));
  assert.ok(!result.includes('<b>Jawaban Anda:</b>'));
  assert.ok(!result.includes('>TEPAT</span>'));
  const author = f.node('#fixture-author-copy');
  author.closest = selector => selector.includes('[data-user-text]') ? author : null;
  author.setAttribute('title', 'Kunci jawaban');
  const text = {nodeValue:'Catatan inti',parentElement:author};
  f.texts.push(text);f.attributeNodes.push(author);
  f.run('localizeDOM()');
  assert.equal(text.nodeValue, 'Catatan inti');
  assert.equal(author.getAttribute('title'), 'Kunci jawaban');
  f.run("setLanguage('id');setLanguage('en')");
  assert.equal(text.nodeValue, 'Catatan inti');
  assert.equal(author.getAttribute('title'), 'Kunci jawaban');
});

check('quiz-language-round-trip-preserves-answers-and-session-source', 'localization', f => {
  f.click('quiz');
  const originalQuestion = f.run('quizSnapshot.qs[1].q');
  f.click('answer', {j:'0'});
  f.click('next');
  f.click('language', {lang:'en'});
  assert.equal(f.run('qIndex'), 1);
  assert.equal(f.run('answers[0]'), 0, 'Switching language must keep answered questions');
  assert.equal(f.run('quizSnapshot.qs[1].q'), 'What does CPU cache do?');
  f.run("state.content.cpu.live.qs[1].q='Later publication must not alter active quiz'");
  f.click('language', {lang:'id'});
  assert.equal(f.run('quizSnapshot.qs[1].q'), originalQuestion, 'Language round trip keeps the quiz source captured at start');
  assert.equal(f.run('answers[0]'), 0);
});

check('header-localizes-without-translating-profile-name', 'localization', f => {
  f.account('Penyimpanan');
  f.click('language', {lang:'en'});
  assert.equal(f.node('#access').textContent, 'Local profile · Penyimpanan');
  assert.equal(f.node('#profile').textContent, 'Local profile ⌄');
  f.click('language', {lang:'id'});
  assert.equal(f.node('#access').textContent, 'Profil lokal · Penyimpanan');
  assert.equal(f.node('#profile').textContent, 'Profil lokal ⌄');
  f.click('guest');
  f.click('language', {lang:'en'});
  assert.equal(f.node('#access').textContent, 'Guest access · not saved');
});

check('all-materials-archived-keeps-empty-states-and-creation-usable', 'material-crud', f => {
  f.run("for(const c of Object.values(state.content)){c.archived=true;c.published=false}");
  assert.ok(f.run('home()').length > 500);
  assert.ok(!f.run('home()').includes('>Lanjutkan '), 'No continuation into archived material');
  assert.ok(f.run('catalog()').includes('Belum ada materi tayang'));
  assert.ok(f.run('manage()').includes('data-a="create-material"'));
  assert.ok(f.run('review()').includes('Tidak ada versi menunggu.'));
  const id = f.run("createMaterial({name:'Replacement material',sub:'Private outline'})");
  assert.ok(id?.startsWith('custom-'));
  assert.ok(f.run('manage()').includes('Replacement material'));
  assert.ok(!f.run('catalog()').includes('Replacement material'));
});

function execute(source, sourcePath, role) {
  const cases = checks.map(({ id, group, fn }) => {
    try { fn(fixture(source)); return { id, group, result: 'pass' }; }
    catch (error) { return { id, group, result: 'fail', error: { name: error.name, message: error.message, stack: error.stack.split('\n').slice(0, 5) } }; }
  });
  return {
    role, source: sourcePath, sha256: sha256(source), bytes: Buffer.byteLength(source),
    totals: { passed: cases.filter(c => c.result === 'pass').length, failed: cases.filter(c => c.result === 'fail').length, total: cases.length }, cases
  };
}

const candidateSource = fs.readFileSync(candidatePath, 'utf8');
const result = execute(candidateSource, candidatePath, 'canonical HTML source');
const report = {
  generatedAt: new Date().toISOString(), runtime: process.version,
  method: 'Node vm execution of actual inline application script with inert DOM, storage, timer, dialog and event fixtures; no browser or network',
  ...result,
  coverageLimits: ['No browser DOM parsing, layout, media decoding, assistive technology or browser compatibility validation.', 'Focus and ARIA checks cover fixture state and attributes only.', 'Stored payloads remain inert strings; no browser payload execution.', 'Local profile ownership is not server authentication.'],
  sourceUnchangedDuringRun: sha256(fs.readFileSync(candidatePath)) === result.sha256
};
if (outputPath) fs.writeFileSync(outputPath, JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({ source: result.source, sha256: result.sha256, bytes: result.bytes, totals: result.totals, failed: result.cases.filter(c => c.result === 'fail').map(c => ({ id: c.id, message: c.error.message })), sourceUnchangedDuringRun: report.sourceUnchangedDuringRun, report: outputPath || null }, null, 2));
process.exitCode = result.totals.failed || !report.sourceUnchangedDuringRun ? 1 : 0;
