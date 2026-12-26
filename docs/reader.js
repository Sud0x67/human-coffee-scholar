const find = selector => document.querySelector(selector)
const panel = find('#contents')
const query = find('#query')
const results = find('#results')
const entries = [...document.querySelectorAll('article h2, article h3, article p, article tr, article li, article figcaption')].filter(entry => !entry.closest('.sources'))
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
  const keyword = query.value.trim().toLowerCase()
  results.replaceChildren()
  find('#toc').hidden = Boolean(keyword)
  if (!keyword) return
  let count = 0
  entries.forEach(entry => {
    const content = entry.textContent.trim()
    const start = content.toLowerCase().indexOf(keyword)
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
