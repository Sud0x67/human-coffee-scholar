const find = selector => document.querySelector(selector)
const panel = find('#contents')
const query = find('#query')
const results = find('#results')
const entries = [...document.querySelectorAll('article :is(h2,h3,p,tr,li,caption,figcaption,figure:has(svg))')]
  .filter(entry => !entry.closest('.sources') && !entry.parentElement.closest('li, tr, figure:has(svg)'))

function normalize(text) {
  const digits = '零一二三四五六七八九'
  return text.normalize('NFKC').toLowerCase().replace(/\s+/g,'')
    .replace(/[零一二三四五六七八九十]+(?=克|毫升|比[零一二三四五六七八九十]|∶|:)|(?<=[比∶:])[零一二三四五六七八九十]+/g, value => {
      if (!value.includes('十')) return [...value].map(char => digits.indexOf(char)).join('')
      const [tens, ones] = value.split('十')
      return String((tens ? digits.indexOf(tens) : 1)*10 + (ones ? digits.indexOf(ones) : 0))
    }).replace(/(\d)[比∶](?=\d)/g, '$1:')
}
entries.forEach((entry, index) => {
  if (!entry.id) entry.id = 'entry' + index
})

function showPanel(open) {
  panel.hidden = !open
  find('#menu').setAttribute('aria-expanded', String(open))
  if (open) query.focus()
}
find('#menu').onclick = () => showPanel(panel.hidden)
find('#close').onclick = () => showPanel(false)
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') showPanel(false)
})
document.addEventListener('click', event => {
  if (!event.target.closest('#menu') && (!panel.contains(event.target) || event.target.closest('a'))) showPanel(false)
})
query.oninput = () => {
  const keyword = normalize(query.value)
  results.replaceChildren()
  find('#toc').hidden = Boolean(keyword)
  if (!keyword) return
  let count = 0
  entries.forEach(entry => {
    const content = entry.textContent.trim()
    const start = normalize(content).indexOf(keyword)
    if (start < 0) return
    count++

    const link = document.createElement('a')
    link.href = '#' + entry.id
    link.textContent = entry.closest('article').querySelector('h2').textContent + '　·　' + content.slice(Math.max(0,start-14),start+32)
    results.append(link)
  })
  results.prepend(count + ' 处匹配')
}
function updateProgress() {
  find('progress').value = scrollY / Math.max(1,document.documentElement.scrollHeight-innerHeight)
}
window.addEventListener('scroll',updateProgress,{passive:true})
updateProgress()
