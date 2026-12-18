// Fabrique l'image de prévisualisation du billet (1200 × 630, le format attendu par les réseaux sociaux)
// à partir de l'image des chiffres clés, avec le titre du billet au-dessus : les réseaux sociaux
// n'affichent pas les images SVG.
//
// Usage : node scripts/bilan-stats/cover.mjs <chiffres-cles.svg> <cover.png> "<Titre>" "<Sous-titre>"

import sharp from 'sharp';

const [source, output, title, subtitle] = process.argv.slice(2);
if (!source || !output || !title || !subtitle) {
  console.error('Usage : node cover.mjs <chiffres-cles.svg> <cover.png> "<Titre>" "<Sous-titre>"');
  process.exit(1);
}

const width = 1200;
const height = 630;
const titleBandHeight = 215;
const brandColor = '#ff6600';
const figuresWidth = 1000;

const escapeXml = (text) =>
  text.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

const heading = Buffer.from(`
<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${titleBandHeight}">
  <text x="${width / 2}" y="52" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="24"
        font-weight="700" letter-spacing="6" fill="${brandColor}">BIBLYS</text>
  <text x="${width / 2}" y="128" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="80"
        font-weight="700" fill="#191919">${escapeXml(title)}</text>
  <text x="${width / 2}" y="180" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="30"
        fill="#555555">${escapeXml(subtitle)}</text>
</svg>`);

const figures = await sharp(source, { density: 300 }).resize({ width: figuresWidth }).png().toBuffer();
const { height: figuresHeight } = await sharp(figures).metadata();
const figuresTop = titleBandHeight + Math.round((height - titleBandHeight - figuresHeight) / 2) - 4;

await sharp({ create: { width, height, channels: 3, background: '#ffffff' } })
  .composite([
    { input: heading, left: 0, top: 0 },
    { input: figures, left: Math.round((width - figuresWidth) / 2), top: figuresTop },
  ])
  .png()
  .toFile(output);

console.log(output);
