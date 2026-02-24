const fs = require('fs');
const path = require('path');

const root = 'c:/Users/User/Desktop/English Study/EnglishHub';

function walk(dir, files = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, files);
    else if (entry.isFile() && entry.name.toLowerCase().endsWith('.html')) files.push(full);
  }
  return files;
}

function rel(p) { return p.replaceAll('\\', '/').replace(root.replaceAll('\\','/') + '/', ''); }

const htmlFiles = walk(root);
const hrefRegex = /href\s*=\s*"([^"]+)"/gi;
const missing = [];
let totalLinks = 0;

for (const file of htmlFiles) {
  const content = fs.readFileSync(file, 'utf8');
  let match;
  while ((match = hrefRegex.exec(content)) !== null) {
    const href = match[1].trim();
    if (!href || href.startsWith('http://') || href.startsWith('https://') || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('javascript:')) {
      continue;
    }
    totalLinks++;
    const target = path.resolve(path.dirname(file), href.split('#')[0].split('?')[0]);
    if (!fs.existsSync(target)) {
      missing.push({ file: rel(file), href, target: rel(target) });
    }
  }
}

const report = {
  htmlFiles: htmlFiles.length,
  totalRelativeLinks: totalLinks,
  missingCount: missing.length,
  missing
};

const out = path.join(root, 'link-audit-report.json');
fs.writeFileSync(out, JSON.stringify(report, null, 2), 'utf8');
console.log('Audit done:', out);
console.log('HTML files:', report.htmlFiles);
console.log('Relative links:', report.totalRelativeLinks);
console.log('Missing:', report.missingCount);
if (report.missingCount) {
  for (const item of report.missing.slice(0, 40)) {
    console.log('-', item.file, '=>', item.href, '(resolved:', item.target + ')');
  }
}
