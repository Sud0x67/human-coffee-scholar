const {chromium} = require('playwright')
const {execFileSync} = require('node:child_process')
const {resolve} = require('node:path')
const {pathToFileURL} = require('node:url')
const {writeFileSync} = require('node:fs')

async function printBook() {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    const page = await browser.newPage()
    await page.goto(pathToFileURL(resolve(__dirname,'docs/index.html')).href)
    await page.evaluate(async () => {
      await Promise.all(Array.from(document.images, image => {
        image.loading = 'eager'
        return image.decode()
      }))
      await document.fonts.ready
      for (const link of document.querySelectorAll('#paper a, #chapter24 a')) {
        const number = document.createElement('span')
        number.className = 'folio-number'
        link.append(number)
      }
    })
    for (let pass = 0; pass < 5; pass++) {
      const pdf = await page.pdf({preferCSSPageSize:true, printBackground:true, outline:true})
      const pages = JSON.parse(execFileSync('python3', ['-c', `
from pypdf import PdfReader
import io, json, sys
book = PdfReader(io.BytesIO(sys.stdin.buffer.read()))
print(json.dumps({key.lstrip('/'): book.get_destination_page_number(dest)+1
                  for key, dest in book.named_destinations.items()}))
`], {input:pdf}))
      const stable = await page.evaluate(pages => {
        let stable = true
        for (const number of document.querySelectorAll('.folio-number')) {
          const key = number.parentNode.hash.slice(1)
          if (!pages[key]) throw Error(key)
          if (number.textContent !== String(pages[key])) stable = false
          number.textContent = pages[key]
        }
        return stable
      }, pages)
      if (stable) {
        writeFileSync(resolve(__dirname,'docs/book.pdf'), pdf)
        return
      }
    }
    throw Error('目录页码未稳定')
  } finally {
    await browser.close()
  }
}
printBook().catch(error => { console.error(error); process.exitCode = 1 })
